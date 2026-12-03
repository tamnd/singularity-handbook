---
title: The equations z^p + g(x, y, w)
nodes: [SG00000009, SG0000001X, SG0000001D, SG00000018]
sources: [CP19, CP08, CP09, Mat, Jac, Hau10, HP19a, Nar83]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The equations z^p + g(x, y, w)

Case 1 of Theorem 1.2.6 is a hypersurface $z^p + g = 0$ over a regular base of dimension 3. In this section we look at the simplest form of these equations, the hypersurfaces
$$X_g = V(z^p + g) \subseteq \mathbb{A}^4_k, \qquad g \in k[x, y, w],$$
over a field $k$ of characteristic $p$. They are the case $n = 3$ of the problem P1 of Volume 9, Section 1.5. We prove the basic facts on their singular points, and we give a test for condition (E). Here $R = k[x, y, w]$, and $h = z^p + g \in R[z]$.

*Motivation.* The equations $z^p + g$ are the simplest equations of degree $p$ for which the method of maximal contact fails. The derivative $\partial h/\partial z = p z^{p-1}$ is $0$, so the proof of Proposition 1.2.5 gives nothing. All the information lies in $g$, a function of three variables. The points of multiplicity $p$ are the points where $g$, after a translation and the addition of a constant $c^p$, has order at least $p$ (Lemma 2.3.2). So the equations are a test case for each method in characteristic $p$: they are explicit, and their singular locus can be computed by hand. They also come from the reduction: a purely inseparable step of Section 2.2 over a regular local ring of dimension 3 gives an equation $X^p - x$ of this kind, with $x$ a power series in place of the polynomial $-g$.

### Reducedness

**Lemma 2.3.1.** The following are equivalent: (a) $X_g$ is reduced; (b) $h$ is irreducible in $R[z]$; (c) $g \notin R^p$, where $R^p = \{ a^p : a \in R \}$.

Lean: `Singularity.X_pow_add_C_tfae_threefold` (for $R = k[x, y, w]$, also with "$R[z]/(h)$ is a domain"), `Singularity.X_pow_add_C_tfae` (for each integrally closed domain $R$ of characteristic $p$)

*Proof.* If $g = a^p$ with $a \in R$, then $h = (z + a)^p$, and $z + a$ is a nonzero nilpotent element of $R[z]/(h)$. So (a) implies (c). Let $K = k(x, y, w)$. If $g = b^p$ with $b \in K$, then $b$ is a root of the monic polynomial $T^p - g \in R[T]$, so $b$ is integral over $R$. Since $R$ is a unique factorization domain, it is integrally closed, and $b \in R$. So (c) gives $g \notin K^p$, and also $-g \notin K^p$, since $-1 = (-1)^p$. By Lemma 2.1.1, $h = z^p - (-g)$ is irreducible in $K[z]$. Since $h$ is monic, Gauss's lemma shows that $h$ is irreducible in $R[z]$. So (c) implies (b). Finally, $R[z]$ is a unique factorization domain, so an irreducible element generates a prime ideal, and $R[z]/(h)$ is a domain. So (b) implies (a). $\square$

Over a perfect field, $R^p = k[x^p, y^p, w^p]$, so $g \notin R^p$ means that some monomial of $g$ has an exponent that is not divisible by $p$. Over an imperfect field, $g$ can be a constant $t \notin k^p$, and then $X_g$ is reduced, and even regular, but not smooth (Volume 9, Section 1.5).

When $X_g$ is reduced, it is a variety of dimension 3. By Theorem 1.1.2 and Theorem 1.5.5 of Volume 9, it has a resolution. So the problem P1 is solved for $n \le 3$, by the theorem of Cossart and Piltant.

Node: SG0000001X · Lean: `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim`

Node: SG00000009 · Lean: `Singularity.PurelyInseparableHypersurfaceResolution`

The Lean theorem `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim` is the implication of Theorem 1.5.5 of Volume 9. The case $n \le 3$ also needs $\mathrm{Res}(p, 3)$, and the library has only the statement of it, under the node SG0000001D. For $n = 4$ the problem is open.

### Singular points and multiplicity

**Lemma 2.3.2.** Let $k$ be perfect, and let $X_g$ be reduced. Then a point of $X_g$ is singular if and only if it lies in $V(\partial g/\partial x, \partial g/\partial y, \partial g/\partial w)$. Let $a = (c, a_1, a_2, a_3)$ be a rational point of $X_g$. Then the multiplicity of $X_g$ at $a$ is at most $p$, and it equals $p$ if and only if $g(x + a_1, y + a_2, w + a_3) + c^p$ has order at least $p$.

Lean: `Singularity.PurelyInseparableEquation.pderiv_X_pow_add_self`, `Singularity.PurelyInseparableEquation.shift_X_pow_add`, `Singularity.PurelyInseparableEquation.ord_shift_X_pow_add`, `Singularity.PurelyInseparableEquation.ord_shift_X_pow_add_eq_iff` (the derivatives, the translation and the order at a point). Lean does not prove that the order is the multiplicity, and it does not prove the first claim, which needs the Jacobian criterion.

*Proof.* We have $\partial h/\partial z = p z^{p-1} = 0$, and the other partial derivatives of $h$ are those of $g$. Over a perfect field a variety is regular at a point if and only if it is smooth there, and the Jacobian criterion [Jac] says that the hypersurface $V(h)$ is smooth at a point if and only if some partial derivative of $h$ does not vanish at it. This gives the first claim. For the second, translate $a$ to the origin. Since $(z + c)^p = z^p + c^p$, the equation becomes
$$h(z + c, x + a_1, y + a_2, w + a_3) = z^p + \bigl(g(x + a_1, y + a_2, w + a_3) + c^p\bigr).$$
The monomial $z^p$ does not occur in the second summand, which does not contain $z$. So the order of $h$ at $a$ is the minimum of $p$ and the order of the second summand. By Section 1.2, this order is the multiplicity. $\square$

*Remark (why $k$ is perfect).* Lemma 2.3.2 needs a perfect field twice. First, the Jacobian criterion tests smoothness, and smoothness agrees with regularity only over a perfect field. Second, the translation by $c$ uses a point with coordinates in $k$. Over an imperfect field the lemma fails. Let $k = \mathbb{F}_p(t)$ and $g = x^p - t$. Then all the partial derivatives of $g$ vanish, but $X_g = V(z^p + x^p - t)$ is regular at the closed point $z = 0$, $x^p = t$, $y = w = 0$. Indeed, the ideal of this point in $k[z, x, y, w]$ is $(z, x^p - t, y, w)$, and modulo $h$ it is generated by $z$, $y$ and $w$, since $x^p - t = -z^p$ there. So the maximal ideal of the local ring of $X_g$ at this point is generated by three elements, and the local ring has dimension 3. Lemma 2.3.3 assumes a perfect field for a related reason: over an imperfect residue field one needs more derivations than the $\partial/\partial u_i$, as Section 3.2 explains.

So the points of multiplicity $p$ are the worst points, and they are the points of Theorem 1.2.6. The projection $(z, x, y, w) \mapsto (x, y, w)$ is a bijection from $X_g(\bar k)$ to $\bar k^3$, because $z^p = -g$ has exactly one solution $z$ in $\bar k$. Thus the singular locus is the zero set of three equations in three variables, and it can be a curve, as in Example 2.3.4.

### A test for condition (E)

In the setting of Section 2.2, let $S = k[[u_1, \dots, u_n]]$ with $k$ perfect, let $h = X^p - f$ with $f \in S$, and let $\eta \colon X = \operatorname{Spec} S[X]/(h) \to \operatorname{Spec} S$ be the projection. The partial derivatives $\partial/\partial u_i$ are derivations of $S$, and we extend them to $S[X]$ by $\partial X/\partial u_i = 0$.

**Lemma 2.3.3.** Let $y \in X$ be a point of multiplicity $p$, and let $s = \eta(y)$. Then $\partial f/\partial u_i \in s$ for each $i$. In particular, if $V(\partial f/\partial u_1, \dots, \partial f/\partial u_n) \subseteq E$, then $(S, h, E)$ satisfies condition (E).

Lean: `Singularity.derivation_mem_of_algebraMap_mem_pow`, `Singularity.mem_comap_of_derivation_eq_neg` (the algebraic part, for a derivation of a ring $T$ and a prime $M$). Lean does not prove the step from a point of multiplicity $p$ to the prime $M$, or the second claim on the condition (E).

*Proof.* Let $M \subset S[X]$ be the prime ideal of $y$. Multiplicity $p$ means $h \in M^p S[X]_M$, by the definition of Section 1.2. Lemma 1.2.4, applied to the local ring $S[X]_M$ and the derivation $\partial/\partial u_i$, gives $\partial h/\partial u_i \in M^{p-1} S[X]_M \subseteq M S[X]_M$, because $p \ge 2$. Here $\partial h/\partial u_i = -\partial f/\partial u_i$ lies in $S$. So $\partial f/\partial u_i \in M S[X]_M \cap S = M \cap S = s$. The second claim follows, since $\eta(\operatorname{Sing}_p X)$ is then contained in $V(\partial f/\partial u_1, \dots, \partial f/\partial u_n)$. $\square$

### Two examples

**Example 2.3.4.** Let $k$ be algebraically closed and $g = x y w$. Then $g \notin R^p$, so $X_g$ is reduced. The partial derivatives are $y w$, $x w$ and $x y$. They vanish together exactly when two of $x, y, w$ are $0$, and then $z^p = -x y w = 0$. So $\operatorname{Sing} X_g$ is the union of the three lines in the hyperplane $z = 0$ over the coordinate axes of $\mathbb{A}^3$. At the origin the multiplicity is $\min(p, 3)$, the order of $z^p + x y w$. At a point $(0, a, 0, 0)$ with $a \ne 0$, Lemma 2.3.2 gives the order of $(x + a) y w = a y w + x y w$, which is 2, so the multiplicity is 2. The same holds on the other two lines. So the locus of multiplicity $p$ is the union of the three lines for $p = 2$, the origin for $p = 3$, and empty for $p \ge 5$. In all cases its image lies in $E = \operatorname{div}(x y w)$, and condition (E) holds for this $E$.

Lean: `Singularity.Examples.eval_pderiv_xyw_eq_zero_iff`, `Singularity.Examples.pow_ne_xyw`, `Singularity.Examples.pow_ne_X_mul_X_mul_X`, `Singularity.Examples.ord_X_pow_add_xyw`, `Singularity.Examples.ord_X_add_C_mul_xyw`

The example is a binomial hypersurface, so it can also be resolved by combinatorial methods (Volume 9, Section 2.4). Section 3.2 shows that its invariant $\omega$ is $0$ at the origin for $p = 3$ and $E = \operatorname{div}(x y w)$.

**Example 2.3.5 (Narasimhan).** Let $p = 2$. The hypersurface of Example 2.2.1 of Volume 9 is
$$x^2 + y z^3 + z w^3 + y^7 w = 0,$$
an equation $X_g$ with the variable $x$ in the role of $z$ and $g = y z^3 + z w^3 + y^7 w$. Over a perfect field, Lemma 2.3.2 shows that its points of multiplicity 2 are the points where $\partial g/\partial y$, $\partial g/\partial z$ and $\partial g/\partial w$ vanish. Volume 9 shows that they contain a curve through the origin of embedding dimension 4, so no regular hypersurface contains them. Narasimhan proved this in [Nar83], and his paper is the source of the example.

Node: SG00000018 · Lean: `Singularity.Examples.narasimhan`

*Example.* Let $p = 3$, let $k$ be algebraically closed of characteristic 3, and let $g = x y^2 + w^4$. Then $g \notin R^3$, so $X_g$ is reduced. The partial derivatives of $g$ are $y^2$, $2 x y = -x y$ and $4 w^3 = w^3$. They vanish together exactly when $y = w = 0$, and then $z^3 = -g = 0$. So $\operatorname{Sing} X_g$ is the line $z = y = w = 0$. At a point $(0, a, 0, 0)$ of this line, Lemma 2.3.2 gives the order of $g(x + a, y, w) = a y^2 + x y^2 + w^4$. For $a \ne 0$ this order is 2, so the multiplicity is 2. At the origin the order of $g$ is 3, so the multiplicity is 3. So the locus of multiplicity $p$ is the origin, while the singular locus is a line. Let $E = \operatorname{div}(y)$. The common zero set of the derivatives is the line $V(y, w) \subseteq E$, so condition (E) holds by Lemma 2.3.3. Now let $E = \operatorname{div}(x)$ instead. The locus of multiplicity 3 is the origin, which lies in $V(x)$, so condition (E) holds. But the line $V(y, w)$ does not lie in $V(x)$, so the test of Lemma 2.3.3 does not apply. The test is sufficient, and it is not necessary.

We compute the invariants of Section 3.2 at the origin for $E = \operatorname{div}(y)$. Put $u_1 = y$, $u_2 = x$, $u_3 = w$ and $f = g$. The exponents $(1, 2, 0)$ and $(0, 0, 4)$ of $f$ are not in $3 \mathbb{N}^3$, so $f$ is clean, and $(u; Z)$ is well adapted by Proposition 3.2.4. So $\delta(x) = \operatorname{ord} f / 3 = 1$. The coordinate $u_1 = y$ does not divide $f$, so $r_1 = 0$ and $\epsilon(x) = 3$. The initial form is $F = U_1^2 U_2$, and $\partial F/\partial U_2 = U_1^2 \ne 0$ with $U_2$ not in $E$. So $\omega(x) = \epsilon(x) - 1 = 2$. We checked the derivatives and the orders by computer.

The two examples show the two faces of the equations $z^p + g$. The first one has a divisor $E$ that controls everything, and Chapter 3 shows that its invariant is small. The second one has no hypersurface of maximal contact. In the second case there is still the characteristic polyhedron, and this is the subject of Chapter 3.

### The cleaning over an imperfect field

*Motivation.* Let $S = k[[x_1, \dots, x_n]]$, and write $g = \sum_d g_d x^d$ for $g \in S$, with $d \in \mathbb{N}^n$. In the reduction of Section 2.2 the equation $z^p + g$ is first made *clean*: a translation $z \mapsto z + \varphi$ changes $g$ into $g + \varphi^p$, and over a perfect field one can choose $\varphi$ so that $g + \varphi^p$ has no monomial with exponent in $p \mathbb{N}^n$ (Volume 7, Definition 1.3.1 and Lemma 1.3.2). The order of the clean series is the order that the invariants of Chapter 3 use. Over an imperfect field this fails. Let $k = \mathbb{F}_p(t)$ and $g = t x_1^p$. The coefficient of $x_1^p$ in $g + \varphi^p$ is $t + c^p$, where $c$ is the coefficient of $x_1$ in $\varphi$, and $t + c^p \ne 0$ because $t \notin k^p$. So no translation removes the monomial $t x_1^p$. The first papers of Cossart and Piltant work over fields with $[k : k^p] < \infty$ (the Theorem on page 1839 of [CP09]), that is, over fields with a finite $p$-basis. With a $p$-basis of $k$ one sees which part of $g$ can be removed: only the part that lies in $k^p[[x_1^p, \dots, x_n^p]]$. In this subsection we make this precise with a projection of $k$ onto $k^q$, and we prove that the cleaning exists, that the clean form is unique, and that its order is the largest order that a translation can reach.

Let $k$ be a field of characteristic $p > 0$, let $e \ge 1$ and let $q = p^e$. Then $k^q = \{ c^q : c \in k \}$ is a subfield of $k$, because the map $c \mapsto c^q$ is a ring map.

**Definition 2.3.6.** A *Frobenius projection* of $k$ for $q$ is a map $\pi : k \to k$ such that $\pi(a + b) = \pi(a) + \pi(b)$ for all $a, b \in k$, $\pi(c^q) = c^q$ for each $c \in k$, and $\pi(k) \subseteq k^q$. Let $\pi$ be a Frobenius projection. A series $g \in S$ is *clean for $\pi$* if $\pi(g_d) = 0$ for each $d \in q \mathbb{N}^n$. The *clean part* $g^{\pi}$ of $g$ is the series with the coefficient $g_d - \pi(g_d)$ for $d \in q \mathbb{N}^n$ and the coefficient $g_d$ for $d \notin q \mathbb{N}^n$.

Lean: `Singularity.FrobeniusProjection`, `Singularity.IsSeriesPClean`, `Singularity.seriesPCleanPart`

Each value of $\pi$ is a $q$-th power $b^q$, and $\pi(b^q) = b^q$. So $\pi(\pi(c)) = \pi(c)$ for each $c \in k$. Also $\pi(-c) = -\pi(c)$, since $\pi$ is additive.

*The projection of a $p$-basis.* Let $k_0 \subseteq k$ be a perfect subfield, and let $B = \{ b_1, \dots, b_r \}$ be a finite $p$-basis of $k$ over $k_0$ (Volume 1, Definition 6.2.1). Since $k_0 = k_0^p \subseteq k^p$, the ring $L = k_0 k^p$ of Volume 1 is $k^p$. So the $p$-monomials $b^\alpha = b_1^{\alpha_1} \cdots b_r^{\alpha_r}$ with $0 \le \alpha_i \le p - 1$ form a basis of $k$ over $k^p$, and $[k : k^p] = p^r$ (Volume 1, Corollary 6.2.4). Each $c \in k$ has a unique expansion
$$c = \sum_{\alpha} c_\alpha b^\alpha, \qquad c_\alpha \in k^p.$$
Let $\pi_B(c) = c_0$ be the coordinate of $c$ on the monomial $1 = b^0$. Then $\pi_B$ is additive and takes values in $k^p$. For $c = a^p$ the expansion is $a^p \cdot b^0$, so $\pi_B(a^p) = a^p$. So $\pi_B$ is a Frobenius projection for $q = p$. A series $g$ is clean for $\pi_B$ if and only if, for each $d \in p \mathbb{N}^n$, the coefficient $g_d$ has no component on the monomial $1$, that is, $g_d \in \sum_{\alpha \ne 0} k^p b^\alpha$. If $k$ is perfect, then $B = \emptyset$, $\pi_B$ is the identity, and the cleanness for $\pi_B$ is the cleanness of Volume 7, Definition 1.3.1.

*Each field has a Frobenius projection.* The field $k$ is a vector space over the subfield $k^q$, and $k^q$ is a subspace. Choose a complement $W$, so that $k = k^q \oplus W$ as vector spaces over $k^q$, and let $\pi$ be the projection onto $k^q$ along $W$. Then $\pi$ is a Frobenius projection for $q$. For an infinite $p$-basis this is the only construction that we give. It uses the axiom of choice through the choice of $W$.

**Theorem 2.3.7 (the cleaning over an imperfect field).** Let $k$ be a field of characteristic $p$, let $q = p^e$ with $e \ge 1$, let $\pi$ be a Frobenius projection of $k$ for $q$, and let $g \in S$.

1. There is a series $\varphi \in S$ with $g + \varphi^q = g^{\pi}$. In particular $g + \varphi^q$ is clean for $\pi$. There is also a series $\psi \in S$ with $g - \psi^q = g^{\pi}$.
2. If $g$ and $g + h^q$ are both clean for $\pi$, then $h = 0$. So if $g + h^q$ and $g + h'^q$ are both clean for $\pi$, then $h = h'$, and the clean form of $g$ is unique.
3. If $g$ is clean for $\pi$, then $\operatorname{ord}(g + h^q) \le \operatorname{ord} g$ for each $h \in S$. So
$$\operatorname{ord} g^{\pi} = \max \{ \operatorname{ord}(g + h^q) : h \in S \}.$$
In particular $\operatorname{ord} g^{\pi}$ does not depend on the choice of $\varphi$ in part 1, and it does not depend on $\pi$.
4. Let $q = p$, and let $\varphi$ be as in part 1. Then the translation $z \mapsto z + \varphi$ sends $z^p + g$ to $z^p + g^{\pi}$.

Lean: `Singularity.exists_add_pow_eq_seriesPCleanPart`, `Singularity.exists_sub_pow_eq_seriesPCleanPart`, `Singularity.exists_isSeriesPClean_add_pow` (part 1, for a commutative ring $k$ of characteristic exponent $p$), `Singularity.pow_eq_zero_of_isSeriesPClean`, `Singularity.add_pow_eq_of_isSeriesPClean`, `Singularity.eq_zero_of_isSeriesPClean_of_eq_pow` (part 2, in the form $h^q = 0$ and $g + h^q = g + h'^q$), `Singularity.order_add_pow_le_of_isSeriesPClean`, `Singularity.order_add_pow_le_order_seriesPCleanPart`, `Singularity.isGreatest_order_add_pow` (part 3), `Singularity.exists_taylor_X_pow_add_C_eq_seriesPCleanPart` (part 4), `Singularity.FrobeniusProjection.ofPBasis`, `Singularity.isSeriesPClean_ofPBasis_iff`, `Singularity.exists_isSeriesPClean_ofPBasis_add_pow` (the projection $\pi_B$ of a finite $p$-basis of $k$ over a subfield whose elements are $p$-th powers in $k$), `Singularity.FrobeniusProjection.nonempty`, `Singularity.exists_frobeniusProjection_isSeriesPClean_add_pow` (each field has a Frobenius projection), `Singularity.isSeriesPClean_ofPerfect_iff`, `Singularity.seriesPCleanPart_ofPerfect` (the perfect case). Lean does not state that the order of $g^{\pi}$ is the same for two projections, but this follows at once from `Singularity.isGreatest_order_add_pow`.

*Proof.* We first compute the coefficients of a $q$-th power. Let $\varphi = \sum_a \varphi_a x^a \in S$. We claim that the coefficient of $x^d$ in $\varphi^q$ is $\varphi_a^q$ if $d = q a$, and $0$ if $d \notin q \mathbb{N}^n$. For a polynomial this holds because $(u + v)^q = u^q + v^q$ in characteristic $p$, so $\bigl(\sum_a \varphi_a x^a\bigr)^q = \sum_a \varphi_a^q x^{q a}$. For a series, fix $N$ and write $\varphi = P + R$ with $P$ the sum of the monomials of degree at most $N$, so $\operatorname{ord} R > N$. Then $\varphi^q = P^q + R^q$ and $\operatorname{ord} R^q > q N \ge N$. So the coefficients of degree at most $N$ of $\varphi^q$ are those of $P^q$, and the claim follows since $N$ is arbitrary.

Part 1. For each $a \in \mathbb{N}^n$ the element $\pi(-g_{q a}) = -\pi(g_{q a})$ lies in $k^q$. Choose $\varphi_a \in k$ with $\varphi_a^q = -\pi(g_{q a})$, and let $\varphi = \sum_a \varphi_a x^a$. By the claim, the coefficient of $g + \varphi^q$ at $d = q a$ is $g_d - \pi(g_d)$, and at $d \notin q \mathbb{N}^n$ it is $g_d$. So $g + \varphi^q = g^{\pi}$. The series $g^{\pi}$ is clean for $\pi$, because for $d \in q \mathbb{N}^n$ we have $\pi(g_d - \pi(g_d)) = \pi(g_d) - \pi(\pi(g_d)) = 0$. For $\psi$, choose $\psi_a$ with $\psi_a^q = \pi(g_{q a})$ in the same way.

Part 2. Let $a \in \mathbb{N}^n$ and $d = q a$. By the claim, the coefficient of $g + h^q$ at $d$ is $g_d + h_a^q$. Since $g + h^q$ is clean, $0 = \pi(g_d + h_a^q) = \pi(g_d) + h_a^q = h_a^q$, because $g$ is clean. So $h_a = 0$ for each $a$, and $h = 0$. For the second claim, $g + h'^q = (g + h^q) + (h' - h)^q$, because $u \mapsto u^q$ is additive on $S$. Apply the first claim to the clean series $g + h^q$. Then $h' - h = 0$.

Part 3. If $g = 0$, then $\operatorname{ord} g = \infty$, and there is nothing to prove. Let $g \ne 0$ and $m = \operatorname{ord} g$, and choose $d$ with $|d| = m$ and $g_d \ne 0$. If $d \notin q \mathbb{N}^n$, the coefficient of $g + h^q$ at $d$ is $g_d \ne 0$ by the claim. If $d = q a$, the coefficient is $g_d + h_a^q$. Assume that it is $0$. Then $0 = \pi(g_d + h_a^q) = h_a^q$ as in part 2, so $g_d = 0$, which is false. In both cases $g + h^q$ has a nonzero coefficient of degree $m$, so $\operatorname{ord}(g + h^q) \le m$. For the formula, let $\varphi$ be as in part 1 and let $h \in S$. Then $g + h^q = g^{\pi} + (h - \varphi)^q$, and $g^{\pi}$ is clean. So $\operatorname{ord}(g + h^q) \le \operatorname{ord} g^{\pi}$, and $h = \varphi$ gives equality. The right side of the formula does not mention $\varphi$ or $\pi$.

Part 4. In characteristic $p$ we have $(z + \varphi)^p + g = z^p + \varphi^p + g = z^p + g^{\pi}$. $\square$

Part 3 says that the cleaning over an imperfect field gives the right order: no translation can do better. The clean part $g^{\pi}$ itself depends on $\pi$, but its order does not (Exercise 1 below). Over a perfect field, $\pi$ is the identity, and Theorem 2.3.7 gives the cleaning of Volume 7, Lemma 1.3.2. For the reduction this is the first step at each point: the equation $z^p + g$ is replaced by $z^p + g^{\pi}$, and the order of $g^{\pi}$ is the order that Chapter 3 uses.

**Example 2.3.8 (the cleaning over $\mathbb{F}_p(t)$).** Let $k = \mathbb{F}_p(t)$ and $B = \{ t \}$. This is a $p$-basis of $k$ over $\mathbb{F}_p$: by Exercise 1 of Section 2.1, $1, t, \dots, t^{p-1}$ is a basis of $k$ over $k^p = \mathbb{F}_p(t^p)$. We first compute $\pi_B$. For a polynomial $c = \sum_j a_j t^j$ with $a_j \in \mathbb{F}_p$, group the exponents by their residue modulo $p$: the part with $j \equiv i \pmod p$ is $\bigl(\sum_{j \equiv i} a_j t^{j - i}\bigr) t^i$, and $\sum_{j \equiv i} a_j t^{j - i}$ is a polynomial in $t^p$, so it lies in $k^p$. So $\pi_B(c) = \sum_{p \mid j} a_j t^j$, the part of $c$ with exponents divisible by $p$. For a quotient $c = f / u$ of polynomials, $c = f u^{p-1} / u^p$ and $u^{-p} \in k^p$, so $\pi_B(c) = \pi_B(f u^{p-1}) / u^p$.

Now let $p = 2$ and $S = k[[x, y]]$, and let
$$g = (1 + t^3) x^2 + t y^2 + x y^3 + (t^2 + t) x^2 y^2.$$
The exponents in $2 \mathbb{N}^2$ are $(2, 0)$, $(0, 2)$ and $(2, 2)$. By the formula, $\pi_B(1 + t^3) = 1$, $\pi_B(t) = 0$ and $\pi_B(t^2 + t) = t^2$. The proof of part 1 asks for $\varphi_a$ with $\varphi_a^2 = -\pi_B(g_{2a}) = \pi_B(g_{2a})$, since $-1 = 1$ in characteristic 2. So $\varphi_{(1,0)} = 1$, $\varphi_{(0,1)} = 0$ and $\varphi_{(1,1)} = t$, and
$$\varphi = x + t x y, \qquad \varphi^2 = x^2 + t^2 x^2 y^2.$$
Then
$$g^{\pi_B} = g + \varphi^2 = t^3 x^2 + t y^2 + x y^3 + t x^2 y^2.$$
We check that it is clean: $t^3 = (t)^2 \cdot t$ and $t = 1^2 \cdot t$ have coordinate $0$ on the monomial $1$. The translation $z \mapsto z + x + t x y$ sends $z^2 + g$ to $z^2 + g^{\pi_B}$. By part 3, $\operatorname{ord}(g + h^2) \le 2$ for each $h \in S$. We can also see this directly: the coefficient of $y^2$ in $g + h^2$ is $t + h_{(0,1)}^2$, and it is not $0$, since $t$ is not a square in $k$.

Compare this with the perfect closure $k' = \mathbb{F}_2(t^{1/2^\infty})$ of $k$. Over $k'$ every element is a square, and the usual clean part of $g$ is $x y^3$, of order 4. It comes from the translation by $\varphi' = (1 + t^{3/2}) x + t^{1/2} y + (t + t^{1/2}) x y$, which has coefficients outside $k$. So the order of the clean part depends on the field of coefficients: it is 2 over $k$ and 4 over $k'$. This is why the invariants of Cossart and Piltant over an imperfect field must use the cleaning of Theorem 2.3.7 and not the cleaning over the perfect closure.

Lean: `Singularity.FrobeniusProjection.ofPBasis` with `Singularity.Algebra.isPBasis_ratFunc_X` gives the projection $\pi_B$ for $k = \mathbb{F}_p(t)$. Lean does not do the computation of this example.

*Exercises.*

1. (The clean part depends on the $p$-basis.) Let $k = \mathbb{F}_p(t)$ and $s = t + 1$. (a) Show that $\{ s \}$ is also a $p$-basis of $k$ over $\mathbb{F}_p$. (b) Show that $\pi_{\{t\}}(1 + t) = 1$ and $\pi_{\{s\}}(1 + t) = 0$. (c) Let $g = (1 + t) x^p \in k[[x]]$. Show that $g$ is clean for $\pi_{\{s\}}$ and not clean for $\pi_{\{t\}}$, and compute its clean part for $\pi_{\{t\}}$. Check that the two clean parts have the same order, as part 3 of Theorem 2.3.7 says. *Hint.* $k^p = \mathbb{F}_p(t^p) = \mathbb{F}_p(s^p)$, since $s^p = t^p + 1$. The clean part for $\pi_{\{t\}}$ is $t x^p$.
2. (A clean series is not a $p$-th power.) Let $q = p$, let $\pi$ be a Frobenius projection and let $g \in S$ be clean for $\pi$ with $g \ne 0$. (a) Show that $g \notin S^p$. (b) Show that $z^p + g$ is irreducible in $S[z]$. *Hint.* For (a), if $g = h^p$, apply part 2 of Theorem 2.3.7 to the clean series $0$ and $0 + h^p$. For (b), note that $-g$ is also clean, and follow the proof of Lemma 2.3.1, with the fact that $S$ is a unique factorization domain [Mat, Theorem 20.3].

### Notes and references

Hauser explains why the equations $z^p + g$ are the core of the problem in characteristic $p$ [Hau10]. Hauser and Perlega study them in all dimensions with the residual order [HP19a], and Volume 7 follows their approach. Lemma 2.3.3 is an elementary sufficient condition for condition (E). It is not taken from [CP19]. Definition 2.3.6, Theorem 2.3.7 and Example 2.3.8 are written for this book. The papers [CP08, CP09] work with a $p$-basis of $k$, but we did not take the form with a projection from a numbered statement of these papers. The theory of $p$-bases is in [Mat, Section 26] and in Volume 1, Section 6.2. We checked the computations of Example 2.3.8 by hand.
