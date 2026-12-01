---
title: "The defect and the approximation by $p$-th powers"
nodes: []
sources: [Kap42, Kuh-book, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The defect and the approximation by $p$-th powers

In one step of degree $p$ of Sections 4.3 to 4.5 we adjoin to a field $K$ a $p$-th root $\theta$ of an element $f$ that is not a $p$-th power. The proofs of these sections always start in the same way: they look for an element $h$ of $K$ such that $f - h^p$ has the largest possible value. If such an $h$ exists, its value carries the information of the step. At the end of Section 4.3 we saw that a step with a defect has no such $h$. In this section we prove the converse for a valuation of rank one with a perfect residue field. There are two cases, and only two. Either the values $v(f - h^p)$ have a maximum, and then the extension $K(\theta)/K$ is ramified of index $p$. Or they have no maximum, and then the extension is immediate: it has the same value group and the same residue field as $K$. Over a henselian field the second case is exactly the case of defect $p$.

The statements of this section are classical. They follow from the theory of pseudo Cauchy sequences of Kaplansky [Kap42], and they are part of the theory of defect extensions of Kuhlmann [Kuh-book], [Kuh10b]. We give a complete proof of each statement, because the later sections use the details of the proofs. We do not claim that a statement or a proof of this section is new. The last part of the section says what it does not prove.

### The setting

In this section $p$ is a prime number and $K$ is a field of characteristic $p$. Let $v$ be a valuation of $K$ of rank one. We use the additive notation: $v$ takes values in $\mathbb{R} \cup \{\infty\}$, and its value group $\Gamma = v(K^\times)$ is a subgroup of $\mathbb{R}$. Let $\mathcal{O}_v$ be the valuation ring, and let $Kv$ be the residue field. We assume that $Kv$ is perfect.

Let $f \in K$ with $f \notin K^p$. Fix an algebraic closure of $K$, let $\theta$ be the root of $X^p - f$ in it, and let $L = K(\theta)$. The root is unique, because $X^p - f = (X - \theta)^p$.

For a finite extension $L/K$ and an extension $w$ of $v$ to $L$ we write $\Gamma_w = w(L^\times)$ and $Lw$ for the value group and the residue field of $w$. The *ramification index* is $e(L/K) = (\Gamma_w : \Gamma)$, and the *residue degree* is $f(L/K) = [Lw : Kv]$ (Volume 3, Definition 2.1.1). We write $f(L/K)$ with its argument, so that it does not mix with the element $f$. The extension is *immediate* if $e(L/K) = f(L/K) = 1$.

For $g \in K[X]$ and $k \ge 0$ we write $g_k = g^{[k]}$ for the Hasse derivatives, so that $g(X + T) = \sum_{k \ge 0}g_k(X)T^k$. As in Section 4.5 we use the rule $(g^{[i]})^{[j]} = \binom{i + j}{i}g^{[i + j]}$. If $g$ has degree $d$, then $g_0 = g$, $g_d$ is the leading coefficient of $g$, $g_k = 0$ for $k > d$, and each $g_k$ with $k \ge 1$ has degree less than $d$.

**Lemma 4.6.1 (the extension of the valuation).** In the setting:

1. The polynomial $X^p - f$ is irreducible over $K$, so $[L : K] = p$. Each element of $L$ is $g(\theta)$ for one $g \in K[X]$ of degree less than $p$, and $g(\theta) \ne 0$ if $g \ne 0$. We have $y^p \in K$ for each $y \in L$.
2. The function $w(y) = v(y^p)/p$ is a valuation of $L$ that extends $v$, and it is the only valuation of $L$ that extends $v$. Its values lie in $\frac{1}{p}\Gamma \cup \{\infty\}$, so $w$ has rank one.
3. For each $h \in K$ we have $p\,w(\theta - h) = v(f - h^p)$, and this number is finite.

Lean: `Singularity.finrank_adjoin_eq_of_pow` (part 1: $[K(\theta) : K] = p$ if $\theta \notin K$), `Singularity.exists_aeval_eq_of_mem_adjoin` and `Singularity.aeval_ne_zero_of_natDegree_lt` (part 1: each element of $K[\theta]$ is $g(\theta)$ with $\deg g < p$, and $g(\theta) \ne 0$ if $g \ne 0$), `Singularity.exists_pow_eq_algebraMap_of_mem_adjoin` (part 1: $y^p \in K$ for each $y \in K[\theta]$), `Singularity.valuation_eq_of_adjoin_eq_top` (part 2: if $L = K[\theta]$, two valuations of $L$ that extend $v$ are equal), `Singularity.exists_valuation_pow_eq_of_mem_adjoin` (part 2: for each extension $w$ of $v$ and each $y \in K[\theta]$, the value $p\,w(y)$ lies in $\Gamma$), `Singularity.valuation_sub_algebraMap_pow` (part 3, in multiplicative notation: $w(\theta - h)^p = v(f - h^p)$ for each extension $w$ of $v$ with the same group of values). The existence of the extension $w$ in part 2 is not in Lean. The Lean statements take $w$ as a hypothesis, because a group of values in multiplicative notation need not contain the $p$-th roots of its elements.

*Proof.* 1. A monic factor of $X^p - f = (X - \theta)^p$ in $K[X]$ of degree $j$ with $0 < j < p$ is $(X - \theta)^j$. Its coefficient of $X^{j - 1}$ is $-j\theta$. If it lies in $K$, then $\theta \in K$, because $j$ is invertible in $K$, and then $f = \theta^p \in K^p$. This is false. So $X^p - f$ is irreducible, and $1, \theta, \dots, \theta^{p - 1}$ is a basis of $L$ over $K$. This gives the form $g(\theta)$, and $g(\theta) \ne 0$ for $g \ne 0$ of degree less than $p$, because $X^p - f$ is the minimal polynomial of $\theta$. For $y = \sum_ic_i\theta^i$ we have $y^p = \sum_ic_i^pf^i \in K$, because the map $y \mapsto y^p$ is additive in characteristic $p$.

2. By part 1 the number $v(y^p)$ is defined. We have $w(yz) = (v(y^p) + v(z^p))/p = w(y) + w(z)$, and $w(y + z) = v(y^p + z^p)/p \ge \min(w(y), w(z))$. Also $w(y) = \infty$ if and only if $y = 0$. For $a \in K$ we have $w(a) = pv(a)/p = v(a)$. If $w'$ is a valuation of $L$ that extends $v$, then $pw'(y) = w'(y^p) = v(y^p)$, so $w' = w$. The values $v(y^p)$ lie in $\Gamma$.

3. In characteristic $p$ we have $(\theta - h)^p = \theta^p - h^p = f - h^p$. So $pw(\theta - h) = v(f - h^p)$. Since $f \notin K^p$, the element $f - h^p$ is not zero. $\square$

From now on $w$ is the valuation of part 2.

**Definition 4.6.2 (the approximation by $p$-th powers).** In the setting let
$$A(f) = \{v(f - h^p) : h \in K\} \subseteq \mathbb{R}, \qquad \delta(f) = \sup A(f) \in \mathbb{R} \cup \{\infty\}.$$
We say that *$\delta(f)$ is a maximum* if $\delta(f) \in A(f)$, that is, if there is $h \in K$ with $v(f - h^p) = \delta(f)$. Such an $h$ is a *best approximation* of $f$ by $p$-th powers. We let $\Lambda = \delta(f)/p$, with $\Lambda = \infty$ if $\delta(f) = \infty$.

The elements of $A(f)$ are finite (Lemma 4.6.1, part 3). So if $\delta(f) = \infty$, it is not a maximum. By Lemma 4.6.1, part 3, the set of the values $w(\theta - h)$, $h \in K$, is $\frac{1}{p}A(f)$. Its supremum is $\Lambda$, and it has a maximum if and only if $\delta(f)$ is a maximum. As in Section 4.5, the letter $\Lambda$ denotes the supremum of the values of the differences between an element and the elements of the base.

### The improvement lemma

The idea is this. If the value of $f - h^p$ is the value of a $p$-th power $a^p$, then the quotient $(f - h^p)/a^p$ is a unit. Its residue is a $p$-th power, because the residue field is perfect. So we can remove the leading part of $f - h^p$ with one more $p$-th power.

**Lemma 4.6.3 (the improvement lemma).** In the setting let $h \in K$, and assume that $v(f - h^p) \in p\Gamma$. Then there is $h' \in K$ with $v(f - h'^p) > v(f - h^p)$.

Lean: `Singularity.exists_valuation_sub_pow_lt` (the Lean statement uses a multiplicative valuation, so the conclusion is $v(f - h'^p) < v(f - h^p)$ there. The hypothesis that $Kv$ is perfect is stated in the form: for each $u \in \mathcal{O}_v$ there is $r \in \mathcal{O}_v$ with $v(u - r^p) > 0$, that is, each element of the valuation ring is a $p$-th power modulo the maximal ideal. The hypothesis $v(f - h^p) \in p\Gamma$ is the equation $v(f - h^p) = v(a^p)$ with $a \ne 0$.)

*Proof.* Write $v(f - h^p) = p\gamma$ with $\gamma \in \Gamma$, and choose $a \in K^\times$ with $v(a) = \gamma$. Then $v(a^p) = v(f - h^p)$, so $u = (f - h^p)/a^p$ has the value $0$. Its residue $\bar{u}$ lies in $Kv$, and $Kv$ is perfect, so $\bar{u} = \bar{r}^p$ for some $\bar{r} \in Kv$. Let $r \in \mathcal{O}_v$ be an element with the residue $\bar{r}$. Then the residue of $u - r^p$ is $\bar{u} - \bar{r}^p = 0$, so $v(u - r^p) > 0$. Let $h' = h + ra$. In characteristic $p$ we have $h'^p = h^p + r^pa^p$, so
$$f - h'^p = (f - h^p) - r^pa^p = a^p(u - r^p).$$
Thus $v(f - h'^p) = v(a^p) + v(u - r^p) > v(a^p) = v(f - h^p)$. $\square$

The proof uses only that $\bar{u}$ is a $p$-th power. The rank one is not used here.

### The residue field and the ramification index

**Lemma 4.6.4 (residue field and ramification index).** In the setting:

1. The residue field $Lw$ is $Kv$, so $f(L/K) = 1$.
2. We have $\Gamma \subseteq \Gamma_w \subseteq \frac{1}{p}\Gamma$, and $e(L/K)$ is $1$ or $p$.

Lean: `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin` (part 1, in an elementary form: if $Kv$ is perfect, each $y \in K[\theta]$ with $w(y) \ge 0$ has $r \in K$ with $w(y - r) > 0$, for each extension $w$ of $v$; the form for one $y$ with $y^p \in K$ is `Singularity.exists_valuation_sub_lt_one_of_pow_eq`), `Singularity.exists_valuation_pow_eq_of_mem_adjoin` (part 2: $\Gamma_w \subseteq \frac{1}{p}\Gamma$, elementwise) and `Singularity.relIndex_valueGroup_eq_one_or_eq` (part 2: $e(L/K)$ is $1$ or $p$, under the hypotheses that $v$ has rank one, in the form `MulArchimedean`, that $L = K[\theta]$ and that $f$ is not a $p$-th power). The Lean statements use a multiplicative valuation. The index is the index of the value group of $v$ in the value group of the restriction of $w$ to $K[\theta]$. The map of residue fields is not constructed in Lean.

*Proof.* 1. Let $y \in \mathcal{O}_w$, with residue $\bar{y} \in Lw$. By Lemma 4.6.1, $y^p \in K$ and $v(y^p) = pw(y) \ge 0$, so $y^p \in \mathcal{O}_v$, and the residue of $y^p$ is $\bar{y}^p$. So $\bar{y}^p$ lies in $Kv$. Since $Kv$ is perfect, $\bar{y}^p = b^p$ for some $b \in Kv$. Then $(\bar{y} - b)^p = 0$ in the field $Lw$, so $\bar{y} = b \in Kv$. Thus $Lw = Kv$.

2. The first inclusion holds because $w$ extends $v$, and the second is Lemma 4.6.1, part 2. Since $[L : K] = p$, the inequality $e(L/K)f(L/K) \le [L : K]$ (Volume 3, Corollary 2.1.3) gives $e(L/K) \le p$. For $\gamma \in \Gamma_w$ we have $p\gamma \in \Gamma$, so the finite group $\Gamma_w/\Gamma$ is killed by $p$. It is a vector space over $\mathbb{F}_p$ of finite dimension $r$, and its order is $e(L/K) = p^r \le p$. So $r = 0$ or $r = 1$. $\square$

The inequality $e(L/K)f(L/K) \le [L : K]$ is the fundamental inequality for one extension of the valuation. The proof in Volume 3 is short: elements whose values lie in distinct classes modulo $\Gamma$ are linearly independent over $K$ (Volume 3, Lemma 2.1.2). The general form, for all extensions of $v$, is in Volume 3, Theorem 3.1.2, and in the book of A. J. Engler and A. Prestel, Valued Fields, Springer (2005), Chapter 3, as the fundamental inequality.

### The values of a polynomial along a sequence

Assume that $\delta(f)$ is not a maximum. Then the values $w(\theta - h)$, $h \in K$, have the supremum $\Lambda$ and no maximum, so each of them is less than $\Lambda$. We choose $h_1, h_2, \dots \in K$ such that $\gamma_\nu = w(\theta - h_\nu)$ is strictly increasing and has the limit $\Lambda$. This is possible because $\Lambda$ is a supremum in $\mathbb{R} \cup \{\infty\}$ that is not attained: choose $h_\nu$ with $\gamma_\nu > \max(\gamma_{\nu - 1}, \Lambda - 1/\nu)$ if $\Lambda < \infty$, and with $\gamma_\nu > \max(\gamma_{\nu - 1}, \nu)$ if $\Lambda = \infty$. For $\nu < \mu$ we have $h_\mu - h_\nu = (\theta - h_\nu) - (\theta - h_\mu)$, and $\gamma_\nu < \gamma_\mu$, so
$$v(h_\mu - h_\nu) = \gamma_\nu \qquad (\nu < \mu).$$
So $(h_\nu)$ is a pseudo Cauchy sequence in the sense of Section 4.5, and $\theta$ is a limit of it.

The next lemma is the lemma of Kaplansky on the values of a polynomial along a pseudo Cauchy sequence [Kap42], in the form that we need. Kaplansky proves that for a polynomial $g$ the values $v(g(h_\nu))$ are, for large $\nu$, constant or strictly increasing. Section 4.5 has the same computation for a transcendental element (Lemma 4.5.9, part 2). Here the element $\theta$ is algebraic of degree $p$, and we use only polynomials of degree less than $p$.

**Lemma 4.6.5 (the values along the sequence).** Assume that $\delta(f)$ is not a maximum, and let $(h_\nu)$ be as above. Let $g \in K[X]$ be nonzero of degree $d < p$. Let $I = \{k : 0 \le k \le d, g_k \ne 0\}$ and $\psi_k = w(g_k(\theta))$ for $k \in I$. There are one index $k_g \in I$ and an integer $\nu_g$ such that for each $\nu \ge \nu_g$:

1. $\psi_{k_g} + k_g\gamma_\nu < \psi_k + k\gamma_\nu$ for each $k \in I$ with $k \ne k_g$;
2. $v(g(h_\nu)) = \psi_{k_g} + k_g\gamma_\nu$.

If $k_g = 0$, then $v(g(h_\nu)) = w(g(\theta))$ for $\nu \ge \nu_g$, and this value lies in $\Gamma$. If $k_g \ge 1$, the values $v(g(h_\nu))$, $\nu \ge \nu_g$, are strictly increasing. If $\Lambda = \infty$, then $k_g = 0$.

Lean: `Singularity.exists_forall_mul_pow_lt` and `Singularity.exists_valuation_eval_eq` (the case $k_g = 0$ in a pointwise form. The first statement gives one $h \in K$ such that $w(g_j(\theta)) + j\,w(\theta - h) > w(g(\theta))$ for each $j \ge 1$. The second statement gives one $h_0 \in K$ such that each $h \in K$ with $w(\theta - h) \ge w(\theta - h_0)$ has $v(g(h)) = w(g(\theta))$ and $w(g(\theta) - g(h)) > w(g(\theta))$. The Lean statements use a multiplicative valuation, so each inequality is reversed there. So in Lean the index is $k_g = 0$ for each nonzero $g$ of degree less than $p$. The Lean proof does not use the sequence $(h_\nu)$ and the index $k_g$; it uses an induction on the degree and a Newton step in $K$.) The hypothesis `MulArchimedean` of the Lean statements is the hypothesis of rank one of this section. The argument with the window for a general index $k_g$ is not in Lean.

*Proof.* The index $0$ lies in $I$, because $g_0 = g \ne 0$. For $k \in I$ the polynomial $g_k$ is nonzero of degree less than $p$, so $g_k(\theta) \ne 0$ by Lemma 4.6.1, part 1, and $\psi_k$ is finite. For $k \in I$ let $\ell_k(t) = \psi_k + kt$, a function of $t \in \mathbb{R}$. The lines $\ell_k$ have distinct slopes, so two of them meet in at most one point. Let $E$ be the finite set of these points.

The window. Choose $t_0 < \Lambda$ such that the interval $(t_0, \Lambda)$ contains no point of $E$. If $\Lambda = \infty$, take $t_0$ larger than each point of $E$. For each $t$ in the window $(t_0, \Lambda)$ the least of the numbers $\ell_k(t)$ is attained at one index, because two indices with the same value at $t$ would give a point of $E$. This index does not depend on $t$. Indeed, let $t < t'$ be in the window, with the indices $k$ at $t$ and $k'$ at $t'$, and assume $k \ne k'$. The function $\ell_k - \ell_{k'}$ is negative at $t$ and positive at $t'$, and it is continuous. So it has a zero in $(t, t')$, which is a point of $E$ in the window. This is false. Let $k_g$ be this index. Choose $\nu_g$ with $\gamma_\nu > t_0$ for $\nu \ge \nu_g$. Then part 1 holds.

Part 2. The Taylor formula at $\theta$ in $L$ gives
$$g(h_\nu) = g(\theta + (h_\nu - \theta)) = \sum_{k \in I}g_k(\theta)(h_\nu - \theta)^k.$$
The summand of index $k$ has the value $\psi_k + k\gamma_\nu = \ell_k(\gamma_\nu)$. For $\nu \ge \nu_g$ the least value is attained only at $k_g$, by part 1. So $w(g(h_\nu)) = \ell_{k_g}(\gamma_\nu)$, and $w(g(h_\nu)) = v(g(h_\nu))$ because $g(h_\nu) \in K$.

If $k_g = 0$, then $v(g(h_\nu)) = \psi_0 = w(g(\theta))$, and it lies in $\Gamma$ because it is the value of the element $g(h_\nu)$ of $K$. If $k_g \ge 1$, then $\ell_{k_g}(\gamma_\nu)$ is strictly increasing in $\nu$. If $\Lambda = \infty$, then $\ell_0(t) < \ell_k(t)$ for each $k \in I$ with $k \ge 1$ when $t$ is large, because $\ell_0$ is constant and $\ell_k$ has the slope $k > 0$. The window contains such $t$, so $k_g = 0$. $\square$

We call $k_g$ the *dominant index* of $g$ along $(h_\nu)$, as in Lemma 4.5.11. We say that $g$ is *of constant type* if $k_g = 0$, and *of increasing type* if $k_g \ge 1$. The polynomial $X^p - f$ has the values $v(h_\nu^p - f) = p\gamma_\nu$, which are strictly increasing. It has the degree $p$, so Lemma 4.6.5 does not apply to it. The proof of Theorem 4.6.6 shows that no nonzero polynomial of degree less than $p$ is of increasing type.

### The dichotomy

**Theorem 4.6.6 (the dichotomy).** In the setting:

1. Assume that $\delta(f)$ is a maximum, attained at $h \in K$. Then $v(f - h^p) \notin p\Gamma$, the value $w(\theta - h)$ does not lie in $\Gamma$, and $e(L/K) = p$. So $L/K$ is not immediate.
2. Assume that $\delta(f)$ is not a maximum. Then $L/K$ is immediate: $\Gamma_w = \Gamma$ and $Lw = Kv$.

Lean: `Singularity.valuation_sub_pow_ne_of_isLeast` (part 1: if $v(f - h^p)$ is the largest element of $A(f)$ and $f \ne h^p$, then $v(f - h^p) \ne v(a^p)$ for each $a \in K$, that is, $v(f - h^p) \notin p\Gamma$), `Singularity.valuation_sub_algebraMap_pow` (the formula $w(\theta - h)^p = v(f - h^p)$ of Lemma 4.6.1 in multiplicative notation), `Singularity.valuation_sub_algebraMap_ne_of_isLeast` (part 1: in the same case $w(\theta - h) \ne v(x)$ for each $x \in K$, that is, $w(\theta - h)$ is not a value of $v$), `Singularity.exists_valuation_eq_mul_pow_of_mem_adjoin` (each nonzero $y \in K[\theta]$ has $w(y) = v(a) + i\,w(\theta - h)$ with $a \in K^\times$ and $0 \le i < p$), `Singularity.relIndex_valueGroup_eq_of_isLeast` (the group of values of $v$ has index $p$ in the group of values of $w$ on $K[\theta]$, which is the claim $e(L/K) = p$, because $K[\theta] = L$) and `Singularity.exists_valuation_sub_lt_one_of_isLeast` (in the same case each $y \in K[\theta]$ with $w(y) \ge 0$ has $r \in K$ with $w(y - r) > 0$, so the residue fields are equal), `Singularity.exists_valuation_sub_algebraMap_lt_of_not_exists` (part 2, the first step: if $A(f)$ has no largest element, then for each $h \in K$ there is $h' \in K$ with $w(\theta - h') > w(\theta - h)$, so $\theta$ has no best approximation in $K$). The rest of part 2 is in Lean also: `Singularity.exists_valuation_sub_algebraMap_lt_of_mem_adjoin` (each nonzero $y \in K[\theta]$ has $a \in K$ with $w(y - a) > w(y)$), `Singularity.range_eq_of_not_exists` (the valuations $w$ and $v$ have the same set of values) and `Singularity.exists_valuation_sub_lt_one_of_not_exists` (each $y \in L$ with $w(y) = 0$ has $a \in K$ with $v(a) = 0$ and $w(y - a) > 0$, so the residue fields are equal). The hypothesis `MulArchimedean` of the Lean statements is the hypothesis of rank one of this section. The Lean proof does not use the completion of $K$; it uses a Newton step in $K$.

The idea of part 2 is this. An element of $L$ is $g(\theta)$ with $\deg g < p$. If $g$ is of constant type, then $w(g(\theta))$ is a value of $K$ by Lemma 4.6.5. Assume that some $g$ of degree less than $p$ is of increasing type, and take one of least degree. Then its derivative is of constant type, and a computation with Hasse derivatives shows that the linear term of $g$ is dominant. Newton's method in the completion of $K$ then gives a root $a$ of $g$ in the completion, and $a$ is as close to $\theta$ as each $h_\nu$. An element of $K$ near $a$ is then closer to $\theta$ than all the $h_\nu$, which is false.

*Proof.* Part 1. The value $v(f - h^p)$ is finite. If it lies in $p\Gamma$, Lemma 4.6.3 gives $h'$ with $v(f - h'^p) > v(f - h^p) = \delta(f)$, which contradicts the definition of $\delta(f)$. So $v(f - h^p) \notin p\Gamma$. If $w(\theta - h) \in \Gamma$, then $v(f - h^p) = pw(\theta - h) \in p\Gamma$ by Lemma 4.6.1, part 3, which is false. So $w(\theta - h) \in \Gamma_w \setminus \Gamma$, and $e(L/K) > 1$. By Lemma 4.6.4, $e(L/K) = p$.

Part 2. We choose the sequence $(h_\nu)$ as above. By Lemma 4.6.4, $Lw = Kv$. It remains to show $\Gamma_w = \Gamma$. Each element of $L^\times$ is $g(\theta)$ with $g \ne 0$ of degree less than $p$ (Lemma 4.6.1). If $g$ is of constant type, then $w(g(\theta)) \in \Gamma$ by Lemma 4.6.5. So it is enough to show the following claim: each nonzero $g \in K[X]$ of degree less than $p$ is of constant type. If $\Lambda = \infty$, this is the last statement of Lemma 4.6.5. From now on $\Lambda < \infty$. We assume that the claim is false, and we derive a contradiction in four steps.

Step 1 (a polynomial of least degree). Let $g$ be of increasing type, of the least degree $d$ among the nonzero polynomials of degree less than $p$ of increasing type. A constant is of constant type, so $1 \le d < p$. For $k \ge 1$ with $g_k \ne 0$, the polynomial $g_k$ has degree less than $d$, so it is of constant type. With the notation of Lemma 4.6.5 for $g$, this gives, for $\nu$ large,
$$v(g_k(h_\nu)) = w(g_k(\theta)) = \psi_k \qquad (k \in I, k \ge 1). \tag{1}$$
Here we apply the statement on the case $k_g = 0$ of Lemma 4.6.5 to the polynomial $g_k$, whose value at $\theta$ is $\psi_k$. There are finitely many $k$, so one bound on $\nu$ serves for all of them.

Step 2 (the linear term is dominant). Let $k = k_g \ge 1$ be the dominant index of $g$, and assume that $k \ge 2$. By the rule for Hasse derivatives, $(g_1)_{k - 1} = \binom{k}{1}g_k = kg_k$. Since $2 \le k \le d < p$, the integer $k$ is a nonzero element of the prime field. So $(g_1)_{k - 1} \ne 0$, hence $g_1 \ne 0$, and $w((g_1)_{k - 1}(\theta)) = w(g_k(\theta)) = \psi_k$. The polynomial $g_1$ has degree less than $d$, so it is of constant type. Part 1 of Lemma 4.6.5 for $g_1$, with its dominant index $0$ and the index $k - 1 \ge 1$, gives for $\nu$ large
$$\psi_1 < \psi_k + (k - 1)\gamma_\nu, \quad\text{that is,}\quad \psi_1 + \gamma_\nu < \psi_k + k\gamma_\nu.$$
Here $\psi_1 = w(g_1(\theta))$, and $1 \in I$. This contradicts part 1 of Lemma 4.6.5 for $g$, by which the index $k$ gives the least value. So $k_g = 1$. By Lemma 4.6.5 and by (1) there is $\nu_0$ such that for each $\nu \ge \nu_0$:
$$v(g(h_\nu)) = \psi_1 + \gamma_\nu, \qquad v(g_k(h_\nu)) = \psi_k \ (k \in I, k \ge 1), \qquad \psi_k + k\gamma_\nu > \psi_1 + \gamma_\nu \ (k \in I, k \ge 2). \tag{2}$$

Step 3 (a root of $g$ in the completion). Let $(\hat{L}, \hat{w})$ be a completion of $(L, w)$, and let $\hat{K}$ be the closure of $K$ in $\hat{L}$. It is a subfield, it is complete because it is closed in a complete field, and $K$ is dense in it. Its value group is $\Gamma$: for $y \in \hat{K}^\times$ choose $c \in K$ with $\hat{w}(y - c) > \hat{w}(y)$; then $\hat{w}(y) = v(c)$. A complete field of rank one is henselian [Kuh-book], so Hensel's lemma holds in $\hat{K}$ in the form of Section 4.5: if $Q \in \mathcal{O}_{\hat{K}}[Y]$ and $b \in \mathcal{O}_{\hat{K}}$ satisfy $\hat{w}(Q(b)) > 0$ and $\hat{w}(Q'(b)) = 0$, then $Q$ has a root $Y^* \in \mathcal{O}_{\hat{K}}$ with $\hat{w}(Y^* - b) > 0$.

Let $\nu \ge \nu_0$. By (2), $g(h_\nu) \ne 0$ and $g_1(h_\nu) = g'(h_\nu) \ne 0$. Let $\epsilon_\nu = g(h_\nu)/g_1(h_\nu) \in K$. Then $v(\epsilon_\nu) = (\psi_1 + \gamma_\nu) - \psi_1 = \gamma_\nu$. Let
$$G_\nu(Y) = \frac{g(h_\nu + \epsilon_\nu Y)}{g(h_\nu)} = \sum_{k \in I}c_kY^k, \qquad c_k = \frac{g_k(h_\nu)\epsilon_\nu^k}{g(h_\nu)}.$$
Then $c_0 = 1$, $c_1 = g_1(h_\nu)\epsilon_\nu/g(h_\nu) = 1$, and for $k \in I$ with $k \ge 2$, by (2),
$$v(c_k) = \psi_k + k\gamma_\nu - (\psi_1 + \gamma_\nu) > 0.$$
So $G_\nu = 1 + Y + \sum_{k \ge 2}c_kY^k$ lies in $\mathcal{O}_v[Y]$. Let $b = -1$. Then $G_\nu(-1) = \sum_{k \ge 2}c_k(-1)^k$ has a positive value, and $G_\nu'(-1) = 1 + \sum_{k \ge 2}kc_k(-1)^{k - 1}$ has the value $0$. Hensel's lemma gives a root $Y_\nu^* \in \mathcal{O}_{\hat{K}}$ of $G_\nu$ with $\hat{w}(Y_\nu^* + 1) > 0$, so $\hat{w}(Y_\nu^*) = 0$. Let $a_\nu = h_\nu + \epsilon_\nu Y_\nu^* \in \hat{K}$. Then $g(a_\nu) = g(h_\nu)G_\nu(Y_\nu^*) = 0$ and
$$\hat{w}(a_\nu - h_\nu) = v(\epsilon_\nu) + \hat{w}(Y_\nu^*) = \gamma_\nu.$$

Uniqueness in the ball. Let $\nu \ge \nu_0$, and let $a \in \hat{K}$ be a root of $g$ with $\hat{w}(a - h_\nu) \ge \gamma_\nu$. We show $a = a_\nu$. Write $a = h_\nu + \epsilon_\nu Y_1$. Then $\hat{w}(Y_1) \ge 0$ and $G_\nu(Y_1) = g(a)/g(h_\nu) = 0$. Let $Y_2 = Y_\nu^*$. Then
$$0 = G_\nu(Y_1) - G_\nu(Y_2) = (Y_1 - Y_2)\Big(1 + \sum_{k \ge 2}c_k\sum_{i = 0}^{k - 1}Y_1^iY_2^{k - 1 - i}\Big).$$
The sum in the bracket has a positive value, because $v(c_k) > 0$ and $\hat{w}(Y_1), \hat{w}(Y_2) \ge 0$. So the bracket is not zero, $Y_1 = Y_2$, and $a = a_\nu$.

Let $\nu_0 \le \nu < \mu$. Then $\hat{w}(a_\mu - h_\nu) \ge \min(\hat{w}(a_\mu - h_\mu), v(h_\mu - h_\nu)) = \min(\gamma_\mu, \gamma_\nu) = \gamma_\nu$. By the uniqueness, $a_\mu = a_\nu$. So there is one root $a = a_{\nu_0}$ of $g$ in $\hat{K}$ with
$$\hat{w}(a - h_\mu) = \gamma_\mu \qquad \text{for each } \mu \ge \nu_0.$$

Step 4 (the contradiction). For each $\mu \ge \nu_0$ we have $\hat{w}(\theta - a) \ge \min(w(\theta - h_\mu), \hat{w}(h_\mu - a)) = \gamma_\mu$. The $\gamma_\mu$ have the limit $\Lambda$, so $\hat{w}(\theta - a) \ge \Lambda$. The number $\Lambda$ is finite, and $K$ is dense in $\hat{K}$, so there is $c \in K$ with $\hat{w}(a - c) > \Lambda$. Then
$$w(\theta - c) = \hat{w}(\theta - c) \ge \min(\hat{w}(\theta - a), \hat{w}(a - c)) \ge \Lambda.$$
But $w(\theta - c)$ is one of the values $w(\theta - h)$, $h \in K$, and each of them is less than $\Lambda$, because the supremum $\Lambda$ is not attained. This is the contradiction. So each nonzero $g$ of degree less than $p$ is of constant type, $\Gamma_w = \Gamma$, and $L/K$ is immediate. $\square$

We say where the proof uses that $v$ has rank one. The values lie in $\mathbb{R}$, so the supremum $\Lambda$ exists and is the limit of a sequence $\gamma_\nu$. The window of Lemma 4.6.5 is an interval of real numbers. In Step 3 the completion $\hat{K}$ is henselian, because $v$ has rank one; for a valuation of higher rank a complete field need not be henselian. In Step 4 we use that $K$ is dense in $\hat{K}$, so that some $c \in K$ is closer to $a$ than the real number $\Lambda$. In rank one the henselization $K^h$ of $K$ lies in $\hat{K}$ [Kuh-book], so $K$ is also dense in $K^h$.

The case $\Lambda = \infty$ has a second proof. Then $(h_\nu)$ is a Cauchy sequence with the limit $\theta$ in $\hat{L}$. So $\theta$ lies in $\hat{K}$, and $L \subseteq \hat{K}$. The extension $\hat{K}/K$ is immediate, by the argument for the value group in Step 3 and the same argument for the residues. So $L/K$ is immediate. The proof above does not need the completion in this case.

### The defect

**Corollary 4.6.7 (maximum and defect).** In the setting:

1. The supremum $\delta(f)$ is a maximum if and only if $L/K$ is not immediate. In this case $e(L/K) = p$ and $f(L/K) = 1$.
2. Assume that $\delta(f)$ is not a maximum and that $(K, v)$ is henselian. Then the defect $d(L/K) = [L : K]/(e(L/K)f(L/K))$ of Volume 3, Definition 3.2.1, is $p$.

Lean: `Singularity.relIndex_valueGroup_eq_iff_exists` (part 1: $e(L/K) = p$ if and only if $\delta(f)$ is a maximum, under the hypotheses of `Singularity.relIndex_valueGroup_eq_one_or_eq`), `Singularity.relIndex_valueGroup_eq_one_of_not_exists` (part 1: $e(L/K) = 1$ if $\delta(f)$ is not a maximum) and `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin` (part 1: the residue field does not grow, so $f(L/K) = 1$ in an elementary form). Part 2 is not in Lean, because the defect of Volume 3, Definition 3.2.1, and henselian fields are not defined in the Lean project.

*Proof.* 1. If $\delta(f)$ is a maximum, then $e(L/K) = p$ by Theorem 4.6.6, part 1, so $L/K$ is not immediate. If $\delta(f)$ is not a maximum, then $L/K$ is immediate by Theorem 4.6.6, part 2. The residue degree is $1$ by Lemma 4.6.4.

2. By Theorem 4.6.6, part 2, $e(L/K) = f(L/K) = 1$, and $[L : K] = p$ by Lemma 4.6.1. So $d(L/K) = p$. $\square$

We say where the hypothesis that $K$ is henselian enters. The defect of Volume 3, Definition 3.2.1, is defined for a henselian field, because there $v$ has one extension $w$ to $L$, and the degree is $[L : K] = d(L/K)\,e(L/K)\,f(L/K)$. By the theorem of Ostrowski (Volume 3, Theorem 3.1.4), $d(L/K)$ is a power of $p$. In our setting the extension $w$ is unique for each $K$ (Lemma 4.6.1), so the number $p/(e(L/K)f(L/K))$ is $p$ in the immediate case also when $K$ is not henselian. For a field that is not henselian, Volume 3 and [Kuh-book] define the defect through the henselization. Example 4.6.8 shows how to pass to the henselization in one case. The direction "immediate implies no maximum" of part 1 is also the remark at the end of Section 4.3 and Volume 3, Proposition 3.2.3. The direction "no maximum implies immediate" is the content of Theorem 4.6.6, part 2.

### Examples

**Example 4.6.8 (an example of the type of F. K. Schmidt).** Let $k$ be a perfect field of characteristic $p$, let $t$ be a variable, and let $v$ be the $t$-adic valuation of the field $k((t))$ of Laurent series. Let $s = \sum_{i \ge 0}c_it^{pi} \in k[[t^p]]$ with $c_i \in k$, and assume that $s$ is transcendental over $k(t)$. Let $K = k(t, s) \subseteq k((t))$, with the restriction of $v$, and let $f = s$.

1. The setting holds. The value group of $K$ is $\mathbb{Z}$, because it contains $v(t) = 1$ and lies in $\mathbb{Z}$. The residue field of $K$ contains $k$ and lies in the residue field $k$ of $k((t))$, so it is $k$, which is perfect.
2. $s \notin K^p$. The elements $t$ and $s^p$ are algebraically independent over $k$, because $s$ is transcendental over $k(t)$. So $k(t, s^p)$ is a field of rational functions in two variables. The element $s$ is transcendental over $k(t)$, so $[k(t)(s) : k(t)(s^p)] = p$, and $s \notin k(t, s^p)$. Since $k$ is perfect, $K^p = k(t^p, s^p) \subseteq k(t, s^p)$. So $s \notin K^p$.
3. $\delta(s) = \infty$, and it is not a maximum. Let $\sigma = \sum_{i \ge 0}c_i^{1/p}t^i \in k[[t]]$. Then $\sigma^p = s$. Let $h_n = \sum_{i < n}c_i^{1/p}t^i \in k[t] \subseteq K$. Then $s - h_n^p = \sum_{i \ge n}c_it^{pi}$ has a value $\ge pn$. So $\delta(s) = \infty$. The values $v(s - h^p)$ are finite, because $s \notin K^p$, so $\delta(s)$ is not a maximum.
4. $L = K(\sigma)$ is immediate over $K$. Theorem 4.6.6, part 2, gives this. We also see it directly. The root $\theta$ of $X^p - s$ is $\sigma$, and $L = K(\sigma) \subseteq k((t))$. The value group of $L$ lies between $\mathbb{Z}$ and $\mathbb{Z}$, and its residue field lies between $k$ and $k$.
5. The defect. The field $k((t))$ is complete of rank one, so it is henselian [Kuh-book]. By the universal property of the henselization [Kuh-book], a henselization $K^h$ of $K$ embeds in $k((t))$ over $K$, and we take $K^h \subseteq k((t))$. The extension $K^h/K$ is separable algebraic. The element $\sigma$ is purely inseparable of degree $p$ over $K$, and $K^h/K$ is separable algebraic. So $\sigma \notin K^h$: an element that is both separable and purely inseparable over $K$ lies in $K$. Thus $s \notin (K^h)^p$, and Lemma 4.6.1 for $K^h$ gives $[K^h(\sigma) : K^h] = p$. The field $K^h(\sigma) \subseteq k((t))$ has the value group $\mathbb{Z}$ and the residue field $k$. So $K^h(\sigma)/K^h$ is immediate of degree $p$ over a henselian field, and its defect is $p$.

Such an $s$ exists. Take $c_i \in \{0, 1\} \subseteq \mathbb{F}_p$. There are uncountably many sequences $(c_i)$, and distinct sequences give distinct series $s$. The field $\mathbb{F}_p(t)$ is countable. So it has countably many polynomials, each with finitely many roots in $\mathbb{F}_p((t))$, and only countably many elements of $\mathbb{F}_p((t))$ are algebraic over $\mathbb{F}_p(t)$. So some $s \in \mathbb{F}_p[[t^p]]$ is transcendental over $\mathbb{F}_p(t)$. This $s$ is transcendental over $k(t)$. Let $\sum_ja_js^j = 0$ with $a_j \in k[t]$. Choose finitely many elements $e_\beta$ of $k$ that are linearly independent over $\mathbb{F}_p$, such that $a_j = \sum_\beta e_\beta a_{j\beta}$ with $a_{j\beta} \in \mathbb{F}_p[t]$. Then $\sum_\beta e_\beta b_\beta = 0$ with $b_\beta = \sum_ja_{j\beta}s^j \in \mathbb{F}_p((t))$. The coefficient of each power of $t$ gives a linear relation of the $e_\beta$ with coefficients in $\mathbb{F}_p$, so all these coefficients are zero, and $b_\beta = 0$ for each $\beta$. Since $s$ is transcendental over $\mathbb{F}_p(t)$, each $a_{j\beta}$ is zero, so each $a_j$ is zero.

The valuation ring $\mathcal{O}_v$ of $K$ is a discrete valuation ring. It is not a localization of a finitely generated $k$-algebra: such a ring of dimension 1 in the field $K$ of transcendence degree 2 would have a residue field of transcendence degree 1 over $k$, but the residue field is $k$. So the example does not contradict the remark on discrete valuation rings in Section 4.3, where $\delta(f)$ is always a maximum.

This statement is not in Lean.

**Example 4.6.9 (a maximum).** Let $k$ be a perfect field of characteristic $p$, let $K = k(t)$, and let $v$ be the $t$-adic valuation, with $\Gamma = \mathbb{Z}$ and $Kv = k$.

1. $f = t$. For $h \in K$ the value $v(h^p) = pv(h)$ lies in $p\mathbb{Z} \cup \{\infty\}$, and $v(t) = 1 \notin p\mathbb{Z}$. So the two values differ, and $v(t - h^p) = \min(1, pv(h)) \le 1$, with equality for $h = 0$. Thus $\delta(t) = 1$ is a maximum at $h = 0$, and $1 \notin p\mathbb{Z}$, as Theorem 4.6.6, part 1, says. Here $\theta = t^{1/p}$ and $w(\theta) = 1/p \notin \mathbb{Z}$. So $\Gamma_w = \frac{1}{p}\mathbb{Z}$ and $e(L/K) = p$.
2. $f = t^p + t^{p + 1}$. First $h = 0$: $v(f) = p \in p\mathbb{Z}$. The improvement lemma applies with $a = t$. The unit is $u = f/t^p = 1 + t$, with the residue $1 = 1^p$, so $r = 1$ and $h' = 0 + 1 \cdot t = t$. Then $f - t^p = t^{p + 1}$ has the value $p + 1 \notin p\mathbb{Z}$. This is the maximum: for $h \in K$ we have $f - h^p = t^{p + 1} - (h - t)^p$, and the values $p + 1$ and $pv(h - t)$ differ, so $v(f - h^p) = \min(p + 1, pv(h - t)) \le p + 1$. Thus $\delta(f) = p + 1$ is attained at $h = t$, $w(\theta - t) = (p + 1)/p \notin \mathbb{Z}$, and $e(L/K) = p$.

Lean: `Singularity.valuation_sub_pow_eq_max` and `Singularity.valuation_le_valuation_sub_pow_of_forall_ne` (if $v(f) \notin p\Gamma$, then $v(f - h^p) = \min(v(f), pv(h))$ for each $h$, so $\delta(f) = v(f)$ is a maximum at $h = 0$), `Singularity.valuation_ne_of_pow_eq` (in the same case $w(\theta)$ is not a value of $v$), `Singularity.idealX_valuation_pow_ne_X`, `Singularity.idealX_valuation_X_sub_pow`, `Singularity.idealX_valuation_X_sub_zero_pow_le` and `Singularity.idealX_valuation_ne_of_pow_eq_X` (part 1 for the $t$-adic valuation of $k(t)$ and a prime $p$), `Singularity.pow_add_pow_succ_sub_pow` (the identity $f - h^p = t^{p + 1} - (h - t)^p$), `Singularity.idealX_valuation_pow_ne_X_pow_succ`, `Singularity.idealX_valuation_X_pow_add_sub_pow`, `Singularity.idealX_valuation_X_pow_add_sub_X_pow_le` and `Singularity.idealX_valuation_sub_X_ne` (part 2, for $k$ of characteristic $p$). The Lean statements use the multiplicative valuation `(Polynomial.idealX k).valuation (RatFunc k)`, with $v(t) = \exp(-1)$, so each inequality is reversed there. The field $k$ need not be perfect in Lean. The Lean statements take the extension $w$ as a hypothesis. The construction of $w$, the equalities $\Gamma_w = \frac{1}{p}\mathbb{Z}$ and $e(L/K) = p$ in this example, $Kv = k$, and the step with the improvement lemma at $h = 0$ in part 2 are not in Lean.

The next example shows that the purely inseparable step is not the only source of defect. A field can be perfect, so that it has no extension $K(f^{1/p})$ at all, and still have immediate extensions of degree $p$. These are Artin-Schreier extensions, the separable sister case of this section.

**Example 4.6.10 (a field where an Artin-Schreier extension is immediate).** Let $k$ be an algebraically closed field of characteristic $p$, let $K_0 = k((t))$ with the $t$-adic valuation, and let $K$ be the perfect hull of $K_0$ in an algebraic closure. As in Volume 3, Section 3.2, with $k$ in place of $\mathbb{F}_p$, we have $K = \bigcup_{m \ge 0}K_m$ with $K_m = k((t^{1/p^m}))$. The valuation of $K$ has the value group $\Gamma = \mathbb{Z}[1/p]$ and the residue field $k$. The field $K$ is algebraic over the complete field $K_0$ of rank one, so it is henselian (Volume 3, Section 3.1). Let $\vartheta$ be a root of $X^p - X - 1/t$, and let $L = K(\vartheta)$.

1. No purely inseparable step. The field $K$ is perfect, so $K^p = K$, and there is no $f \in K \setminus K^p$. The theory of this section is empty for $K$.
2. $1/t$ is not of the form $y^p - y$ with $y \in K$. Assume that $y \in K$ and $y^p - y = 1/t$. Then $y \in K_N$ for some $N \ge 0$. Let $\varpi = t^{1/p^N}$, and write $y = \sum_jy_j\varpi^j$ as a Laurent series in $\varpi$, with $y_j \in k$ and only finitely many $j < 0$ with $y_j \ne 0$. Then $1/t = \varpi^{-p^N}$, and
$$y^p - y = \sum_jy_j^p\varpi^{pj} - \sum_jy_j\varpi^j.$$
For each $m \in \mathbb{Z}$ the coefficient of $\varpi^m$ gives $y_m = y_{m/p}^p - \epsilon_m$ if $p \mid m$, and $y_m = -\epsilon_m$ if $p \nmid m$, where $\epsilon_m = 1$ for $m = -p^N$ and $\epsilon_m = 0$ otherwise. We use the exponents $m = -p^i$. If $N \ge 1$, then $y_{-1} = 0$, and by induction $y_{-p^i} = y_{-p^{i - 1}}^p = 0$ for $1 \le i < N$. Then $y_{-p^N} = y_{-p^{N - 1}}^p - 1 = -1$. If $N = 0$, then directly $y_{-1} = -1$. For $i > N$ we get by induction $y_{-p^i} = y_{-p^{i - 1}}^p = (-1)^p = -1$. So $y_j \ne 0$ for the infinitely many negative exponents $j = -p^i$, $i \ge N$. This is false for a Laurent series.
3. $[L : K] = p$. The roots of $X^p - X - 1/t$ are $\vartheta + i$ with $i \in \mathbb{F}_p$. By part 2 none of them lies in $K$, so the polynomial is irreducible over $K$ (Volume 3, proof of Proposition 3.2.5). The extension $L/K$ is separable and normal, so it is a Galois extension of degree $p$.
4. $L/K$ is immediate. Since $K$ is henselian, $v$ has one extension $w$ to $L$. For each automorphism $\sigma$ of $L/K$ the valuation $w \circ \sigma$ also extends $v$, so $w \circ \sigma = w$. Let $y \in L^\times$, and let $N(y) = \prod_\sigma\sigma(y) \in K$ be its norm. Then $v(N(y)) = \sum_\sigma w(\sigma(y)) = pw(y)$, so $w(y) \in \frac{1}{p}\Gamma$. But $\Gamma = \mathbb{Z}[1/p]$ is divisible by $p$, so $\frac{1}{p}\Gamma = \Gamma$, and $\Gamma_w = \Gamma$. The residue field $Lw$ is a finite extension of $Kv = k$, by Volume 3, Corollary 2.1.3, and $k$ is algebraically closed, so $Lw = k$. Thus $e(L/K) = f(L/K) = 1$.
5. The defect. The field $K$ is henselian, so $d(L/K) = p/(1 \cdot 1) = p$.
6. Each extension of degree $p$ of $K$ is immediate. Let $L'/K$ be an extension of degree $p$, and let $w'$ be the extension of $v$ to $L'$. By the theorem of Ostrowski (Volume 3, Theorem 3.1.4), $p = d(L'/K)\,e(L'/K)\,f(L'/K)$, and $d(L'/K)$ is a power of $p$. As in part 4, the residue field of $L'$ is $k$, so $f(L'/K) = 1$, and $e(L'/K)$ is $1$ or $p$. The index $e(L'/K)$ is the order of the group $\Gamma_{w'}/\Gamma$, so $e(L'/K)\,\Gamma_{w'} \subseteq \Gamma$. Assume that $e(L'/K) = p$, and let $\gamma \in \Gamma_{w'}$. Then $p\gamma \in \Gamma = p\Gamma$, so $p\gamma = p\gamma'$ with $\gamma' \in \Gamma$. The group $\Gamma_{w'}$ has no torsion, so $\gamma = \gamma' \in \Gamma$. Then $\Gamma_{w'} = \Gamma$ and $e(L'/K) = 1$, and this is a contradiction. So $e(L'/K) = f(L'/K) = 1$ and $d(L'/K) = p$. Part 3 shows that $K$ has an extension of degree $p$, so the statement is not empty.

Lean: `Singularity.artinSchreierPoly_irreducible_or_splits` (the polynomial $X^p - X - a$ is irreducible or splits, as used in part 3). Parts 2, 4, 5 and 6 are not in Lean.

Volume 3, Proposition 3.2.5, proves the same statements for $k = \mathbb{F}_p$, with a computation of the values in each $K_m(\vartheta)$. In part 4 we used the norm instead. The point of the example for this chapter is this. Over the field $K$ each extension of degree $p$ of the form $K(f^{1/p})$ is excluded, but a defect of degree $p$ still occurs. In Kuhlmann's study of the defect [Kuh10b] the Artin-Schreier case has an analogue of $\delta(f)$, the distance of $\vartheta$ to $K$, and the improvement lemma has an analogue for $X^p - X$ in place of $X^p$. We do not prove these analogues here. The steps of degree $p$ of Sections 4.3 to 4.5 are purely inseparable, and this chapter does not treat Artin-Schreier steps.

### What this section does not prove

The results above describe one extension of degree $p$ of a valued field of rank one. We list what they do not give.

- A classification of the defect extensions. Theorem 4.6.6 says when $K(f^{1/p})/K$ has a defect, but it does not say which defect extensions occur, and it does not separate them into kinds. Kuhlmann divides the Artin-Schreier defect extensions into dependent and independent ones [Kuh10b]. We do not prove this classification, and we do not treat the purely inseparable analogue.
- The structure of $A(f)$. We prove that $A(f)$ has a maximum or not, and we compute $e(L/K)$ in both cases. We do not describe the set $A(f)$ as a cut of $\Gamma$ or of its divisible hull, and we do not compute $\delta(f)$ from other data of $f$. The Lean file of the improvement lemma also does not prove such a description.
- Higher rank. The proofs use the rank one in the places listed after Theorem 4.6.6. We do not state the dichotomy for a valuation of higher rank.
- A regular center. The section works with valued fields only. It does not give a regular center of a step of degree $p$ on a model, and it does not give the hypotheses $\mathrm{WLM}(n, k)$ of Section 4.3 or $\mathrm{FLM}(n, k)$ of Section 4.4. Section 4.5 treats one case with $\delta(f)$ not a maximum.

Local uniformization in characteristic $p$ in transcendence degree 4 or more is open (Volume 9, Conjecture 2.3.1, for transcendence degree 4). Resolution of singularities in characteristic $p$ in dimension 4 or more is open. This section does not prove either of them.

We state the status of the parts of this section in plain words.

- Lemmas 4.6.1, 4.6.3 and 4.6.4 are standard facts. We prove them here in full.
- Lemma 4.6.5 is a form of a lemma of Kaplansky [Kap42]. We prove it here in full.
- Theorem 4.6.6 and Corollary 4.6.7 are classical. We prove them here in full. The proof of part 2 of Theorem 4.6.6 uses Kaplansky's method, Hensel's lemma in the completion, and the density of $K$ in its completion.
- Examples 4.6.8 to 4.6.10 are classical examples. We give the full computations.
- The improvement lemma, part 1 of Theorem 4.6.6 with the claim $e(L/K) = p$, the formula of Lemma 4.6.1, part 3, part 2 of Theorem 4.6.6 and the case $k_g = 0$ of Lemma 4.6.5 are in Lean.

### References and remarks

Pseudo Cauchy sequences and the values of a polynomial along them are from Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942) [Kap42]. The fundamental inequality, the defect and the theorem of Ostrowski are in Volume 3, Sections 2.1, 3.1 and 3.2, in the book of A. J. Engler and A. Prestel, Valued Fields, Springer (2005), Chapter 3, and in [Kuh-book]. The facts that a complete field of rank one is henselian and that the henselization of a field of rank one lies in its completion are in [Kuh-book]. Artin-Schreier defect extensions and their classification are in F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010) [Kuh10b]. The example of a discrete valuation ring with an inseparable completion, as in Example 4.6.8, goes back to F. K. Schmidt. The improvement lemma and the elementary parts of Theorem 4.6.6 are in the Lean file `Singularity/Valuation/PthPowerApproximation.lean`, where the valuations are multiplicative.
