---
title: The two cases of one step
nodes: []
sources: [Kap42, Kuh-book, Kuh10b, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The two cases of one step

Target T7 adjoins to a field $K$ a $p$-th root $\theta$ of an element $a$. Before we look for a regular center of the new valuation, we must know how the field $K(\theta)$ differs from $K$ as a valued field. This section proves that there are two cases, and only two. In case R the value group grows by the index $p$. In case D the value group and the residue field do not change, and the step is a defect extension. The test is a question on $K$ alone: does $a$ have a best approximation by $p$-th powers of elements of $K$? The two halves of Target T7 in Lean follow this split. This section restates Theorem 2.8.6 and Lemma 2.8.7 and proves them in full. The proofs are those of Volume 5, Theorem 4.6.6, and Corollary 4.6.7, written again with each step. We quote only the existence of the completion and of the henselization of a valued field, the fact that a complete field of rank one is henselian, and the definition of the defect.

### The setting

In this section $p$ is a prime number, $E$ is a field of characteristic $p$, and $v$ is a valuation of $E$ of rank one. We take its values in $\mathbb{R} \cup \{\infty\}$, and we write $\Gamma = v(E^\times) \subseteq \mathbb{R}$ for its value group. We assume that the residue field $Ev$ is perfect. Each pair $(K, \nu)$ of $\mathcal{C}(n, k)$ satisfies these conditions, because $K\nu = k$ is perfect. So does each field $M_i$ of a tower of Proposition 11.1.6 (Proposition 11.2.9). The henselization of such a field also satisfies them (Lemma 11.3.7). This is why we do not assume that $E$ is a function field.

Let $a \in E$ with $a \notin E^p$. Fix an algebraic closure of $E$, let $\theta$ be a root of $X^p - a$ in it, and let $E' = E(\theta)$. The root is unique, because $X^p - a = (X - \theta)^p$. For an extension $w$ of $v$ to $E'$ we write $\Gamma_w = w(E'^\times)$, $e(E'/E) = (\Gamma_w : \Gamma)$ and $f(E'/E) = [E'w : Ev]$. The extension is *immediate* if $e(E'/E) = f(E'/E) = 1$.

*Hasse derivatives.* For $g \in E[X]$ the *Hasse derivatives* $g_i \in E[X]$, $i \ge 0$, are defined by the identity $g(X + T) = \sum_{i \ge 0}g_i(X)T^i$ in the polynomial ring $E[X, T]$. If $g$ has degree $d$, then $g_0 = g$, $g_1 = g'$ is the derivative, $g_d$ is the leading coefficient, $g_i = 0$ for $i > d$, and $g_i$ has degree less than $d$ for $i \ge 1$. For $c \in E'$ and $y \in E'$, the substitution $X = c$ and $T = y - c$ gives the *Taylor formula* $g(y) = \sum_ig_i(c)(y - c)^i$. We need one rule:
$$(g_i)_j = \binom{i + j}{i}g_{i + j} \qquad (i, j \ge 0).$$
To prove it, let $U$ be a third variable. We expand $g(X + T + U)$ in two ways. First, $g((X + T) + U) = \sum_ig_i(X + T)U^i = \sum_{i,j}(g_i)_j(X)T^jU^i$. Second, $g(X + (T + U)) = \sum_mg_m(X)(T + U)^m = \sum_m\sum_{i + j = m}\binom{m}{i}g_m(X)T^jU^i$. The coefficients of $T^jU^i$ agree, and this is the rule.

### The extension of the valuation

**Lemma 11.3.1 (the extension of the valuation).** In the setting:

1. The polynomial $X^p - a$ is irreducible over $E$, so $[E' : E] = p$. Each element of $E'$ is $g(\theta)$ for one $g \in E[X]$ of degree less than $p$, and $g(\theta) \ne 0$ if $g \ne 0$. Each $y \in E'$ has $y^p \in E$.
2. The function $w(y) = v(y^p)/p$ is a valuation of $E'$ that extends $v$, and it is the only valuation of $E'$ that extends $v$. Its values lie in $\frac{1}{p}\Gamma \cup \{\infty\}$, so it has rank one.
3. For each $h \in E$ we have $p\,w(\theta - h) = v(a - h^p)$, and this number is finite.

Lean: `Singularity.finrank_adjoin_eq_of_pow` and `Singularity.relfinrank_adjoin_eq_of_pow_eq` (part 1; the second is the degree $[E' : E] = p$ for a subfield $E$ of a field $\Omega$ and $\theta \in \Omega$), `Singularity.valuation_eq_of_adjoin_eq_top` (part 2, the uniqueness), `Singularity.existsUnique_valuationSubring_comap_eq` (part 2, the existence and the uniqueness of the valuation ring) and `Singularity.valuation_sub_algebraMap_pow` (part 3)

Status: classical. It is Volume 5, Lemma 4.6.1. We give the proof.

*Proof.* Part 1. A monic factor of $X^p - a = (X - \theta)^p$ in $E[X]$ of degree $j$ with $0 < j < p$ is $(X - \theta)^j$, because the factorization in $E'[X]$ is unique. Its coefficient of $X^{j-1}$ is $-j\theta$. If it lies in $E$, then $\theta \in E$, because $j$ is a unit in $E$, and $a = \theta^p \in E^p$. This is false. So $X^p - a$ is irreducible, it is the minimal polynomial of $\theta$, and $1, \theta, \dots, \theta^{p-1}$ is a basis of $E'$ over $E$. This gives the form $g(\theta)$ and $g(\theta) \ne 0$ for $g \ne 0$ of degree less than $p$. For $y = \sum_ic_i\theta^i$ we have $y^p = \sum_ic_i^pa^i \in E$, because $y \mapsto y^p$ is additive in characteristic $p$.

Part 2. By part 1 the number $v(y^p)$ is defined. We have $w(yz) = (v(y^p) + v(z^p))/p = w(y) + w(z)$ and $w(y + z) = v(y^p + z^p)/p \ge \min(w(y), w(z))$. Also $w(y) = \infty$ if and only if $y = 0$, and $w(c) = v(c)$ for $c \in E$. If $w'$ is a valuation of $E'$ that extends $v$, then $p\,w'(y) = w'(y^p) = v(y^p)$, so $w' = w$. The values $v(y^p)$ lie in $\Gamma$, so $\Gamma_w \subseteq \frac{1}{p}\Gamma \subseteq \mathbb{R}$, and $\Gamma_w \ne 0$. A nonzero subgroup of $\mathbb{R}$ is archimedean.

Part 3. In characteristic $p$, $(\theta - h)^p = \theta^p - h^p = a - h^p$. This is not zero, because $a \notin E^p$. $\square$

From now on $w$ is the valuation of part 2.

**Definition 11.3.2 (the set $A(a)$, the number $\delta(a)$, case R and case D).** In the setting let
$$A(a) = \{v(a - h^p) : h \in E\} \subseteq \mathbb{R}, \qquad \delta(a) = \sup A(a) \in \mathbb{R} \cup \{\infty\}.$$
We say that *$\delta(a)$ is a maximum* if $\delta(a) \in A(a)$. Then an $h \in E$ with $v(a - h^p) = \delta(a)$ is a *best approximation* of $a$ by $p$-th powers. The step $E'/E$ is in *case R* if $\delta(a)$ is a maximum, and in *case D* otherwise. We let $\Lambda = \delta(a)/p$, with $\Lambda = \infty$ if $\delta(a) = \infty$.

Lean: `Singularity.HasBestPthPowerApproximation` (case R; the Lean definition asks for a least element in the multiplicative notation, which is a largest element of $A(a)$)

This is Definition 2.8.5 with the set and the number of Volume 5, Definition 4.6.2. By Lemma 11.3.1, part 3, the set of the values $w(\theta - h)$, $h \in E$, is $\frac{1}{p}A(a)$. It has the supremum $\Lambda$, and it has a maximum if and only if the step is in case R. If $\delta(a) = \infty$, the step is in case D, because each element of $A(a)$ is finite. The halves of Target T7 in Lean are `Singularity.LocalUniformizationPthRootStepRamified` for case R and `Singularity.LocalUniformizationPthRootStepDefect` for case D.

### The improvement lemma

**Lemma 11.3.3 (the improvement lemma).** Let $h \in E$.

1. If $v(a - h^p) \in p\Gamma$, there is $h' \in E$ with $v(a - h'^p) > v(a - h^p)$.
2. If $v(a - h^p) \notin p\Gamma$, then $v(a - h^p)$ is the largest element of $A(a)$.
3. The step is in case R if and only if $A(a) \not\subseteq p\Gamma$. In case R the maximum $\delta(a)$ does not lie in $p\Gamma$.

Lean: `Singularity.exists_valuation_sub_pow_lt` (part 1, in the multiplicative notation) and `Singularity.valuation_sub_pow_ne_of_isLeast` (the second claim of part 3)

Status: classical. Part 1 is Volume 5, Lemma 4.6.3. Parts 2 and 3 are short consequences, and we prove them here.

*Proof.* Part 1. Write $v(a - h^p) = p\gamma$ with $\gamma \in \Gamma$, and choose $c \in E^\times$ with $v(c) = \gamma$. Then $u = (a - h^p)/c^p$ has the value $0$. Its residue $\bar{u}$ lies in the perfect field $Ev$, so $\bar{u} = \bar{r}^p$ for some $r \in \mathcal{O}_v$. Then $v(u - r^p) > 0$. Let $h' = h + rc$. In characteristic $p$, $h'^p = h^p + r^pc^p$, so $a - h'^p = c^p(u - r^p)$. Thus $v(a - h'^p) = v(c^p) + v(u - r^p) > v(c^p) = v(a - h^p)$.

Part 2. Let $\gamma = v(a - h^p) \notin p\Gamma$, and assume that some $h' \in E$ has $v(a - h'^p) > \gamma$. Then $h' \ne h$, and
$$h'^p - h^p = (a - h^p) - (a - h'^p)$$
has the value $\gamma$, as a sum of two terms with distinct values. But $v(h'^p - h^p) = v((h' - h)^p) = p\,v(h' - h) \in p\Gamma$. This is false.

Part 3. If some element of $A(a)$ does not lie in $p\Gamma$, it is the maximum by part 2. If the step is in case R with the maximum $\delta(a) = v(a - h^p)$, then part 1 shows that $\delta(a) \notin p\Gamma$, because no $h'$ improves on $h$. $\square$

Part 3 gives a practical test. To show case R, it is enough to find one $h$ with $v(a - h^p) \notin p\Gamma$. Example 11.3.9 and Exercise 2 use it.

### The residue field and the ramification index

**Lemma 11.3.4 (residue field and ramification index).** In the setting:

1. $E'w = Ev$, so $f(E'/E) = 1$.
2. $\Gamma \subseteq \Gamma_w \subseteq \frac{1}{p}\Gamma$, and $e(E'/E)$ is $1$ or $p$.

Lean: `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin` (part 1, in an elementary form), `Singularity.residueDegree_adjoin_eq_one` (part 1, $f(E'/E) = 1$, with no rank hypothesis), `Singularity.relIndex_valueGroup_eq_one_or_eq` (part 2) and `Singularity.ramificationIndex_adjoin_eq_one_or_eq` (part 2, $e(E'/E)$ is $1$ or $p$, with the hypotheses of Theorem 11.3.6, part 3, in Lean)

Status: classical. It is Volume 5, Lemma 4.6.4. We give the proof.

*Proof.* Part 1. Let $y \in \mathcal{O}_w$, with the residue $\bar{y}$. By Lemma 11.3.1, $y^p \in E$ and $v(y^p) = p\,w(y) \ge 0$. The residue of $y^p$ is $\bar{y}^p$, so $\bar{y}^p \in Ev$. The field $Ev$ is perfect, so $\bar{y}^p = b^p$ with $b \in Ev$. Then $(\bar{y} - b)^p = 0$, and $\bar{y} = b \in Ev$.

Part 2. The first inclusion holds because $w$ extends $v$, and the second is Lemma 11.3.1, part 2. Lemma 11.2.2 gives $e(E'/E) \le [E' : E] = p$. The finite group $\Gamma_w/\Gamma$ is killed by $p$, so it is a vector space over $\mathbb{F}_p$, and its order is a power of $p$. A power of $p$ that is at most $p$ is $1$ or $p$. $\square$

### The values of a polynomial along a sequence

Assume that the step is in case D. Then each value $w(\theta - h)$, $h \in E$, is less than $\Lambda$. We choose $h_1, h_2, \dots \in E$ such that $\gamma_j = w(\theta - h_j)$ is strictly increasing with the limit $\Lambda$. If $\Lambda < \infty$, choose $h_j$ with $\gamma_j > \max(\gamma_{j-1}, \Lambda - 1/j)$. If $\Lambda = \infty$, choose $h_j$ with $\gamma_j > \max(\gamma_{j-1}, j)$. This uses that the values are real numbers, that is, that $v$ has rank one. For $j < l$ we have $h_l - h_j = (\theta - h_j) - (\theta - h_l)$, and $\gamma_j < \gamma_l$, so
$$v(h_l - h_j) = \gamma_j \qquad (j < l).$$
So $(h_j)$ is a pseudo Cauchy sequence in $E$ in the sense of Kaplansky [Kap42], and $\theta$ is a limit of it in $E'$.

**Lemma 11.3.5 (the window and the dominant index).** Assume that the step is in case D, and let $(h_j)$ be as above. Let $g \in E[X]$ be nonzero of degree $d < p$. Let $I = \{i : 0 \le i \le d, g_i \ne 0\}$, and let $\psi_i = w(g_i(\theta))$ for $i \in I$. There are one index $i_g \in I$ and an integer $j_g$ such that for each $j \ge j_g$:

1. $\psi_{i_g} + i_g\gamma_j < \psi_i + i\gamma_j$ for each $i \in I$ with $i \ne i_g$;
2. $v(g(h_j)) = \psi_{i_g} + i_g\gamma_j$.

If $i_g = 0$, then $w(g(\theta)) = v(g(h_j))$ for $j \ge j_g$, and this value lies in $\Gamma$. If $\Lambda = \infty$, then $i_g = 0$.

Lean: `Singularity.exists_forall_mul_pow_lt` and `Singularity.exists_valuation_eval_eq` (the case $i_g = 0$, in a pointwise form; the argument with the window for a general index is not in Lean)

Status: classical. It is a form of a lemma of Kaplansky [Kap42], and it is Volume 5, Lemma 4.6.5. We give the proof.

*Proof.* The index $0$ lies in $I$, because $g_0 = g \ne 0$. For $i \in I$ the polynomial $g_i$ is nonzero of degree less than $p$, so $g_i(\theta) \ne 0$ by Lemma 11.3.1, part 1, and $\psi_i$ is finite. For $i \in I$ let $\ell_i(t) = \psi_i + it$ for $t \in \mathbb{R}$. These lines have distinct slopes, so two of them meet in at most one point. Let $P$ be the finite set of these points.

Choose $t_0 < \Lambda$ such that the interval $(t_0, \Lambda)$ contains no point of $P$. We call it the *window*. For each $t$ in the window, the least of the numbers $\ell_i(t)$ is attained at one index only, because two indices with the same value at $t$ give a point of $P$. This index does not depend on $t$. Indeed, let $t < t'$ be in the window, with the indices $i$ at $t$ and $i'$ at $t'$, and assume $i \ne i'$. The function $\ell_i - \ell_{i'}$ is negative at $t$ and positive at $t'$, and it is continuous. So it has a zero in $(t, t')$, which is a point of $P$ in the window. This is false. Let $i_g$ be this index, and choose $j_g$ with $\gamma_j > t_0$ for $j \ge j_g$. This gives part 1.

Part 2. The Taylor formula at $\theta$ gives
$$g(h_j) = \sum_{i \in I}g_i(\theta)(h_j - \theta)^i.$$
The term of index $i$ has the value $\ell_i(\gamma_j)$. For $j \ge j_g$ the least value is attained only at $i_g$, so $w(g(h_j)) = \ell_{i_g}(\gamma_j)$. Since $g(h_j) \in E$, this is $v(g(h_j))$.

If $i_g = 0$, then $v(g(h_j)) = \psi_0 = w(g(\theta))$, and it lies in $\Gamma$. If $\Lambda = \infty$, then for large $t$ we have $\ell_0(t) < \ell_i(t)$ for each $i \ge 1$ in $I$, because $\ell_0$ is constant and $\ell_i$ has a positive slope. The window contains such $t$, so $i_g = 0$. $\square$

We call $i_g$ the *dominant index* of $g$ along $(h_j)$. The polynomial $g$ is *of constant type* if $i_g = 0$, and *of increasing type* if $i_g \ge 1$. The polynomial $X^p - a$ has the strictly increasing values $v(h_j^p - a) = p\gamma_j$. It has the degree $p$, and the lemma does not apply to it.

### The dichotomy

**Theorem 11.3.6 (the two cases).** In the setting:

1. In case R, let $h \in E$ with $v(a - h^p) = \delta(a)$. Then $v(a - h^p) \notin p\Gamma$, the value $w(\theta - h)$ does not lie in $\Gamma$, and $e(E'/E) = p$. So $E'/E$ is not immediate.
2. In case D, the extension $E'/E$ is immediate: $\Gamma_w = \Gamma$ and $E'w = Ev$.
3. The step is in case R if and only if $E'/E$ is not immediate. In case R, $e(E'/E) = p$ and $f(E'/E) = 1$. So the case depends only on the valued field extension $E'/E$, and not on the choice of the element $a$ with $E' = E(a^{1/p})$.
4. Assume that $(E, v)$ is henselian and that the step is in case D. Then the defect $d(E'/E) = [E' : E]/(e(E'/E)f(E'/E))$ of Volume 3, Definition 3.2.1, is $p$.

Lean: `Singularity.valuation_sub_pow_ne_of_isLeast`, `Singularity.relIndex_valueGroup_eq_of_isLeast` and `Singularity.ramificationIndex_adjoin_eq_of_hasBestPthPowerApproximation` (part 1; the last one gives $e(E'/E) = p$ and $f(E'/E) = 1$), `Singularity.isImmediate_adjoin_of_not_hasBestPthPowerApproximation` and `Singularity.valueGroup_adjoin_eq_of_not_hasBestPthPowerApproximation` (part 2), `Singularity.hasBestPthPowerApproximation_iff_not_immediate`, `Singularity.hasBestPthPowerApproximation_iff_ramificationIndex_adjoin_eq` and `Singularity.hasBestPthPowerApproximation_iff_of_adjoin_eq` (part 3; the last one says that the case does not depend on the choice of $a$), and `Singularity.defect_adjoin_eq_of_not_hasBestPthPowerApproximation` (part 4). These are in the module `Singularity.Valuation.T7TwoCases` (tamnd/singularity-lean#748).

The Lean form has other hypotheses than the setting. The fields $E$ and $E' = E(\theta)$ are subfields of one field $\Omega$ of characteristic $p$ with a valuation ring $V$, and $\theta \in \Omega$. The valuations $v$ and $w$ are the restrictions of the valuation of $V$, and $e$, $f$ and the defect are `Singularity.Valuation.ramificationIndex`, `Singularity.Valuation.residueDegree` and `Singularity.Valuation.defect`. Rank one is the hypothesis `MulArchimedean` on the value group of $V$. The perfect residue field is the hypothesis `hres`: for each $u \in E$ with $v(u) \ge 0$ there is $r \in E$ with $v(r) \ge 0$ and $v(u - r^p) > 0$. Part 1 uses `hres` and no rank hypothesis. Part 2 uses the rank hypothesis and not `hres`. Part 3 uses both. Part 4 uses the rank hypothesis and not `hres`, and it has no hypothesis that $(E, v)$ is henselian: the Lean defect is the number $[E' : E]/(e(E'/E)f(E'/E))$ for each field $E$. The older forms `Singularity.range_eq_of_not_exists`, `Singularity.exists_valuation_sub_lt_one_of_not_exists`, `Singularity.relIndex_valueGroup_eq_iff_exists` and `Singularity.relIndex_valueGroup_eq_one_of_not_exists` state parts 2 and 3 in an elementary form, for the ring $E[\theta]$ with a valuation $w$ that extends $v$.

Status: classical. It is Theorem 2.8.6, that is, Volume 5, Theorem 4.6.6, and Corollary 4.6.7. It follows from the theory of pseudo Cauchy sequences of Kaplansky [Kap42] and the theory of defect extensions of Kuhlmann [Kuh-book], [Kuh10b]. We give a complete proof, and we do not claim that it is new.

The idea of part 2 is this. An element of $E'$ is $g(\theta)$ with $\deg g < p$. If $g$ is of constant type, then $w(g(\theta))$ lies in $\Gamma$ by Lemma 11.3.5. Assume that some $g$ is of increasing type, and take one of least degree. A computation with Hasse derivatives shows that its linear term is dominant. Then Hensel's lemma in the completion of $E$ gives a root of $g$ as close to $\theta$ as each $h_j$. An element of $E$ near this root is closer to $\theta$ than each $h_j$. This contradicts the choice of the sequence.

*Proof.* Part 1. By Lemma 11.3.3, part 3, $\delta(a) = v(a - h^p) \notin p\Gamma$. If $w(\theta - h) \in \Gamma$, then $v(a - h^p) = p\,w(\theta - h) \in p\Gamma$ by Lemma 11.3.1, part 3. This is false. So $w(\theta - h) \in \Gamma_w \setminus \Gamma$, and $e(E'/E) > 1$. By Lemma 11.3.4, $e(E'/E) = p$.

Part 2. Choose the sequence $(h_j)$ as above. By Lemma 11.3.4, $E'w = Ev$. It remains to show $\Gamma_w = \Gamma$. Each element of $E'^\times$ is $g(\theta)$ with $g \ne 0$ of degree less than $p$ (Lemma 11.3.1). If $g$ is of constant type, then $w(g(\theta)) \in \Gamma$ by Lemma 11.3.5. So it is enough to prove the claim: each nonzero $g \in E[X]$ of degree less than $p$ is of constant type. If $\Lambda = \infty$, this is the last statement of Lemma 11.3.5. From now on $\Lambda < \infty$. We assume that the claim is false, and we derive a contradiction in four steps.

Step 1 (a polynomial of least degree). Let $g$ be of increasing type, of the least degree $d$ among the nonzero polynomials of degree less than $p$ of increasing type. A constant is of constant type, so $1 \le d < p$. For $i \in I$ with $i \ge 1$, the polynomial $g_i$ has degree less than $d$, so it is of constant type. Lemma 11.3.5 for the finitely many $g_i$ gives one bound $j_1$ such that
$$v(g_i(h_j)) = \psi_i \qquad (i \in I, i \ge 1, j \ge j_1). \tag{1}$$

Step 2 (the linear term is dominant). Let $m = i_g \ge 1$, and assume that $m \ge 2$. By the rule for Hasse derivatives, $(g_1)_{m-1} = \binom{m}{1}g_m = m\,g_m$. Since $2 \le m \le d < p$, the integer $m$ is a unit in $E$. So $(g_1)_{m-1} \ne 0$, hence $g_1 \ne 0$ and $1 \in I$, and $w((g_1)_{m-1}(\theta)) = \psi_m$. The polynomial $g_1$ has degree less than $d$, so it is of constant type. Part 1 of Lemma 11.3.5 for $g_1$, with its dominant index $0$ and the index $m - 1 \ge 1$, gives for large $j$
$$\psi_1 < \psi_m + (m - 1)\gamma_j, \quad\text{that is,}\quad \psi_1 + \gamma_j < \psi_m + m\gamma_j.$$
This contradicts part 1 of Lemma 11.3.5 for $g$, by which the index $m$ gives the least value. So $i_g = 1$. By Lemma 11.3.5 and (1) there is $j_0$ such that for each $j \ge j_0$:
$$v(g(h_j)) = \psi_1 + \gamma_j, \qquad v(g_i(h_j)) = \psi_i \ (i \in I, i \ge 1), \qquad \psi_i + i\gamma_j > \psi_1 + \gamma_j \ (i \in I, i \ge 2). \tag{2}$$

Step 3 (a root of $g$ in the completion). Let $(\hat{E}', \hat{w})$ be a completion of $(E', w)$, and let $\hat{E}$ be the closure of $E$ in $\hat{E}'$. It is a subfield, it is complete, and $E$ is dense in it. Its value group is $\Gamma$: for $y \in \hat{E}^\times$ choose $c \in E$ with $\hat{w}(y - c) > \hat{w}(y)$, and then $\hat{w}(y) = v(c)$. A complete field of rank one is henselian (Section 3.45, fact (b), and [Kuh-book]). So Hensel's lemma holds in $\hat{E}$ in this form: if $Q \in \mathcal{O}_{\hat{E}}[Y]$ and $b \in \mathcal{O}_{\hat{E}}$ satisfy $\hat{w}(Q(b)) > 0$ and $\hat{w}(Q'(b)) = 0$, then $Q$ has a root $Y^* \in \mathcal{O}_{\hat{E}}$ with $\hat{w}(Y^* - b) > 0$.

Let $j \ge j_0$. By (2), $g(h_j) \ne 0$ and $g_1(h_j) \ne 0$. Let $\epsilon_j = g(h_j)/g_1(h_j) \in E$. Then $v(\epsilon_j) = \gamma_j$. Let
$$G_j(Y) = \frac{g(h_j + \epsilon_jY)}{g(h_j)} = \sum_{i \in I}c_iY^i, \qquad c_i = \frac{g_i(h_j)\epsilon_j^i}{g(h_j)}.$$
Then $c_0 = 1$ and $c_1 = 1$. For $i \in I$ with $i \ge 2$, (2) gives $v(c_i) = \psi_i + i\gamma_j - (\psi_1 + \gamma_j) > 0$. So $G_j = 1 + Y + \sum_{i \ge 2}c_iY^i$ lies in $\mathcal{O}_v[Y]$. At $b = -1$ the value $G_j(-1) = \sum_{i \ge 2}c_i(-1)^i$ is positive, and $G_j'(-1) = 1 + \sum_{i \ge 2}ic_i(-1)^{i-1}$ has the value $0$. Hensel's lemma gives a root $Y_j^* \in \mathcal{O}_{\hat{E}}$ of $G_j$ with $\hat{w}(Y_j^* + 1) > 0$, so $\hat{w}(Y_j^*) = 0$. Let $b_j = h_j + \epsilon_jY_j^* \in \hat{E}$. Then $g(b_j) = g(h_j)G_j(Y_j^*) = 0$ and $\hat{w}(b_j - h_j) = \gamma_j$.

Uniqueness in the ball. Let $j \ge j_0$, and let $b \in \hat{E}$ be a root of $g$ with $\hat{w}(b - h_j) \ge \gamma_j$. Write $b = h_j + \epsilon_jY_1$. Then $\hat{w}(Y_1) \ge 0$ and $G_j(Y_1) = 0$. Let $Y_2 = Y_j^*$. Then
$$0 = G_j(Y_1) - G_j(Y_2) = (Y_1 - Y_2)\Big(1 + \sum_{i \ge 2}c_i\sum_{l=0}^{i-1}Y_1^lY_2^{i-1-l}\Big).$$
The sum after the $1$ has a positive value, so the bracket is not zero, $Y_1 = Y_2$ and $b = b_j$.

Let $j_0 \le j < l$. Then $\hat{w}(b_l - h_j) \ge \min(\hat{w}(b_l - h_l), v(h_l - h_j)) = \min(\gamma_l, \gamma_j) = \gamma_j$. By the uniqueness, $b_l = b_j$. So there is one root $b = b_{j_0}$ of $g$ in $\hat{E}$ with $\hat{w}(b - h_l) = \gamma_l$ for each $l \ge j_0$.

Step 4 (the contradiction). For each $l \ge j_0$ we have $\hat{w}(\theta - b) \ge \min(w(\theta - h_l), \hat{w}(h_l - b)) = \gamma_l$. The $\gamma_l$ have the limit $\Lambda$, so $\hat{w}(\theta - b) \ge \Lambda$. The number $\Lambda$ is finite, and $E$ is dense in $\hat{E}$, so there is $c \in E$ with $\hat{w}(b - c) > \Lambda$. Then
$$w(\theta - c) \ge \min(\hat{w}(\theta - b), \hat{w}(b - c)) \ge \Lambda.$$
But $w(\theta - c)$ is one of the values $w(\theta - h)$, $h \in E$, and in case D each of them is less than $\Lambda$. This is the contradiction. So each nonzero $g$ of degree less than $p$ is of constant type, $\Gamma_w = \Gamma$, and $E'/E$ is immediate.

Part 3. Parts 1 and 2 give the equivalence, and Lemma 11.3.4, part 1, gives $f(E'/E) = 1$. The property "$E'/E$ is immediate" uses only the valued fields $(E', w)$ and $(E, v)$. Here $w$ is the only extension of $v$ (Lemma 11.3.1).

Part 4. By part 2, $e(E'/E) = f(E'/E) = 1$, and $[E' : E] = p$ by Lemma 11.3.1. So $d(E'/E) = p$. $\square$

We list the places where the proof uses that $v$ has rank one. The values are real numbers, so the supremum $\Lambda$ exists and is the limit of the $\gamma_j$. The window of Lemma 11.3.5 is an interval of real numbers. In Step 3 the completion is henselian, because $v$ has rank one. In Step 4 some $c \in E$ is closer to $b$ than the real number $\Lambda$.

### The henselization

Theorem 11.3.6, part 4, needs a henselian field. The fields of a tower of Proposition 11.1.6 are function fields, and a function field with a valuation of rank one that is not trivial is not henselian in general. The next lemma moves case D to the henselization. It is Lemma 2.8.7.

**Lemma 11.3.7 (case D over the henselization).** In the setting, assume that the step is in case D. Let $(E^h, v^h)$ be a henselization of $(E, v)$, and take $\theta$ in an algebraic closure of $E^h$. Then $a \notin (E^h)^p$, the number $\sup\{v^h(a - g^p) : g \in E^h\}$ is not a maximum, the extension $E^h(\theta)/E^h$ is immediate of degree $p$, and its defect is $p$.

Lean: `Singularity.mem_of_mem_henselization_of_pow_mem` (Step 1), `Singularity.not_hasBestPthPowerApproximation_henselization` (the sup is not a maximum, Steps 1 to 3) and `Singularity.defect_henselization_adjoin_eq` (the lemma: $a \notin (E^h)^p$, the degree $p$, $e = f = 1$ and the defect $p$), in the module `Singularity.Valuation.T7TwoCases` (tamnd/singularity-lean#748). Step 2 is `Singularity.exists_valuation_sub_lt_of_mem_henselization`.

The Lean form is narrower than the lemma. It does not take an abstract henselization. It takes an algebraically closed field $\Omega$ of characteristic $p$, a valuation ring $W$ of $\Omega$ whose value group is archimedean (`MulArchimedean`), and a field $E$ that is an intermediate field of $\Omega/k$ for a field $k$, with the restriction of the valuation of $W$. The henselization $E^h$ is the field `Singularity.henselization` built inside $\Omega$, and $\theta \in \Omega$. The algebraically closed field $\Omega$ is needed because `Singularity.henselization` is built inside such a field. The Lean form does not use the perfect residue field.

Status: a result of this project. It is Lemma 2.8.7. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

We quote three facts on the henselization [Kuh-book]. (H1) The extension $E^h/E$ is separable and algebraic, and it is immediate (Section 3.45, fact (a)). (H2) A complete field of rank one is henselian (Section 3.45, fact (b)). (H3) The universal property: if $(H, u)$ is a henselian valued field that contains $(E, v)$ as a valued subfield, then there is a unique embedding of $E^h$ in $H$ over $E$ that respects the valuations.

*Proof.* Step 1 ($a \notin (E^h)^p$). Let $g \in E^h$ with $g^p = a$. By (H1), $g$ is separable over $E$. It is a root of $X^p - a = (X - g)^p$, so its minimal polynomial over $E$ is $(X - g)^j$ for some $j \ge 1$, and it has only the root $g$. A separable polynomial with one root has degree $1$, so $g \in E$ and $a \in E^p$. This is false.

Step 2 ($E$ is dense in $E^h$). Let $\hat{E}$ be a completion of $(E, v)$. It is henselian by (H2). By (H3) there is an embedding of $E^h$ in $\hat{E}$ over $E$ that respects the valuations. So we may take $E \subseteq E^h \subseteq \hat{E}$, and $E$ is dense in $E^h$: for each $g \in E^h$ and each real number $\rho$ there is $h \in E$ with $v^h(g - h) > \rho$.

Step 3 (no maximum). Let $A' = \{v^h(a - g^p) : g \in E^h\}$. It contains $A(a)$. Assume that $A'$ has a largest element $\gamma = v^h(a - g^p)$ with $g \in E^h$. It is finite, by Step 1. By Step 2 choose $h \in E$ with $p\,v^h(g - h) > \gamma$. Then $v^h(g^p - h^p) = p\,v^h(g - h) > \gamma$, and
$$v(a - h^p) = v^h\big((a - g^p) + (g^p - h^p)\big) = \gamma.$$
So $\gamma \in A(a)$. It is the largest element of $A(a)$, because $A(a) \subseteq A'$. So the step is in case R, which is false.

Step 4 (the defect). By (H1) the field $(E^h, v^h)$ has the value group $\Gamma$ and the residue field $Ev$. So it has rank one and a perfect residue field, and it satisfies the setting with the element $a \notin (E^h)^p$. By Step 3 the step $E^h(\theta)/E^h$ is in case D. Theorem 11.3.6, part 2, shows that it is immediate, and Lemma 11.3.1 gives the degree $p$. The field $E^h$ is henselian, and Theorem 11.3.6, part 4, gives the defect $p$. $\square$

### The steps of the tower

**Corollary 11.3.8 (the cases along the tower).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ be a tower of Proposition 11.1.6, with $M_i = M_{i-1}(b_i)$ and $a_i = b_i^p$. For each $i$, the step $M_i/M_{i-1}$ is in case R if and only if $e_i = (\Gamma_{M_i} : \Gamma_{M_{i-1}}) = p$, and it is in case D if and only if $e_i = 1$. The number of the steps in case R is $\log_p(\Gamma_F : \Gamma_{K_0})$, and the number of the steps in case D is $\log_p[F : K_0] - \log_p(\Gamma_F : \Gamma_{K_0})$. Over the henselization of $M_{i-1}$, each step in case D has the defect $p$.

This statement is not in Lean. Its claims on one step are in Lean with the hypotheses of the Lean forms of Theorem 11.3.6 and Lemma 11.3.7: `Singularity.hasBestPthPowerApproximation_iff_ramificationIndex_adjoin_eq` for the case of the step, and `Singularity.defect_henselization_adjoin_eq` for the defect over the henselization. The tower of Proposition 11.1.6 is in Lean for the pairs of the class, with the theorem of Temkin as a hypothesis (`Singularity.IsInT7Class.exists_pthRoot_tower`, tamnd/singularity-lean#838). The case of each step of that tower and the count of the steps are not in Lean.

Status: proved in this handbook. It is the last sentence of the part "The two cases of one step" of Section 2.8.

*Proof.* By Proposition 11.2.9, part 1, the pair $(M_{i-1}, \nu)$ has rank one and the perfect residue field $k$, and $a_i \in M_{i-1} \setminus M_{i-1}^p$. So the setting holds with $E = M_{i-1}$ and $a = a_i$. Theorem 11.3.6, part 3, says that the step is in case R if and only if it is not immediate. By Lemma 11.3.4 the residue degree is $1$ and $e_i$ is $1$ or $p$. So the step is not immediate if and only if $e_i = p$. Proposition 11.2.9, part 3, gives the numbers. Lemma 11.3.7 gives the defect. $\square$

So the number of the steps in case D measures the gap between $[F : K_0]$ and $(\Gamma_F : \Gamma_{K_0})$. It does not depend on the order of the steps, but the place of a step in case D in the tower can change with the order (Example 11.2.11).

### Worked examples

**Example 11.3.9 (case R).** Let $E = k(t)$ with the $t$-adic valuation $v$, so $\Gamma = \mathbb{Z}$.

1. Let $a = t$. For $h \in E$, $v(h^p) \in p\mathbb{Z} \cup \{\infty\}$ and $v(t) = 1 \notin p\mathbb{Z}$. So $a \notin E^p$, and $v(t - 0^p) = 1 \notin p\mathbb{Z}$. By Lemma 11.3.3, part 2, $\delta(t) = 1$ is the maximum, and the step is in case R. Here $w(\theta) = 1/p$, so $\Gamma_w = \frac{1}{p}\mathbb{Z}$ and $e(E'/E) = p$, as Theorem 11.3.6, part 1, says.
2. Let $a = t^p + t^{p+1} = t^p(1 + t)$. Its derivative is $t^p \ne 0$, and each element of $E^p$ has the derivative $0$, so $a \notin E^p$. With $h = 0$ we get $v(a) = p \in p\mathbb{Z}$, and Lemma 11.3.3, part 1, applies. Its proof gives $c = t$, $u = 1 + t$, $r = 1$ and $h' = t$. Then $a - t^p = t^{p+1}$ has the value $p + 1 \notin p\mathbb{Z}$. So $\delta(a) = p + 1$ is the maximum at $h = t$, and the step is in case R. Here $w(\theta - t) = (p + 1)/p \notin \mathbb{Z}$.

**Example 11.3.10 (case D in the cell 3).** Let $u = \sum_{i \ge 0}c_it^{pi} \in k[[t^p]]$ be transcendental over $k(t)$, as in Example 11.2.11, and let $F_0 = k(t, u) \subseteq k((t))$ with the $t$-adic valuation $\nu_0$. Let $K = F_0(x_2, x_3)$ with two new variables. For a nonzero polynomial $P = \sum_{\alpha}d_\alpha x_2^{\alpha_2}x_3^{\alpha_3}$ with $d_\alpha \in F_0$, let
$$\nu(P) = \min\{\nu_0(d_\alpha) + \alpha_2\sqrt{2} + \alpha_3\sqrt{3} : d_\alpha \ne 0\}.$$
The numbers $1, \sqrt{2}, \sqrt{3}$ are linearly independent over $\mathbb{Q}$, so the minimum is attained at one $\alpha$. The usual argument for monomial valuations shows that $\nu(PQ) = \nu(P) + \nu(Q)$, because the product of the two terms with the least values is the only term of $PQ$ with the least value. So $\nu$ extends to a valuation of $K$ with $\nu(P/Q) = \nu(P) - \nu(Q)$. Its value group is $\Gamma_K = \mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$. Its residue field is $k$: if $\nu(P) = \nu(Q)$, the least terms $d_\alpha x^\alpha$ of $P$ and $d'_\beta x^\beta$ of $Q$ have $\alpha = \beta$ and $\nu_0(d_\alpha) = \nu_0(d'_\alpha)$, and the residue of $P/Q$ is the residue of $d_\alpha/d'_\alpha$, which lies in $F_0\nu_0 = k$. The field $K$ has the transcendence degree $4$ over $k$, and $\operatorname{rr}\Gamma_K = 3$. So $(K, \nu)$ lies in the cell 3 with $n = 4$ and $s = 1$.

Let $a = u$. The field $K = k(t, u, x_2, x_3)$ is a rational function field in four variables, and $u$ is one of them, so $u \notin K^p$. For $j \ge 1$ let $h_j = \sum_{i < j}c_i^{1/p}t^i \in k[t]$. Then $u - h_j^p = \sum_{i \ge j}c_it^{pi}$ has the value at least $pj$. So $\delta(u) = \infty$, and the step $K' = K(u^{1/p})$ is in case D. By Theorem 11.3.6, part 2, $K'/K$ is immediate. By Lemma 11.3.7, its defect over the henselization is $p$. By Theorem 11.2.10, the extension $w$ of $\nu$ to $K'$ has local uniformization. So this step of case D in dimension 4 satisfies Target T7, because it lies in the cell 3. The theorem does not say anything on case D in the cells 4 and 5.

### Exercises

1. Let $(K, \nu)$ lie in the cell 2, or in $\mathcal{C}(n, k)$ with $s = 0$ and any $n$. Show that each step $K(a^{1/p})/K$ is in case R. Hint: by Volume 3, Corollary 2.2.4, $\Gamma_{K'} \cong \mathbb{Z}^n$, so $(\Gamma_{K'} : p\Gamma_{K'}) = p^n$. A function field of transcendence degree $n$ over a perfect field has $[K' : K'^p] = p^n$ (Volume 5, Section 4.4, facts (F1) to (F3), or [Mat, Section 26]). The field $K'^p$ lies in $K$, it has the value group $p\Gamma_{K'}$, and $[K : K'^p] = p^{n-1}$. Use Lemma 11.2.2 for $K/K'^p$.
2. Let $E = k(t)$ with the $t$-adic valuation, and let $a = t^p + t^{2p} + t^{2p+1}$. Show that $a \notin E^p$. Start with $h = 0$, and apply the proof of Lemma 11.3.3, part 1, twice. Show that $h = t + t^2$ is a best approximation, that $\delta(a) = 2p + 1$, and that the step is in case R.
3. In Example 11.2.11, show directly that the step $F/M_1$ with $a = u^p$ and the step $M_1'/K_0$ with $a = u^p$ are in case D, with $\delta = \infty$. Hint: use the polynomials $h_j$ of Example 11.3.10, or their $p$-th powers.
4. Let $c \in E^\times$ and $b \in E$. Show that $A(ac^p) = A(a) + p\,v(c)$ and $A(a + b^p) = A(a)$. Conclude that the case of the step does not change when we replace $a$ by $ac^p + b^p$. Theorem 11.3.6, part 3, shows that the case depends only on the field $E(a^{1/p})$.
5. In case R with the best approximation $h$, let $\eta = \theta - h$. Show that each nonzero $y \in E'$ is $\sum_{i < p}c_i\eta^i$ with $c_i \in E$, and that $w(y) = \min_i\big(v(c_i) + i\,w(\eta)\big)$. Hint: the values $v(c_i) + i\,w(\eta)$ for $c_i \ne 0$ lie in distinct cosets of $\Gamma$, because $w(\eta)$ has the order $p$ modulo $\Gamma$. Compare with the proof of Lemma 11.2.2 and with `Singularity.exists_valuation_eq_mul_pow_of_mem_adjoin`.

### What this section does not prove

- It does not prove the existence of the completion and of the henselization of a valued field, the fact that a complete field of rank one is henselian, or the universal property of the henselization. We quote them from [Kuh-book] and Section 3.45.
- It does not prove Target T7 in case R or in case D. The split of this section is the split of the two Lean statements `Singularity.LocalUniformizationPthRootStepRamified` and `Singularity.LocalUniformizationPthRootStepDefect`. Both are open for $n \ge 4$ outside the cells where local uniformization is known. The cell split of Lean (`Singularity.Valuation.T7Assembly`, tamnd/singularity-lean#831) does not use this split. It uses the cells of Definition 11.1.4.
- It does not treat valuations of rank greater than one, or residue fields that are not perfect.
- It does not classify the defect extensions. Kuhlmann divides the Artin-Schreier defect extensions into dependent and independent ones [Kuh10b]. We do not treat the purely inseparable analogue.

### Status

- Lemmas 11.3.1, 11.3.3, 11.3.4 and 11.3.5 and Theorem 11.3.6 are classical, and we prove them in full. They are Volume 5, Lemmas 4.6.1 to 4.6.5, Theorem 4.6.6 and Corollary 4.6.7. Theorem 11.3.6 is in Lean in all four parts (tamnd/singularity-lean#748), for subfields of a field $\Omega$ whose valuation has an archimedean value group. Part 4 is in Lean with no hypothesis that $E$ is henselian. Lemma 11.3.1, part 1, and Lemma 11.3.4 are in Lean in the same frame.
- Lemma 11.3.7 is Lemma 2.8.7, and Corollary 11.3.8 is the last sentence of the part on the two cases of Section 2.8. Both are proved in full from the quoted facts on the henselization. Lemma 11.3.7 is in Lean for a field inside an algebraically closed field $\Omega$ whose valuation has an archimedean value group, with the henselization built inside $\Omega$ (#748). Corollary 11.3.8 is not in Lean. The tower that it uses is in Lean (#838).
- Definition 11.3.2 is a definition. Case R is `Singularity.HasBestPthPowerApproximation` in Lean.
- Examples 11.3.9 and 11.3.10 are elementary. Example 11.3.10 uses Theorem 11.2.10.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: pseudo Cauchy sequences and the values of a polynomial along such a sequence, Lemma 11.3.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations, the facts (H1) to (H3) and Hensel's lemma for a complete field of rank one.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010). Mentioned for the classification of defect extensions, which we do not treat.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, $p$-bases, in Exercise 1.
