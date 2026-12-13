---
title: Extensions of valuations
nodes: [SG0V10040E, SG00000010, SG0V10040F, SG0V10040G, SG0V10040H, SG0V10040P, SG0V10040J]
sources: [EP, Ser79, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Extensions of valuations

The method passes again and again to finite extensions: henselizations, Artin-Schreier extensions, purely inseparable roots. Every inductive argument wants to read the degree of such an extension off its value group and residue field. In characteristic $0$ this works over a henselian field; in characteristic $p$ a finite extension can be larger than its value group and residue field show. The defect measures the difference. This section defines it, proves the fundamental inequality behind it in the form we need, states Ostrowski's lemma that the defect is a power of $p$, and computes the companion example E3', a purely inseparable extension of a function field with defect $p$. It ends with valuation bases, which show that a defectless extension has no element that is approximated arbitrarily well from below.

An *extension of valued fields* $(L, w)/(K, v)$ is a field extension $L/K$ with a valuation $w$ of $L$ that extends $v$, that is, $\mathcal O_w \cap K = \mathcal O_v$. Then $\Gamma_v$ is a subgroup of $\Gamma_w$ and $\kappa_v$ is a subfield of $\kappa_w$. By Theorem 4.1.5 and the discussion after it, every valuation of $K$ has at least one extension to every field extension of $K$.

### Ramification index and inertia degree

**Definition 4.4.1 (ramification index, inertia degree).** For an extension $(L, w)/(K, v)$ of valued fields, the *ramification index* is $e = e(w/v) = (\Gamma_w : \Gamma_v)$ and the *inertia degree* is $f = f(w/v) = [\kappa_w : \kappa_v]$. When the valuations are understood we write $e(L/K)$ and $f(L/K)$.

Node: SG0V10040E · Lean: `Singularity.Monomialization.ramificationIndex`

Lean: `Singularity.Monomialization.ramificationIndex` and `Singularity.Monomialization.inertiaDegree`.

*Example.* Let $K = k((x))$ with the $x$-adic valuation and $L = k((x^{1/m}))$ with the $x^{1/m}$-adic valuation $w$, normalized so that $w(x) = 1$. Then $\Gamma_w = \frac1m\mathbb Z$ and $\Gamma_v = \mathbb Z$, so $e = m$, and both residue fields are $k$, so $f = 1$. Here $[L : K] = m = ef$.

*Non-example.* For an infinite algebraic extension $e$ and $f$ need not be finite. In E3 (Example 2.6.3), the perfect hull $L = \bigcup_mk(x^{1/p^m})$ of $k(x)$ with the extension of the $x$-adic valuation has value group $\mathbb Z[1/p]$, so $\Gamma_w/\Gamma_v = \mathbb Z[1/p]/\mathbb Z$ is infinite, while $f = 1$. For finite extensions, Step 1 of the proof of Theorem 4.3.2 gives $ef \le [L : K]$.

### The defect

The defect compares the degree with $ef$. It is well defined when the valuation has only one extension, and that is the situation of a henselian field (Definition 4.5.1).

**Definition 4.4.2 (defect).** Let $(K, v)$ be a valued field and $L/K$ a finite extension such that $v$ has exactly one extension $w$ to $L$. The *defect* of $L/K$ is
$$d(L/K) = \frac{[L : K]}{e(w/v)\,f(w/v)}.$$
The extension $L/K$ is *defectless* if $d(L/K) = 1$, and *immediate* if $e = f = 1$. A henselian field (Definition 4.5.1) is *defectless* if all its finite extensions are defectless, and an arbitrary valued field is *defectless* if its henselization (Definition 4.5.1) is.

Node: SG00000010 · Lean: `Singularity.Valuation.defect`

By Step 1 of the proof of Theorem 4.3.2, $d(L/K) \ge 1$, and Theorem 4.4.4 below shows that over a henselian field $d(L/K)$ is a power of the residue characteristic exponent. An immediate extension of degree $n > 1$ has defect $n$: nothing about it is visible on the value group or the residue field.

*Examples.* The Artin-Schreier extension of E3 over the henselization $L^h$ of the perfect hull has degree $p$ and $e = f = 1$, so its defect is $p$; this is proved in Proposition 4.7.5. The purely inseparable extension of E3' has defect $p$ (Example 4.4.6).

*Non-example.* Let $(K, v)$ be a complete discretely valued field with perfect residue field. Every finite extension of $K$ is defectless. We prove this after Proposition 4.4.5.

### The fundamental inequality

When the valuation has several extensions, the sum of the products $e_if_i$ is still bounded by the degree. This is the global form of the count in Step 1 of the proof of Theorem 4.3.2.

**Theorem 4.4.3 (fundamental inequality [EP, Theorem 3.3.4], [Ser79, Chapter I, Section 4, Propositions 8 and 10]).** Let $(K, v)$ be a valued field and $L/K$ a finite extension. Then $v$ has only finitely many extensions $w_1, \dots, w_g$ to $L$, and with $e_i = e(w_i/v)$ and $f_i = f(w_i/v)$,
$$\sum_{i=1}^ge_if_i \le [L : K].$$
Equality holds if $v$ is discrete of rank one and the integral closure of $\mathcal O_v$ in $L$ is a finite $\mathcal O_v$-module; this is the case if $v$ is discrete of rank one and $L/K$ is separable.

Node: SG0V10040F · Lean: in parts, below

Lean: the finiteness and the inequality are `Singularity.Monomialization.finite_setOf_isExtension` and `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_le_finrank`. The case of equality for $v$ discrete of rank one with finite integral closure is `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_eq_finrank`, by the proof below, and the separable case is `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_eq_finrank_of_isSeparable`.

*Proof.* For $g = 1$ the inequality is the second inequality of Step 1 of the proof of Theorem 4.3.2. In general, the finiteness of the set of extensions and the inequality are [EP, Theorem 3.3.4]: one chooses elements as in Step 1 for each $w_i$ and uses the approximation theorem for the pairwise independent valuations $w_i$ to glue them into a family of $\sum_ie_if_i$ elements that is linearly independent over $K$. For the equality, let $\mathcal O_v$ be a discrete valuation ring and $B$ its integral closure in $L$. The extensions $w_i$ correspond to the maximal ideals of $B$, and if $B$ is finite over $\mathcal O_v$, then $\sum_ie_if_i = [L : K]$ by [Ser79, Chapter I, Section 4, Proposition 10]; if $L/K$ is separable, $B$ is finite by [Ser79, Chapter I, Section 4, Proposition 8]. $\square$

The next theorem is the reason why defect is a phenomenon of positive residue characteristic. We state it here and prove it in Section 4.5 as Corollary 4.5.5, after the ramification theory it rests on; nothing between here and there uses it.

**Theorem 4.4.4 (Ostrowski's lemma).** Let $(K, v)$ be a henselian valued field with residue characteristic exponent $p$, that is, $p$ is the characteristic of $\kappa_v$ if it is positive and $p = 1$ otherwise. For every finite extension $L/K$,
$$[L : K] = d\,e\,f \quad \text{with } d = d(L/K) = p^\nu \text{ for some integer } \nu \ge 0.$$
In particular, if $\kappa_v$ has characteristic $0$, every finite extension of $K$ is defectless.

Node: SG0V10040G · Lean: `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian`

Lean: from the parts of Theorem 4.5.3 that the proof uses, which Lean proves as `Singularity.Monomialization.ramificationTheory`, so no cited input remains. Residue characteristic $0$ is `Singularity.Monomialization.isDefectless_of_charZero`, and Step 1, for purely inseparable extensions, is `Singularity.Monomialization.exists_defect_eq_pow_of_isPurelyInseparable`. For a subfield $K$ of an algebraically closed Hahn field $\kappa((t^{\mathbb R}))$ of Chapter 5 and a finite extension $M$ of its henselization $K^h$ inside that field, the formula $[M : K^h] = p^\nu e f$, with $e$ and $f$ read off the value groups and the residue fields of the two subfields, is `Singularity.Monomialization.exists_relfinrank_eq_pow_mul`.

**Proposition 4.4.5 (multiplicativity).** Let $M/L/K$ be finite extensions and let $v$ be a valuation of $K$ with exactly one extension $u$ to $M$. Then $v$ has exactly one extension $w$ to $L$, $w$ has exactly one extension to $M$, namely $u$, and
$$e(M/K) = e(M/L)e(L/K), \qquad f(M/K) = f(M/L)f(L/K), \qquad d(M/K) = d(M/L)d(L/K).$$

Node: SG0V10040H · Lean: `Singularity.Monomialization.defect_mul`

Lean: the products are `Singularity.Monomialization.ramificationIndex_mul`, `Singularity.Monomialization.inertiaDegree_mul` and `Singularity.Monomialization.defect_mul`, for every valuation of $M$, and the uniqueness is `Singularity.Monomialization.HasUniqueExtension.tower`.

*Proof.* Every extension of $v$ to $L$ extends further to $M$ (Theorem 4.1.5), and the extension to $M$ restricts back to it; since there is only one extension to $M$, there is only one to $L$, namely $w = u|_L$. Every extension of $w$ to $M$ is an extension of $v$, hence equal to $u$. The group indices in $\Gamma_v \subseteq \Gamma_w \subseteq \Gamma_u$ and the field degrees in $\kappa_v \subseteq \kappa_w \subseteq \kappa_u$ multiply, and so do the degrees in $K \subseteq L \subseteq M$. The formula for $d$ follows by division. $\square$

Since all defects are at least $1$, multiplicativity gives: $M/K$ is defectless if and only if $M/L$ and $L/K$ are.

*Proof of the non-example after Definition 4.4.2.* Let $(K, v)$ be complete and discretely valued with perfect residue field $\kappa$, and $L/K$ finite. Let $L_s$ be the separable closure of $K$ in $L$. The valuation $v$ has exactly one extension to $L_s$, and $L_s$ is again complete and discretely valued [Ser79, Chapter II, Section 2, Proposition 3]. Since $L/L_s$ is purely inseparable, this extension has exactly one extension to $L$ (if $a^{p^m} \in L_s$, its value must be $\frac1{p^m}$ times the value of $a^{p^m}$). By Theorem 4.4.3 with $g = 1$, $[L_s : K] = ef$, so $d(L_s/K) = 1$. The residue field of $L_s$ is finite over $\kappa$, hence perfect. By Proposition 4.4.5 it remains to treat a purely inseparable extension $L/K$ of a complete discretely valued field $K$ with perfect residue field $\kappa$, and we may assume $L \ne K$, so that $K$ has characteristic $p > 0$. Then $\mathcal O_v$ is a complete Noetherian local ring containing the field $\mathbb F_p$, and by Cohen's structure theorem (Theorem 3.5.2) $\mathcal O_v \cong \kappa[[t]]$ and $K \cong \kappa((t))$. Since $\kappa$ is perfect, $K^{1/p^m} = \kappa((t^{1/p^m}))$: the $p^m$-th root of $\sum_ic_it^i$ is $\sum_ic_i^{1/p^m}t^{i/p^m}$. This field has the $K$-basis $1, t^{1/p^m}, \dots, t^{(p^m-1)/p^m}$, so $[K^{1/p^m} : K] = p^m$, and its value group is $\frac1{p^m}\mathbb Z$, so $e = p^m$ and $d(K^{1/p^m}/K) = 1$. For $m$ large, $L \subseteq K^{1/p^m}$, and Proposition 4.4.5 gives $1 = d(K^{1/p^m}/L)\,d(L/K)$, so $d(L/K) = 1$. $\square$

The hypotheses matter. Without completeness, or over an imperfect residue field, or for a nondiscrete value group, there are defect extensions, and the next example is one.

**Example 4.4.6 (E3', a purely inseparable defect extension).** Let $k$ be a field of characteristic $p$, $K = k(x, y)$, and put
$$\psi = \sum_{i \ge 1}x^{i!}, \qquad \varphi = \psi^p = \sum_{i \ge 1}x^{p \cdot i!} \in k[[x]].$$
By Example 4.3.4, $\psi$ is transcendental over $k(x)$, and hence so is $\varphi$, since $\psi$ is algebraic over $k(x, \varphi)$. So $y \mapsto \varphi$ defines an embedding $\iota \colon K \to k((x))$, and $v = \operatorname{ord}_x \circ \iota$ is a valuation of $K$ with $\Gamma_v = \mathbb Z$ and $\kappa_v = k$, as in Example 4.3.4.

Put $\eta = y^{1/p}$. The polynomial $T^p - y$ is irreducible over $K$, because $y$ is not a $p$-th power in $k(x, y)$, so $[K(\eta) : K] = p$. The extension is purely inseparable, so $v$ has exactly one extension $w$ to $K(\eta)$, namely $w(a) = v(a^p)/p$. The embedding $\iota$ extends to $K(\eta) \to k((x))$ by $\eta \mapsto \psi$, since $\psi^p = \varphi = \iota(y)$, and $\operatorname{ord}_x$ composed with this embedding extends $v$, so it is $w$. Its value group lies in $\mathbb Z$ and its residue field in $k$. Hence $K(\eta)/K$ is immediate of degree $p$, and $d(K(\eta)/K) = p$.

The same holds over the henselization. We use the facts of Section 4.5: the field $k((x))$ is henselian, the henselization $K^h$ embeds into it over $K$ by the universal property, and $K^h/K$ is separable algebraic. The element $\eta$ is purely inseparable over $K$ and not in $K$, while every element of $K^h$ is separable over $K$, so $\eta \notin K^h$, and $[K^h(\eta) : K^h] = p$. The embedding of $K^h$ into $k((x))$ extends by $\eta \mapsto \psi$, and as before the unique extension of the valuation to $K^h(\eta)$ has value group $\mathbb Z$ and residue field $k$. So $d(K^h(\eta)/K^h) = p$. The element $\eta$ lies in the completion $k((x))$ of $K$: with $\psi_N = \sum_{i \le N}x^{i!} \in K$ we have $w(\eta - \psi_N) = (N + 1)!$. A defect extension of this kind, generated by an element of the completion, is the simplest form of the phenomenon. The same approximations appear in Section 2.3, where they show that the valuation of E3' is not absolutely thick.

### Valuation bases and best approximation

The proof of Step 1 of Theorem 4.3.2 gives more than an inequality: when $ef$ equals the degree, it produces a basis in which the valuation is computed coefficientwise.

**Lemma 4.4.7 (valuation independence).** Let $(L, w)/(K, v)$ be an extension of valued fields with $[L : K] = n$ finite and $e(w/v)f(w/v) = n$. Choose $a_1 = 1, a_2, \dots, a_e \in L^\times$ whose values represent the cosets of $\Gamma_v$ in $\Gamma_w$, and $b_1 = 1, b_2, \dots, b_f \in \mathcal O_w$ whose residues form a basis of $\kappa_w$ over $\kappa_v$. Then the products $a_ib_j$ form a basis of $L$ over $K$, and
$$w\Bigl(\sum_{i,j}c_{ij}a_ib_j\Bigr) = \min_{i,j}\bigl(v(c_{ij}) + w(a_i)\bigr) \quad \text{for all } c_{ij} \in K.$$

Node: SG0V10040P · Lean: `Singularity.Monomialization.exists_basis_valuation_sum_eq`

*Proof.* The formula is the last display of Step 1 of the proof of Theorem 4.3.2, which also shows that the $ef = n$ products are linearly independent over $K$. So they form a basis. $\square$

A basis with this property is a *valuation basis*. An element $c_0 \in K$ is a *best approximation* of $a \in L$ in $K$ if $w(a - c_0) \ge w(a - c)$ for all $c \in K$.

**Corollary 4.4.8 (best approximation).** Let $(K, v)$ be a valued field and $L/K$ a finite extension such that $v$ has exactly one extension $w$ to $L$ and $L/K$ is defectless. Then every $a \in L$ has a best approximation in $K$: the set $\{w(a - c) : c \in K\}$ has a largest element in $\Gamma_w \cup \{\infty\}$.

Node: SG0V10040J · Lean: `Singularity.Monomialization.exists_forall_valuation_sub_le_of_isDefectlessExtension`

Lean: `Singularity.Monomialization.exists_forall_valuation_sub_le_of_isDefectlessExtension`, for each extension $w$ of $v$ to $L$ with defect $1$, without the assumption that $v$ has exactly one extension.

*Proof.* Since $d(L/K) = 1$, Lemma 4.4.7 gives a valuation basis $a_ib_j$ containing $a_1b_1 = 1$. Write $a = \sum_{i,j}c_{ij}a_ib_j$ and put $a' = a - c_{11}$, the sum of the terms with $(i, j) \ne (1, 1)$. For $c \in K$, $a - c = (c_{11} - c) \cdot 1 + a'$, and by the lemma
$$w(a - c) = \min\bigl(v(c_{11} - c), w(a')\bigr) \le w(a') = w(a - c_{11}).$$
So $c_{11}$ is a best approximation. $\square$

The contrapositive is how defect is detected in practice: if some $a \in L$ is approximated from $K$ with values that have no maximum, then $L/K$ has nontrivial defect. In Example 4.4.6 the values $w(\eta - \psi_N) = (N + 1)!$ are unbounded, and the defect is $p$. In E3, with $\vartheta$ a root of $T^p - T - x^{-1}$ (Example 2.6.3), the values $w(\vartheta - c)$, $c \in L^h$, approach $0$ from below without reaching it; Section 4.7 uses exactly this to show that the defect of E3 is $p$.
