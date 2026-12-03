---
title: The inequality
nodes: [SG0000000Y]
sources: [Abh56, ZS2, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The inequality

In this section $(L/K, w)$ is an extension of valued fields, as at the end of Section 1.3. So $w$ is a valuation of $L$, its restriction to $K$ is $v$, $\Gamma_v \subseteq \Gamma_w$ and $Kv \subseteq Lw$. We prove one lemma on linear independence, and we deduce the Abhyankar inequality from it.

*Why these two invariants.* Let $v$ be a valuation of a function field $K/k$. The valuation sees the field through two objects, the value group $\Gamma_v$ and the residue field $Kv$, and each of them has a size that we can compare with $\operatorname{trdeg}(K/k)$, the number of independent variables of $K$. The rational rank $\operatorname{rr} \Gamma_v$ counts values that are independent over $\mathbb{Z}$. If $v(x_1), \dots, v(x_r)$ are independent, then distinct monomials in the $x_i$ have distinct values, so no cancellation occurs among them, and the $x_i$ behave like independent variables. The transcendence degree $\operatorname{trdeg}(Kv/k)$ counts residues that are algebraically independent. If $\bar{y}_1, \dots, \bar{y}_s$ are independent, then a polynomial relation among the $y_j$ reduces to a relation among the residues, so the $y_j$ also behave like independent variables. The Abhyankar inequality says that the $r + s$ elements are algebraically independent together, so $r + s \le \operatorname{trdeg}(K/k)$. Other invariants are not bounded by the dimension in this simple way. The value group need not be finitely generated (Section 1.6), and the rank is bounded only through the rational rank (Proposition 1.2.5). The two invariants also have a geometric meaning. The rank is the dimension of $\mathcal{O}_v$ (Corollary 1.2.4), and $\operatorname{trdeg}(Kv/k)$ is the dimension $\dim v$ of Section 1.4, which bounds the dimension of the center of $v$ on each model. So the inequality bounds the size of the valuation ring and of its centers by the dimension of the variety.

*Where it is used.* Section 2.2 studies the case of equality. A valuation with equality is an *Abhyankar valuation*. Its value group is $\mathbb{Z}^r$, its residue field is finitely generated, and it is a monomial valuation on a subfield $K_0$ over which $K$ is finite (Lemma 2.2.1). Volume 5, Chapter 2, proves local uniformization for these valuations: for monomial valuations in Volume 5, Theorem 2.1.5, and for Abhyankar valuations with a separable residue field in Volume 5, Theorem 2.2.1 (see also Theorem 4.2.1 of this volume). The inequality also gives the classification of the valuations of the plane in Example 2.4.4. Corollary 2.1.3, the bound $ef \le n$, is the first step of the fundamental inequality of Chapter 3.

### Independent elements

**Definition 2.1.1 (ramification index, residue degree).** The *ramification index* of $(L/K, w)$ is the index $e = (\Gamma_w : \Gamma_v)$, and the *residue degree* is $f = [Lw : Kv]$. Each of them can be infinite.

**Lemma 2.1.2 (independence lemma).** Let $x_1, \dots, x_m \in L^\times$ be elements whose values $w(x_i)$ lie in distinct cosets of $\Gamma_v$ in $\Gamma_w$. Let $y_1, \dots, y_n \in \mathcal{O}_w$ be elements whose residues $\bar{y}_1, \dots, \bar{y}_n$ are linearly independent over $Kv$. Then for all $c_{ij} \in K$,
$$w\Big(\sum_{i,j} c_{ij}x_iy_j\Big) = \min_{i,j}\big(v(c_{ij}) + w(x_i)\big).$$
In particular the $mn$ elements $x_iy_j$ are linearly independent over $K$.

Lean: `Singularity.exists_valuation_sum_eq_max`, and `Singularity.linearIndependent_of_valuation_mul_eq` for the case $n = 1$ and $y_1 = 1$

*Proof.* Fix $i$ and let $s_i = \sum_j c_{ij}y_j$. We first show that $w(s_i) = \min_j v(c_{ij})$. If all $c_{ij}$ are 0 this is clear. Otherwise choose $j_0$ with $v(c_{ij_0})$ minimal, and let $c = c_{ij_0}$. Then $s_i/c = \sum_j (c_{ij}/c)y_j$, and each $c_{ij}/c$ is in $\mathcal{O}_v$. Its residue is $\sum_j \overline{c_{ij}/c}\,\bar{y}_j$. This is not 0, because the $\bar{y}_j$ are independent and the coefficient of $\bar{y}_{j_0}$ is 1. So $w(s_i/c) = 0$ and $w(s_i) = v(c)$.

Now $\sum_{i,j} c_{ij}x_iy_j = \sum_i x_is_i$. For each $i$ with $s_i \ne 0$, the value $w(x_is_i) = w(x_i) + w(s_i)$ lies in the coset $w(x_i) + \Gamma_v$. These cosets are distinct, so the nonzero terms $x_is_i$ have distinct values. By Lemma 1.1.3 the value of the sum is the least of these values. This is the formula. If not all $c_{ij}$ are 0, the right side is finite, so the sum is not 0. $\square$

**Corollary 2.1.3.** Let $L/K$ be finite of degree $n$. Then $ef \le n$. If $L/K$ is algebraic, then $\Gamma_w/\Gamma_v$ is a torsion group and $Lw/Kv$ is algebraic.

Lean: `Singularity.card_quotient_mul_finrank_residueField_le_finrank` (the claim $ef \le n$), `Singularity.finite_quotient_valueGroup_of_finiteDimensional`, `Singularity.finiteDimensional_residueField_of_finiteDimensional` (the claims that $e$ and $f$ are finite), `Singularity.linearIndependent_mul_of_valuation` (the $mn'$ independent elements of the proof), `Singularity.finite_quotient_of_valuation_mem`, `Singularity.finiteDimensional_residueField_of_residue_mem` (the finiteness of $e$ and $f$, for $K$ a subfield of $L$). The claims for an algebraic extension that is not finite are not in Lean yet.

*Proof.* If $e \ge m$ and $f \ge n'$, choose $x_1, \dots, x_m$ with values in distinct cosets and $y_1, \dots, y_{n'}$ with independent residues. Lemma 2.1.2 gives $mn'$ elements of $L$ that are independent over $K$, so $mn' \le n$. Thus $e$ and $f$ are finite and $ef \le n$. If $L/K$ is algebraic, each element of $L$ lies in a finite subextension $L'$. The value of the element is then in $\Gamma_{w|L'}$, which has finite index over $\Gamma_v$, and its residue, if it is defined, is algebraic over $Kv$. $\square$

### The relative inequality

**Theorem 2.1.4 (relative Abhyankar inequality).** Let $(L/K, w)$ be an extension of valued fields. Then
$$\operatorname{rr}(\Gamma_w/\Gamma_v) + \operatorname{trdeg}(Lw/Kv) \le \operatorname{trdeg}(L/K).$$
More precisely, let $x_1, \dots, x_r \in L^\times$ be elements whose values are linearly independent over $\mathbb{Z}$ modulo $\Gamma_v$, and let $y_1, \dots, y_s \in \mathcal{O}_w$ be elements whose residues are algebraically independent over $Kv$. Then $x_1, \dots, x_r, y_1, \dots, y_s$ are algebraically independent over $K$.

Lean: `Singularity.abhyankar_inequality_relative`, `Singularity.algebraicIndependent_sumElim_of_hasExtension`

Here $\operatorname{rr}(\Gamma_w/\Gamma_v) = \dim_\mathbb{Q}((\Gamma_w/\Gamma_v) \otimes \mathbb{Q})$. It is the largest number of elements of $\Gamma_w$ that are linearly independent over $\mathbb{Z}$ modulo $\Gamma_v$. Elements $\gamma_1, \dots, \gamma_r$ are *linearly independent modulo $\Gamma_v$* if $\sum a_i\gamma_i \in \Gamma_v$ with $a_i \in \mathbb{Z}$ implies $a_1 = \dots = a_r = 0$. The first statement follows from the second. Indeed, if $\operatorname{trdeg}(L/K)$ is infinite there is nothing to prove. Otherwise the second statement gives $r + s \le \operatorname{trdeg}(L/K)$ for each choice of $r$ independent values and $s$ independent residues, so both invariants are finite, and their sum is at most $\operatorname{trdeg}(L/K)$.

*Proof.* Let $\gamma_i = w(x_i)$. For $a \in \mathbb{N}^r$ the monomial $x^a$ has value $a \cdot \gamma$. If $a \ne a'$, then $a \cdot \gamma - a' \cdot \gamma = \sum (a_i - a'_i)\gamma_i$ is not in $\Gamma_v$, by the independence modulo $\Gamma_v$. So distinct monomials $x^a$ have values in distinct cosets of $\Gamma_v$. For $b \in \mathbb{N}^s$ the monomial $y^b$ is in $\mathcal{O}_w$ with residue $\bar{y}^b$. Distinct monomials in algebraically independent elements are linearly independent, so the residues $\bar{y}^b$ are linearly independent over $Kv$. Let $F = \sum_{a,b} c_{ab}X^aY^b$ be a nonzero polynomial over $K$. Apply Lemma 2.1.2 to the finitely many $x^a$ and $y^b$ that occur in $F$. It gives $F(x, y) \ne 0$. $\square$

**Theorem 2.1.5 (Abhyankar inequality).** Let $K/k$ be a field extension and let $v$ be a valuation of $K/k$. Then
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/k) \le \operatorname{trdeg}(K/k).$$

Node: SG0000000Y · Lean: `Singularity.abhyankar_inequality`

*Proof.* Apply Theorem 2.1.4 to $(K/k, v)$. The restriction of $v$ to $k$ is trivial, so its value group is 0 and its residue field is $k$. $\square$

**Corollary 2.1.6.** Let $K/k$ be a function field of transcendence degree $d$, and let $v$ be a valuation of $K/k$. Then the rank of $v$, the rational rank of $v$ and the dimension of $v$ are at most $d$. The valuation ring $\mathcal{O}_v$ has dimension at most $d$.

Lean: `Singularity.rank_le_and_ringKrullDim_le_trdeg` (for finite $\operatorname{trdeg}_k K$)

*Proof.* Theorem 2.1.5 bounds the rational rank and the dimension. Proposition 1.2.5 bounds the rank by the rational rank, and Corollary 1.2.4 gives $\dim \mathcal{O}_v$ as the rank. $\square$

Abhyankar proved the inequality in the local form of Section 2.3 [Abh56, Theorem 1]. The field form above, with the proof by Lemma 2.1.2, is in [ZS2, Chapter VI] and in [Kuh-book]. The proof uses no Noetherian ring, so it works for each extension of valued fields. The second statement of Theorem 2.1.4 is N. Bourbaki, Commutative Algebra, Chapter VI, §10.3, Theorem 1, and Theorem 2.1.5 is Corollary 1 there. The relative inequality is A. J. Engler and A. Prestel, Valued Fields, Springer (2005), Theorem 3.4.3, where it is called the dimension inequality. M. Vaquié gives the algebraic independence with its proof in Valuations, in Resolution of Singularities (Obergurgl, 1997), Progress in Mathematics 181, Birkhäuser (2000), Theorem 5.5.

### The Lean proof

Theorems 2.1.4 and 2.1.5 have Lean proofs in `Singularity/Valuation/Abhyankar.lean`. In Lean the valuation of $K/k$ is a valuation subring $A$ of $K$ that contains $k$, and the rational rank is the dimension of $\mathbb{Q} \otimes_\mathbb{Z} \Gamma_v$ over $\mathbb{Q}$. In the relative form, the group $\Gamma_w/\Gamma_v$ is the image of $\Gamma_w$ in the quotient of the units of the value monoid of $w$ by the value group of the restriction of $w$ to $K$. This group is isomorphic to $\Gamma_w/\Gamma_v$. The Lean proof follows the proof of Theorem 2.1.4. It uses a form of Lemma 2.1.2 for polynomials, `Singularity.exists_valuation_aeval_eq`, in place of the form for linear combinations. The transcendence degrees are cardinals, so the inequalities hold also when they are infinite. Corollaries 2.1.3 and 2.1.6 have Lean proofs, with the names in their Lean lines: Corollary 2.1.3 for a finite extension, and Corollary 2.1.6 for a function field. The claims of Corollary 2.1.3 for an algebraic extension that is not finite are not in Lean yet.

### Worked examples

The first example tests the inequality on the three models of Chapter 1. The next three examples are valuations of the plane $K = k(x, y)$, so $\operatorname{trdeg}(K/k) = 2$. In Example 2.1.8 the value group is as large as possible, in Example 2.1.9 the value group and the residue field share the two dimensions, and in Example 2.1.10 one dimension is lost.

**Example 2.1.7 (the three models of Chapter 1).** *The order of a power series.* Let $v = \operatorname{ord}_t$ on $K = k(t)$, as at the end of Example 1.1.10. Then $\Gamma_v = \mathbb{Z}$ and $Kv = k$, so $\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/k) = 1 + 0 = 1 = \operatorname{trdeg}(K/k)$. This is an equality, and $v$ is a divisorial valuation (Definition 2.2.3).

*The $p$-adic valuation.* The valuation $v_p$ of Example 1.1.9 is not trivial on the prime field $\mathbb{Q}$, so it is not a valuation of $\mathbb{Q}/k$ for any subfield $k$, and Theorem 2.1.5 says nothing about it. The relative form applies. Let $w$ be the Gauss extension of $v_p$ to $\mathbb{Q}(t)$ of Exercise 4 of Section 1.1, with $w(\sum a_it^i) = \min_i v_p(a_i)$. Then $\Gamma_w = \mathbb{Z} = \Gamma_{v_p}$ and $\mathbb{Q}(t)w = \mathbb{F}_p(\bar{t})$ with $\bar{t}$ transcendental over $\mathbb{F}_p$. Theorem 2.1.4 gives $0 + 1 \le 1$, an equality. For the algebraic extension $\mathbb{Q}(i)/\mathbb{Q}$ of Example 1.3.6, Theorem 2.1.4 gives $0 + 0 \le 0$, and Corollary 2.1.3 gives the finer bound $ef \le 2$. For $p = 5$ each of the two extensions has $e = f = 1$, for $p = 3$ we have $e = 1$ and $f = 2$, and for $p = 2$ we have $e = 2$ and $f = 1$.

*The lexicographic valuation.* Let $v$ be the valuation of rank 2 of Example 1.1.11 on $K = k(x, y)$. Then $\Gamma_v = \mathbb{Z}^2$ and $Kv = k$, so $2 + 0 = 2$, an equality. Here the rank is 2, as large as Corollary 2.1.6 allows, and $\mathcal{O}_v$ has dimension 2.

**Example 2.1.8 (the monomial valuation with weights $(1, \sqrt{2})$).** Let $v$ be the monomial valuation of Lemma 1.6.1 on $K = k(x, y)$ with $\Gamma = \mathbb{R}$, $v(x) = 1$ and $v(y) = \sqrt{2}$. This is Example 1.6.3 with $\alpha = \sqrt{2}$.

*The invariants.* The values of the monomials $x^iy^j$ are $i + j\sqrt{2}$. They are distinct, since $\sqrt{2}$ is irrational. So the value of a nonzero polynomial is the value of its unique monomial of least value, and $\Gamma_v = \mathbb{Z} + \mathbb{Z}\sqrt{2}$. The elements $1$ and $\sqrt{2}$ are linearly independent over $\mathbb{Z}$, so $\operatorname{rr} \Gamma_v = 2$. The initial form of each polynomial is a single term $cx^iy^j$. By the residue formula of Section 1.6, the residue of a quotient $f/g$ of value 0 is the residue of a quotient $cx^iy^j/(c'x^{i'}y^{j'})$ of value 0. Then $i + j\sqrt{2} = i' + j'\sqrt{2}$, so $i = i'$ and $j = j'$, and the residue is $c/c' \in k$. So $Kv = k$, and
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/k) = 2 + 0 = 2.$$
This is an equality. Before we compute $Kv$, the inequality already tells us that $Kv$ is algebraic over $k$, because $\operatorname{rr} \Gamma_v = 2$ uses the whole bound.

*Numbers.* $v(y^2 - x^3) = \min(2\sqrt{2}, 3) = 2\sqrt{2} \approx 2.83$. The quotients $7/5$ and $17/12$ are close to $\sqrt{2}$, and they give values close to 0:
$$v(y^5/x^7) = 5\sqrt{2} - 7 \approx 0.0711, \qquad v(y^{12}/x^{17}) = 12\sqrt{2} - 17 \approx -0.0294.$$
So $y^5/x^7 \in \mathfrak{m}_v$ and $x^{17}/y^{12} \in \mathfrak{m}_v$. Better rational approximations of $\sqrt{2}$ give elements of $\mathfrak{m}_v$ of smaller and smaller value, so $\Gamma_v$ has no least positive element. The element $(y^2 + x^3)/y^2 = 1 + x^3/y^2$ has value 0, and its residue is $1$, since $v(x^3/y^2) = 3 - 2\sqrt{2} > 0$.

*Rank and rational rank.* The group $\Gamma_v \subseteq \mathbb{R}$ has rank 1, so $\dim \mathcal{O}_v = 1$ by Corollary 1.2.4, while $\operatorname{rr} \Gamma_v = 2$. So the rank can be smaller than the rational rank, and the bound of Proposition 1.2.5 can be strict. The Abhyankar inequality bounds the rational rank, and this is the stronger statement.

**Example 2.1.9 (the order along the exceptional curve).** Let $\pi : X_1 \to \mathbb{A}^2_k$ be the blowup of the origin, and consider the chart $\operatorname{Spec} k[x, u]$ of $X_1$ with $u = y/x$. On this chart the exceptional curve is $E = V(x)$. Let $v = \operatorname{ord}_E$ be the order of vanishing along $E$. So for $g \in k[x, u]$, $v(g)$ is the largest $n$ with $x^n \mid g$, and $\mathcal{O}_v = k[x, u]_{(x)}$.

*The value on polynomials in $x, y$.* Let $f \in k[x, y]$ be nonzero, and write $f = \sum_d f_d$ with $f_d$ homogeneous of degree $d$. Then $f_d(x, xu) = x^df_d(1, u)$, so
$$f(x, xu) = \sum_d x^df_d(1, u).$$
If $f_d \ne 0$, then $f_d(1, u) \ne 0$: the coefficients of $f_d(1, u)$ are the coefficients of $f_d$. Let $d_0$ be the least $d$ with $f_d \ne 0$. Then $x^{d_0}$ divides $f(x, xu)$, and $f(x, xu)/x^{d_0}$ has the residue $f_{d_0}(1, u) \ne 0$ modulo $x$. So $v(f) = d_0$, the order of $f$ at the origin. Thus $v$ is the valuation of Example 1.6.2 with $a = b = 1$.

*The invariants.* The value group is $\mathbb{Z}$, since $v(x) = 1$. The residue field of $k[x, u]_{(x)}$ is the field of fractions of $k[x, u]/(x) = k[u]$, so $Kv = k(t)$, with $t = \bar{u}$ transcendental over $k$. So
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/k) = 1 + 1 = 2,$$
an equality, and $v$ is divisorial. In Theorem 2.1.5 the two independent elements are $x$, with a value that is not 0, and $u$, with a transcendental residue.

*Numbers.* $y^2 - x^3 = x^2(u^2 - x)$, so $v(y^2 - x^3) = 2$, and the residue of $(y^2 - x^3)/x^2$ is $t^2$. For $f = x^2 + xy + y^2$ and $g = x^2 - y^2$ we have $f = x^2(1 + u + u^2)$ and $g = x^2(1 - u^2)$. So $v(f/g) = 0$, and the residue of $f/g$ is $(1 + t + t^2)/(1 - t^2)$. The residue formula of Section 1.6 gives the same answer: $f$ and $g$ are their own initial forms.

*The centers.* Both $x$ and $y$ have positive value, so the center of $v$ on $\mathbb{A}^2_k$ is the origin, with residue field $k$. The elements of $k[x, u]$ of positive value form the prime $(x)$, so the center on $X_1$ is the generic point of $E$, with residue field $k(u) = Kv$. This agrees with Exercise 4 of Section 1.4. The bound $\dim \overline{\{c_X(v)\}} \le \dim v = 1$ of Section 1.4 is strict on $\mathbb{A}^2_k$ and an equality on $X_1$.

**Example 2.1.10 (an arc with a strict inequality).** Let $\varphi = \sum_{n \ge 1} t^{n!} = t + t^2 + t^6 + t^{24} + \dots$, and let $v = v_\varphi$ be the valuation of the arc of Example 1.6.6, with $v(f) = \operatorname{ord}_t f(t, \varphi(t))$. Lemma 1.6.5 shows that $\varphi$ is transcendental over $k(t)$, so $v$ is a valuation of $K/k$.

*Numbers.* $v(x) = v(y) = 1$, $v(y - x) = \operatorname{ord}_t(t^2 + t^6 + \dots) = 2$ and $v(y - x - x^2) = 6$, as in Example 1.6.9. The element $y/x$ has value 0, and it maps to $\varphi/t = 1 + t + t^5 + \dots$, so its residue is $1$. The element $(y - x)/x^2$ has value 0, and it maps to $1 + t^4 + t^{22} + \dots$, so its residue is also $1$.

*The invariants.* The value group is a subgroup of $\mathbb{Z}$ that contains $v(x) = 1$, so $\Gamma_v = \mathbb{Z}$. An element of $K$ of value 0 maps to a unit of $k[[t]]$, and its residue is the constant term of this unit, an element of $k$. So $Kv = k$, and
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/k) = 1 + 0 < 2.$$
The inequality is strict. The computation shows why. Each time we remove the leading term of an element of value 0, the new leading term is again a constant. So neither the values nor the residues see a second independent direction, although $x$ and $y$ are algebraically independent. The valuation $v$ is not an Abhyankar valuation, and the methods of Volume 5, Chapter 2, do not apply to it. Example 2.4.2 and Example 2.4.4, case 3, place it in the classification of the plane.

### Exercises

1. Let $w$ be the Gauss extension of $v_p$ to $\mathbb{Q}(t)$ of Exercise 4 of Section 1.1. Check that equality holds in Theorem 2.1.4 for $(\mathbb{Q}(t)/\mathbb{Q}, w)$, and that the element $t$ has the properties of the elements $y_j$ in the second statement of Theorem 2.1.4. Then let $w'$ be the restriction to $\mathbb{Q}(t)$ of the $p$-adic valuation of $\mathbb{Q}_p$ for an embedding $\mathbb{Q}(t) \to \mathbb{Q}_p$ with $t \mapsto \sum_{n \ge 1} p^{n!}$, and admit that this series is transcendental over $\mathbb{Q}$. Show that $0 + 0 < 1$ for $w'$. Hint: for $w$, the residue of a polynomial $f$ with $w(f) = 0$ is the reduction of $f$ modulo $p$. For $w'$, the value group of $\mathbb{Q}_p$ is $\mathbb{Z}$ and its residue field is $\mathbb{F}_p$.
2. Let $v$ be the monomial valuation on $k(x, y, z)$ with $\Gamma = \mathbb{R}$, $v(x) = v(y) = 1$ and $v(z) = \sqrt{2}$. Show that $\Gamma_v = \mathbb{Z} + \mathbb{Z}\sqrt{2}$ and $Kv = k(\bar{s})$ with $s = y/x$ and $\bar{s}$ transcendental over $k$. Check that $2 + 1 = 3$. Hint: two monomials $x^ay^bz^c$ and $x^{a'}y^{b'}z^{c'}$ have the same value if and only if $c = c'$ and $a + b = a' + b'$, and then their quotient is a power of $s$. For the transcendence, argue as in Example 1.6.2: if $P \in k[T]$ is nonzero of degree $d$, then $x^dP(s)$ is a nonzero homogeneous polynomial in $x, y$ of degree $d$, so its value is $d$.
3. Let $K/k$ be a function field with $\operatorname{trdeg}(K/k) = d$, and let $v$ be a valuation of $K/k$ with $\operatorname{trdeg}(Kv/k) = d$. Show that $v$ is trivial, first with Theorem 2.1.5, and then directly. Hint: Theorem 2.1.5 gives $\operatorname{rr} \Gamma_v = 0$, and an ordered group is torsion free. For the direct proof, choose $y_1, \dots, y_d \in \mathcal{O}_v$ with algebraically independent residues. For a nonzero polynomial $P$ over $k$, the residue of $P(y)$ is $P(\bar{y}) \ne 0$, so $v$ is trivial on $k(y_1, \dots, y_d)$. Then use Exercise 4 of Section 1.3 for the algebraic extension $K/k(y)$.
4. Let $k$ have characteristic 0. Show that $e^t = \sum_{n \ge 0} t^n/n!$ is transcendental over $k(t)$. Let $v$ be the valuation $v(f) = \operatorname{ord}_t f(t, e^t)$ of $k(x, y)/k$. Show that $v(y - 1) = 1$, $v(y - 1 - x) = 2$ and $v(y - 1 - x - x^2/2) = 3$, that the center of $v$ on $\mathbb{A}^2_k$ is the point $(0, 1)$, and that $1 + 0 < 2$. Hint: the derivative $d/dt$ of $k((t))$ extends the derivative of $k(t)$, and it maps $e^t$ to $e^t$. Let $Y^d + a_{d-1}Y^{d-1} + \dots + a_0$ be the minimal polynomial of $e^t$ over $k(t)$, so $a_0 \ne 0$. Differentiate the relation and subtract $d$ times the relation. This gives a relation of degree less than $d$, so $a_i' = (d - i)a_i$ for each $i$, and $a_0' = da_0 \ne 0$. For $g = b/c$ with $b, c \in k[t]$ nonzero put $\deg g = \deg b - \deg c$. Then $\deg g' \le \deg g - 1$, which contradicts $a_0' = da_0$.
