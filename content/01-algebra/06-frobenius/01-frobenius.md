---
title: The Frobenius
nodes: []
sources: [Mat, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Frobenius

Let $R$ be a ring of characteristic $p$. For $0 < i < p$, the prime $p$ divides the binomial coefficient $\binom{p}{i}$, so $(a + b)^p = a^p + b^p$ in $R$. This simple fact gives a ring homomorphism from $R$ to itself. This section defines it and proves its first properties.

*Why the Frobenius.* The methods of resolution in characteristic $0$ use derivatives to find hypersurfaces of maximal contact (Volume 2). In characteristic $p$ the derivative of $z^p$ is $0$, and the method fails for equations such as $z^p - f(x_1, \dots, x_n) = 0$. These purely inseparable equations are the hard case of resolution in positive characteristic. They are the subject of the step of degree $p$ in Volume 5, of the theorems on threefolds in Volume 6 and of the invariants of Volume 7. The Frobenius is the source of these phenomena, and it is also a tool. It measures regularity (the theorem of Kunz, Section 6.4), the $p$-bases of Section 6.2 measure how far a field is from perfect, and the operators of Section 6.3 replace the derivatives that vanish.

**Definition 6.1.1.** Let $R$ be a ring of characteristic $p$. The *Frobenius* of $R$ is the ring homomorphism $F : R \to R$, $F(a) = a^p$. For $e \ge 1$ we write $q = p^e$ and $F^e(a) = a^q$. We write $F^e_* R$ for the $R$-module whose group is $R$ and whose scalar multiplication is $r \cdot s = r^q s$. The ring $R$ is *perfect* if $F$ is bijective. A field $K$ of characteristic $p$ is perfect if $K = K^p$.

The Frobenius is a homomorphism because $(ab)^p = a^p b^p$, $(a + b)^p = a^p + b^p$ and $1^p = 1$. By induction, $(a + b)^q = a^q + b^q$. The Frobenius of a field is injective, so a field is perfect in the sense of rings if and only if $K = K^p$. Each homomorphism $\varphi : R \to S$ of rings of characteristic $p$ commutes with the Frobenius: $\varphi \circ F_R = F_S \circ \varphi$.

**Lemma 6.1.2.** Let $R$ be a ring of characteristic $p$ and let $\mathfrak{p}$ be a prime ideal. Then $F^{-1}(\mathfrak{p}) = \mathfrak{p}$. So the map $\operatorname{Spec} R \to \operatorname{Spec} R$ that $F$ gives is the identity.

Lean: `Singularity.Algebra.comap_frobenius_eq`, `Singularity.Algebra.primeSpectrum_comap_frobenius`

*Proof.* For $a \in R$ we have $a^p \in \mathfrak{p}$ if and only if $a \in \mathfrak{p}$, because $\mathfrak{p}$ is prime. $\square$

**Proposition 6.1.3.** Let $R$ be a ring of characteristic $p$. Then $F$ is injective if and only if $R$ is reduced.

Lean: `Singularity.Algebra.injective_frobenius_iff_isReduced`

*Proof.* The kernel of $F$ is the set of the elements $a$ with $a^p = 0$. If $R$ is reduced, this set is $0$. Conversely, assume that $F$ is injective, and let $a$ be nilpotent. Take $e$ with $a^{p^e} = 0$. Then $F^e(a) = 0$. The map $F^e$ is injective, because it is a composite of injective maps. Thus $a = 0$. $\square$

**Example 6.1.4.** A finite field is perfect, because its Frobenius is an injective map from a finite set to itself. An algebraically closed field is perfect. The field $\mathbb{F}_p(t)$ is not perfect: if $t = (a/b)^p$ with polynomials $a, b$, then $t b^p = a^p$. The degree of the left side is $1$ modulo $p$, and the degree of the right side is $0$ modulo $p$. This is not possible.

Lean: `Singularity.Example.perfectRing_of_finite`, `Singularity.Example.perfectRing_of_isAlgClosed`, `Singularity.Example.not_perfectRing_ratFunc`

### The Frobenius of a ring of power series

**Proposition 6.1.5.** Let $K$ be a field of characteristic $p$, let $q = p^e$, let $S = K[[x_1, \dots, x_n]]$ and let $S_e = K[[x_1^q, \dots, x_n^q]]$ be the subring of the power series in $x_1^q, \dots, x_n^q$. Then $S$ is a free $S_e$-module, with basis the monomials $x^\alpha$ with $0 \le \alpha_i < q$ for each $i$. The same holds for the polynomial ring $K[x_1, \dots, x_n]$ over its subring $K[x_1^q, \dots, x_n^q]$.

Lean: `Singularity.Algebra.boxBasis`, `Singularity.Algebra.finrank_powSubalgebra`, `Singularity.Algebra.boxBasisPoly`, `Singularity.Algebra.finrank_powSubalgebraPoly` (with $S_e$ taken as the series or the polynomials supported on $q\mathbb{N}^n$)

*Proof.* Each exponent $\beta \in \mathbb{N}^n$ can be written in exactly one way as $\beta = q\gamma + \alpha$ with $\gamma \in \mathbb{N}^n$ and $0 \le \alpha_i < q$. Let $f = \sum_\beta c_\beta x^\beta$ be in $S$. For each $\alpha$ in the box $0 \le \alpha_i < q$, let $f_\alpha = \sum_\gamma c_{q\gamma + \alpha} x^{q\gamma}$. This is an element of $S_e$, and $f = \sum_\alpha x^\alpha f_\alpha$. The coefficients of $f$ determine the series $f_\alpha$, and conversely. So the expression is unique. For polynomials the same proof works with finite sums. $\square$

**Corollary 6.1.6.** Let $K$ be a perfect field of characteristic $p$ and let $S = K[[x_1, \dots, x_n]]$. Then $F^e_* S$ is a free $S$-module of rank $q^n$, where $q = p^e$. In particular, the Frobenius of $S$ is flat.

Lean: `Singularity.Algebra.iterateFrobenius_finite_and_flat` (the map $F^e$ is finite and flat), `Singularity.Algebra.free_and_finrank_frobeniusPush` (the module $F^e_* S$ is free of rank $q^n$)

*Proof.* The image of $F^e$ is the ring $K^q[[x_1^q, \dots, x_n^q]]$, and $K^q = K$ because $K$ is perfect. So $F^e$ is an isomorphism from $S$ onto $S_e$. Under this isomorphism, the $S$-module $F^e_* S$ is the ring $S$ as an $S_e$-module. By Proposition 6.1.5 it is free of rank $q^n$. A free module is flat. $\square$

The same proof shows that $F_* K[x_1, \dots, x_n]$ is a free module of rank $p^n$ over $K[x_1, \dots, x_n]$ when $K$ is perfect. When $K$ is not perfect, the image of $F$ is $K^p[[x_1^p, \dots, x_n^p]]$, and $K$ is an extension of $K^p$ that can be infinite. Section 6.4 proves that the Frobenius of $K[[x_1, \dots, x_n]]$ is still flat. With Lemma 6.1.2, this gives a first view of the theorem of Kunz: the Frobenius of a regular ring is flat, and it does not change the points of the spectrum.

### Worked examples

**Example 6.1.7 (the Frobenius of $k[x]$).** Let $k$ be a field of characteristic $p$ and let $R = k[x]$. The image of $F$ is the subring $k^p[x^p]$, and $F$ is an isomorphism of $R$ onto this subring. So the $R$-module $F_* R$ is the ring $k[x]$ as a module over $k^p[x^p]$. We compute it in three cases.

*A perfect field.* If $k = k^p$, then by Proposition 6.1.5 the module $F_* R$ is free with basis $1, x, \dots, x^{p-1}$, so $F$ is finite and flat of degree $p$. For example, let $p = 3$ and $f = x^5 + x$. Then $x^5 = x^3 \cdot x^2$ and $x = 1^3 \cdot x$. In the notation $r \cdot s = r^3 s$ of Definition 6.1.1 this says $f = 1 \cdot x + x \cdot x^2$, so the coordinates of $f$ in the basis $1, x, x^2$ are $0, 1, x$.

*The field $k = \mathbb{F}_p(t)$.* Now $k^p = \mathbb{F}_p(t^p)$, and $k$ is a free $k^p$-module with basis $1, t, \dots, t^{p-1}$ (Lemma 6.2.2 and Proposition 6.2.5). By Proposition 6.1.5, $k[x] = \bigoplus_{j < p} k[x^p] x^j$, and $k[x^p] = \bigoplus_{i < p} k^p[x^p] t^i$. So $F_* R$ is free with basis $t^i x^j$ for $0 \le i, j < p$. It has rank $p^2$, and $F$ is finite and flat.

*The field $k = \mathbb{F}_p(t_1, t_2, \dots)$.* Here $[k : k^p] = \infty$, because $t_1, \dots, t_n$ give $p^n$ elements of $k$ that are linearly independent over $k^p$ for each $n$. Indeed, the coefficients of a linear relation lie in $\mathbb{F}_p(t_1, \dots, t_N)^p$ for some $N \ge n$, and the monomials in $t_1, \dots, t_N$ with exponents less than $p$ are linearly independent over this field (Proposition 6.2.5). We show that $F_* R$ is not a finitely generated $R$-module. The element $x$ of $R$ acts on $F_* R$ as multiplication by $x^p$. So $F_* R / x F_* R$ is the ring $k[x]/(x^p)$, and the residue field $k = R/xR$ acts on it by $\lambda \cdot s = \lambda^p s$. As a vector space over $k$ in this action, its dimension is the dimension of $k[x]/(x^p)$ over $k^p$, which is $p \cdot [k : k^p] = \infty$. If $F_* R$ were generated by $m$ elements, this dimension would be at most $m$. So $F$ is not finite. It is still flat, by the theorem of Kunz (Section 6.4), since $k[x]$ is regular.

**Example 6.1.8 (a ring that is not reduced).** Let $R = k[x]/(x^n)$ with $n \ge 2$. Then $F(x) = x^p$, which is $0$ if $n \le p$. In general $F^e(x) = x^q = 0$ as soon as $q \ge n$. So $F^e$ is not injective, as Proposition 6.1.3 says, and the image of $F^e$ is the subfield $k^q$ of constants when $q \ge n$.

**Example 6.1.9 (the decomposition of Proposition 6.1.5).** Let $p = 2$, $e = 1$ and $n = 2$, and let $f = x^3 y + x y^2 + y^5 + 1$ in $K[x, y]$. The box is $\{1, x, y, xy\}$. We sort the terms by the parity of the exponents: $1 = 1 \cdot 1$, $x y^2 = x \cdot y^2$, $y^5 = y \cdot y^4$ and $x^3 y = xy \cdot x^2$. Thus
$$f = 1 \cdot 1 + x \cdot y^2 + y \cdot y^4 + xy \cdot x^2,$$
with $f_1 = 1$, $f_x = y^2$, $f_y = y^4$ and $f_{xy} = x^2$ in $K[x^2, y^2]$.

### Notes and references

The Frobenius is the basic tool of commutative algebra in positive characteristic. Matsumura uses it in [Mat, Section 26] for the theory of separability and $p$-bases, which is the subject of Section 6.2. The notation $F_* R$ comes from algebraic geometry: it is the direct image of the structure sheaf under the morphism $\operatorname{Spec} R \to \operatorname{Spec} R$ that $F$ gives. A Noetherian ring $R$ of characteristic $p$ is *F-finite* if $F_* R$ is a finitely generated $R$-module. By Corollary 6.1.6, $K[[x_1, \dots, x_n]]$ is F-finite when $K$ is perfect.

### Exercises

1. Show that a finite reduced ring of characteristic $p$ is perfect. Hint: by Proposition 6.1.3 the Frobenius is injective, and an injective map of a finite set to itself is bijective.
2. Let $K = \mathbb{F}_p(t_1, \dots, t_n)$. Show that $[K : K^p] = p^n$, and deduce that $F_* K[x_1, \dots, x_m]$ is a free module of rank $p^{n+m}$. Hint: each element of $K$ is $a/b = ab^{p-1}/b^p$ with polynomials $a, b$, and $b^p \in K^p$. By Proposition 6.1.5 over the perfect field $\mathbb{F}_p$, the monomials $t^\alpha$ with $0 \le \alpha_i < p$ span $K$ over $K^p$, and they are linearly independent: clear the denominators of a relation by a $p$-th power. Then argue as in Example 6.1.7.
3. Let $R = k[x]/(x^n)$ and $q = p^e$. Show that the kernel of $F^e$ is the ideal generated by $x^m$, where $m$ is the least integer with $mq \ge n$. Hint: if $a$ has order $j$ in $x$, then $a^q$ has order $jq$, because $(\sum_i c_i x^i)^q = \sum_i c_i^q x^{iq}$.
4. Let $k$ be a field of characteristic $p$ with $[k : k^p] = \infty$. Show that $F_* k[[x]]$ is not a finitely generated $k[[x]]$-module. Hint: follow the third case of Example 6.1.7. The quotient $F_* k[[x]]/x F_* k[[x]]$ is $k[x]/(x^p)$ with the action $\lambda \cdot s = \lambda^p s$ of $k$.
