---
title: Singular points and their resolution
nodes: [SG00000001, SG00000030, SG00000004, SG0V100101, SG00000022, SG0V100102]
sources: [Mat, Har, EGA4, Nag62, RegSm, Stacks, Tat52, Curves]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Singular points and their resolution

Two plane curves over the real numbers show the problem of this book in its simplest form. The node $y^2 = x^2(x+1)$ crosses itself at the origin, and the cusp $y^2 = x^3$ has a sharp point there. Away from the origin both curves are one-dimensional manifolds, and at the origin neither is. Both are images of a line: $t \mapsto (t^2 - 1, t(t^2 - 1))$ for the node and $t \mapsto (t^2, t^3)$ for the cusp. The line is a manifold everywhere, it maps to the curve by a proper map, and the map is a bijection over the points where the curve was already a manifold. In this sense the line resolves the singularity. This section turns the picture into definitions that make sense over every field, proves that every curve has such a resolution, obtained by one operation (normalization), and computes the examples that show why the right notion over the fields of this book is regularity and not smoothness.

Throughout, $k$ denotes a field and $p$ its characteristic when it is positive. Schemes are Noetherian unless the contrary is said. For a point $x$ of a scheme $X$ we write $\mathcal O_{X,x}$ for the local ring, $\mathfrak m_x$ for its maximal ideal and $\kappa(x)$ for its residue field.

### Regular points

Over an algebraically closed field the points where a variety is a manifold are its nonsingular points, and the Jacobian criterion detects them. Over other fields there are two candidate notions. One is smoothness over $k$, defined by the Jacobian criterion and stable under every field extension. The other is regularity, a property of the local ring alone. Over a perfect field they agree. Over an imperfect field such as $\mathbb F_p(t)$ they differ, and the ground fields of this book include such fields. The notion we need is the intrinsic one.

**Definition 1.1.1 (regular point, singular locus).** Let $X$ be a locally Noetherian scheme. A point $x \in X$ is *regular* if $\mathcal O_{X,x}$ is a regular local ring, that is, if $\dim_{\kappa(x)} \mathfrak m_x/\mathfrak m_x^2 = \dim \mathcal O_{X,x}$. The *regular locus* $\operatorname{Reg} X$ is the set of regular points, and the *singular locus* is $\operatorname{Sing} X = X \setminus \operatorname{Reg} X$. The scheme $X$ is *regular* if $\operatorname{Sing} X = \emptyset$.

Node: SG00000001 · Lean: `Singularity.regularLocus`

For every local Noetherian ring the inequality $\dim_{\kappa} \mathfrak m/\mathfrak m^2 \ge \dim \mathcal O$ holds [Mat, Theorem 13.4], so regularity says that the maximal ideal has the fewest generators that the dimension allows. A regular local ring is a domain and is integrally closed [Mat, Theorem 14.3 and Theorem 19.4]. Every point of $\mathbb A^n_k$ is regular (Exercise 1.9.1). The origin of the cusp $X = \operatorname{Spec} k[x, y]/(y^2 - x^3)$ is not: the local ring has dimension 1, while $\mathfrak m/\mathfrak m^2$ is spanned by the classes of $x$ and $y$, which are linearly independent because $y^2 - x^3 \in (x, y)^2$. So $\dim \mathfrak m/\mathfrak m^2 = 2 > 1$. A second non-example, of a different kind, is a regular point that is not smooth; we compute one in Example 1.1.7.

We recall what smoothness means for the hypersurfaces we meet in this chapter. Let $f \in k[x_1, \dots, x_n]$ be nonconstant and $X = V(f) \subseteq \mathbb A^n_k$. Then $X$ is smooth over $k$ at a point $x \in X$ if and only if some partial derivative $\partial f/\partial x_i$ does not vanish at $x$, that is, does not lie in the prime ideal of $x$ [RegSm]. A point at which $X$ is smooth over $k$ is a regular point of $X$, and over a perfect field the converse holds [RegSm].

The singular locus of an arbitrary Noetherian scheme need not be closed. For the schemes of this book it is, because they are excellent. We use the notion only through two of its consequences and refer to Matsumura for the theory.

**Definition 1.1.2 (excellent, quasi-excellent).** A Noetherian ring $A$ is *quasi-excellent* if (i) for every prime $\mathfrak p$ of $A$ the formal fibres of $A_{\mathfrak p}$ are geometrically regular, and (ii) for every finitely generated $A$-algebra $B$ the regular locus of $\operatorname{Spec} B$ is open. It is *excellent* if in addition it is universally catenary. A locally Noetherian scheme is (quasi-)excellent if it has an open affine cover by spectra of (quasi-)excellent rings.

Node: SG00000030 · Lean: none

The two consequences that we use are these. First, if $X$ is quasi-excellent then $\operatorname{Sing} X$ is closed, by condition (ii) applied to $B = A$. Second, if $X$ is excellent and reduced, then its normalization (Definition 1.1.4) is finite over $X$ (Appendix A.1.19). Every field, every complete Noetherian local ring and every ring of finite type over an excellent ring is excellent [Mat, Section 32], [EGA4, Scholie 7.8.3]. So every scheme of finite type over a field is excellent, and this is the case of the book. Section 3.4 treats the F-finite rings of characteristic $p$, which are excellent by a theorem of Kunz. For a non-example, Nagata constructed a one-dimensional Noetherian local domain whose integral closure is not a finite module [Nag62, Appendix]; such a ring is not excellent, and the normalization of its spectrum is not finite.

### Resolution

A resolution should replace $X$ by a regular scheme $Y$ with a proper map to $X$ and should not change $X$ where it was already regular. One is tempted to ask only for a proper birational morphism from a regular scheme. That is not enough when $X$ is not integral, and even for integral $X$ the word birational hides the condition that matters: that $Y$ has no pieces lying entirely over $\operatorname{Sing} X$. The following definition says this directly.

**Definition 1.1.3 (resolution).** Let $X$ be a reduced Noetherian scheme. A *resolution* of $X$ is a proper morphism $\pi \colon Y \to X$ such that

1. $Y$ is regular;
2. $\pi$ is an isomorphism over $\operatorname{Reg} X$, that is, $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$ is an isomorphism;
3. $\pi^{-1}(\operatorname{Reg} X)$ is dense in $Y$.

Node: SG00000004 · Lean: `Singularity.IsResolution`

If $X$ is regular, the identity is a resolution. For the cusp $X$ over any field, the morphism $\nu \colon \mathbb A^1_k \to X$, $t \mapsto (t^2, t^3)$, is a resolution: it is finite, hence proper; $\mathbb A^1_k$ is regular; over $X \setminus \{0\}$ the function $t = y/x$ is regular and inverts $\nu$; and $\nu^{-1}(X \setminus \{0\}) = \mathbb A^1_k \setminus \{0\}$ is dense. Example 1.1.7 gives the details.

The density clause is not decoration. Let $Y = \mathbb A^1_k \sqcup \operatorname{Spec} k$ and let $\pi$ be $\nu$ on the first piece and the inclusion of the origin of $X$ on the second. Then $\pi$ is proper, $Y$ is regular, and $\pi$ is an isomorphism over $\operatorname{Reg} X$, since the extra point lies over the singular point. But $\pi^{-1}(\operatorname{Reg} X)$ is not dense in $Y$, and $\pi$ is not a resolution. The condition over $\operatorname{Reg} X$ is not decoration either. The blowup $\operatorname{Bl}_0 \mathbb A^2_k \to \mathbb A^2_k$ is proper and birational with regular source, but it is not a resolution of the regular scheme $\mathbb A^2_k$, because it is not an isomorphism over the regular point $0$. In particular an alteration, a proper surjective generically finite morphism from a regular scheme, is not a resolution unless it is an isomorphism over $\operatorname{Reg} X$ (Section 1.5).

### Normalization

For curves one operation resolves: normalization. We recall it for reduced schemes that need not be integral, because the singular curves of interest, such as the node $xy = 0$, are often reducible.

**Definition 1.1.4 (normalization).** Let $X$ be a reduced Noetherian scheme. For an affine open $U = \operatorname{Spec} A$ of $X$, let $A'$ be the integral closure of $A$ in its total ring of fractions $Q(A)$. These rings glue to a quasi-coherent $\mathcal O_X$-algebra $\mathcal A$, and the *normalization* of $X$ is $\nu \colon \tilde X = \operatorname{Spec}_X \mathcal A \to X$. The scheme $X$ is *normal* if $\nu$ is an isomorphism, that is, if every local ring $\mathcal O_{X,x}$ is an integrally closed domain.

Node: SG0V100101 · Lean: none

The construction is compatible with localization, since integral closure commutes with localization [Mat, Theorem 9.1 and Section 9], so the rings $A'$ do glue [Har, Exercise II.3.8]. We describe $A'$ in terms of the irreducible components. Since $A$ is reduced and Noetherian, it has finitely many minimal primes $\mathfrak p_1, \dots, \mathfrak p_s$, the map $A \to \prod_i A/\mathfrak p_i$ is injective, and $Q(A) = \prod_i K_i$ with $K_i$ the fraction field of $A/\mathfrak p_i$. The idempotents $e_i$ of this product satisfy $e_i^2 = e_i$, so they are integral over $A$ and lie in $A'$. Hence $A' = \prod_i e_i A'$, and $e_i A'$ is the integral closure of $e_i A = A/\mathfrak p_i$ in $K_i$. So

$$A' = \prod_{i=1}^s (A/\mathfrak p_i)', \qquad \tilde X = \bigsqcup_{i=1}^s \widetilde{X_i},$$

where $X_i$ are the irreducible components of $X$ with their reduced structures. The normalization separates the components and then normalizes each of them. For the cusp the normalization is $\mathbb A^1_k$ (Example 1.1.7). For a non-example of finiteness we have Nagata's ring above: there $A'$ is not a finite $A$-module.

### Curves

In dimension one, normal and regular coincide. This is the algebraic fact behind the resolution of curves.

**Proposition 1.1.5 (normal in dimension one is regular).** Let $R$ be a Noetherian local domain of dimension one. Then $R$ is regular if and only if $R$ is integrally closed, and if and only if $R$ is a discrete valuation ring.

Node: SG00000022 · Lean: `Singularity.Algebra.isRegularLocalRing_iff_isIntegrallyClosed`

*Proof.* This is [Mat, Theorem 11.2]. $\square$

**Theorem 1.1.6 (resolution of curves).** Let $X$ be a reduced excellent Noetherian scheme of dimension at most one, and let $\nu \colon \tilde X \to X$ be its normalization. Then

$$\nu \text{ is finite}, \quad \tilde X \text{ is regular}, \quad \nu^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X \text{ is an isomorphism}, \quad \overline{\nu^{-1}(\operatorname{Reg} X)} = \tilde X.$$

In particular $\nu$ is a resolution of $X$. Every reduced scheme of finite type and of dimension at most one over a field has a resolution, in every characteristic.

Node: SG0V100102 · Lean: `Singularity.Curves.isResolution_reducedNormalizationHom_of_isExcellent`

Lean: for $X$ integral and locally of finite type over a field. There $\nu$ is finite by `Singularity.Curves.isFinite_normalizationHom`, $\tilde X$ is regular by `Singularity.Curves.isRegularScheme_normalization`, $\nu$ is an isomorphism over the normal locus by `Singularity.Curves.isIso_normalizationHom_restrict_normalLocus`, and the normal locus is $\operatorname{Reg} X$ by `Singularity.Curves.coe_normalLocus`; so $\nu$ is a resolution, `Singularity.Curves.isResolution_normalizationHom`. For $X$ reduced, Noetherian and locally of finite type over a field, separated or not, the last sentence is `Singularity.Curves.exists_resolution_of_dim_le_one`: the disjoint union of the normalizations of the irreducible components is a resolution, `Singularity.Reduction.resolution_of_componentResolution`. For $X$ reduced, excellent and Noetherian, the theorem is `Singularity.Curves.isResolution_reducedNormalizationHom_of_isExcellent`, with the statement `Singularity.Algebra.excellent_isNagataRing`, that an excellent ring is a Nagata ring (Appendix A.1.19), as a hypothesis. Lean proves that statement, `Singularity.Algebra.excellentIsNagataRing`, so the theorem is proved with no hypothesis. There $\nu$ is `Singularity.Curves.reducedNormalizationHom`, the disjoint union of the normalizations of the irreducible components with its map to $X$, and the theorem says that $\nu$ is finite, is a normalization of $X$ and is a resolution. When the normalization of each component is finite, $\nu$ is a normalization of $X$ by `Singularity.Curves.isNormalization_reducedNormalizationHom`, with `Singularity.isNormalization_sigmaDesc`, and a resolution by `Singularity.Curves.isResolution_reducedNormalizationHom_of_hasFiniteNormalization`, with `Singularity.Reduction.isResolution_sigmaDesc_of_componentResolution`. For $X$ integral, $\nu$ is a resolution by `Singularity.Curves.isResolution_normalizationHom_of_isExcellent`, and `Singularity.Curves.exists_resolution_of_isExcellent` gives a resolution of $X$. Excellence is used only for the finiteness of the normalization in Step 1.

*Proof.* We may check every assertion on an affine open $U = \operatorname{Spec} A$ of $X$, because the normalization is compatible with restriction to open subschemes. Let $\mathfrak p_1, \dots, \mathfrak p_s$ be the minimal primes of $A$ and $A_i = A/\mathfrak p_i$, with integral closure $A_i'$ in its fraction field $K_i$. By the discussion after Definition 1.1.4, $A' = \prod_i A_i'$.

*Step 1: $\nu$ is finite and proper.* Each $A_i$ is excellent, being a quotient of an excellent ring, and is a domain. The integral closure of an excellent domain in its fraction field is a finite module (Appendix A.1.19). So each $A_i'$ is a finite $A_i$-module, hence a finite $A$-module, and $A' = \prod_i A_i'$ is a finite $A$-module. A finite morphism is proper [Har, Exercise II.4.1].

*Step 2: $\tilde X$ is regular.* Let $\mathfrak q$ be a prime of $A_i'$. The ring $A_i'$ is an integrally closed domain, so its localization $B = (A_i')_{\mathfrak q}$ is an integrally closed local domain, because integral closure commutes with localization [Mat, Section 9]. Since $A_i'$ is integral over $A_i$, $\dim A_i' = \dim A_i \le 1$ by the going up and incomparability theorems [Mat, Theorem 9.4], so $\dim B \le 1$. If $\dim B = 0$, then $B$ is a field, which is regular. If $\dim B = 1$, then $B$ is regular by Proposition 1.1.5; here we use that $B$ is Noetherian, which holds because $A_i'$ is a finite module over the Noetherian ring $A_i$.

*Step 3: $\nu$ is an isomorphism over $\operatorname{Reg} X$.* The cokernel $\mathcal C = \nu_* \mathcal O_{\tilde X}/\mathcal O_X$ is a coherent $\mathcal O_X$-module by Step 1, so its support $Z$ is closed, and $\nu$ is an isomorphism over $X \setminus Z$. Let $x \in \operatorname{Reg} X$. Then $\mathcal O_{X,x}$ is a regular local ring, hence an integrally closed domain [Mat, Theorem 14.3 and Theorem 19.4]. Since integral closure commutes with localization, $\mathcal C_x$ is the quotient of the integral closure of $\mathcal O_{X,x}$ in its total ring of fractions by $\mathcal O_{X,x}$. The total ring of fractions of the domain $\mathcal O_{X,x}$ is its fraction field, and $\mathcal O_{X,x}$ is integrally closed in it, so $\mathcal C_x = 0$. Hence $\operatorname{Reg} X \subseteq X \setminus Z$, and $\nu$ is an isomorphism over $\operatorname{Reg} X$.

*Step 4: density.* Let $\eta$ be a generic point of $X$. The local ring $\mathcal O_{X,\eta}$ is a reduced Noetherian local ring of dimension zero, hence a field, hence regular. So $\operatorname{Reg} X$ contains every generic point of $X$. The generic points of $\tilde X$ are the generic points of the schemes $\operatorname{Spec} A_i'$, that is, the zero ideals of the domains $A_i'$, and they map to the generic points $\mathfrak p_i$ of $X$. So $\nu^{-1}(\operatorname{Reg} X)$ contains every generic point of the Noetherian scheme $\tilde X$, and its closure is $\tilde X$.

*Step 5: the last sentence.* A scheme of finite type over a field is excellent [Mat, Section 32], [EGA4, Scholie 7.8.3], so the theorem applies. $\square$

The theorem says more than that a resolution exists: the resolution is canonical, it is finite, and it is obtained by one operation from $X$. In higher dimension normalization no longer resolves (the surface $z^2 = xy$ of Example 1.5.3 is normal and singular), but the aim of the book is the same: one operation, the blowup of one ideal, that resolves (Definition 1.2.5).

### Examples: the cusp and the node in every characteristic

**Example 1.1.7 (the cusp, and two regular curves that are not smooth).** Let $k$ be any field and $A = k[x, y]/(y^2 - x^3)$.

*The normalization.* The homomorphism $\varphi \colon k[x, y] \to k[t]$, $x \mapsto t^2$, $y \mapsto t^3$, kills $y^2 - x^3$. Its kernel is $(y^2 - x^3)$: every polynomial is congruent modulo $y^2 - x^3$ to one of the form $a(x) + b(x) y$, and $\varphi(a(x) + b(x)y) = a(t^2) + b(t^2) t^3$ has its even powers of $t$ from $a$ and its odd powers from $b$, so it vanishes only if $a = b = 0$. So $A \cong k[t^2, t^3] \subseteq k[t]$. The element $t = y/x$ lies in the fraction field of $A$ and satisfies $t^2 - x = 0$, so it is integral over $A$. Hence $k[t] = A[t]$ lies in the integral closure of $A$, and since $k[t]$ is integrally closed with the same fraction field, $A' = k[t]$. The normalization is $\nu \colon \mathbb A^1_k \to X$, $t \mapsto (t^2, t^3)$. The conductor, the largest ideal of $k[t]$ contained in $A$, is $t^2 k[t]$, which equals $(x, y)A$ as a subset of $k[t]$: it is spanned by $t^m$ for $m \ge 2$, and $A$ contains all of these.

*The singular point.* The Jacobian of $f = y^2 - x^3$ is $(-3x^2, 2y)$. In characteristic different from $2$ and $3$ both entries vanish on $X$ only at the origin, so $X$ is smooth over $k$ away from the origin, and the origin is singular because $\dim \mathfrak m/\mathfrak m^2 = 2$ there, as computed after Definition 1.1.1. In characteristic $3$ the Jacobian is $(0, 2y)$, in characteristic $2$ it is $(x^2, 0)$, and in both cases it vanishes on $X$ only at the origin, since $y = 0$ forces $x = 0$ on $X$, and so does $x = 0$. So $\operatorname{Sing} X = \{0\}$ in every characteristic, and $\nu$ is a resolution by Theorem 1.1.6.

*A twisted form in characteristic $3$.* Let $k = \mathbb F_3(t)$ and $f = y^2 - x^3 - t$, and let $X = V(f) \subseteq \mathbb A^2_k$. The Jacobian is $(-3x^2, 2y) = (0, 2y)$. So $X$ is smooth over $k$ at every point with $y \ne 0$, and it is not smooth at the points with $y = 0$. On $X$, the condition $y = 0$ gives $x^3 + t = 0$. The polynomial $x^3 + t$ is irreducible over $k$, because $t$ has no cube root in $\mathbb F_3(t)$ (a cube root would be a rational function $g$ with $3 \deg g = 1$ for the degree in $t$). So $P = (y, x^3 + t)$ is a maximal ideal of $k[x, y]$, its residue field is $k[x]/(x^3 + t) = k(t^{1/3})$, a purely inseparable extension of degree $3$, and $P$ is the only point of $X$ at which $X$ is not smooth. The local ring $k[x, y]_P$ is regular of dimension $2$ with maximal ideal generated by $y$ and $x^3 + t$, and these two elements are therefore linearly independent in $P/P^2$. Now $f = y^2 - (x^3 + t) \equiv -(x^3 + t) \pmod{P^2}$, so $f \notin P^2$. The quotient of a regular local ring by an element outside the square of the maximal ideal is regular [Mat, Theorem 14.2], so $\mathcal O_{X,P} = k[x, y]_P/(f)$ is a regular local ring of dimension $1$. At the other points $X$ is smooth, hence regular. So $X$ is a regular curve that is not smooth over $k$.

After the purely inseparable base change $k' = k(s)$ with $s^3 = t$ the picture changes. In characteristic $3$ we have $x^3 + s^3 = (x + s)^3$, so
$$X_{k'} = V\big(y^2 - (x + s)^3\big) \subseteq \mathbb A^2_{k'},$$
a cusp at the point $(x, y) = (-s, 0)$. The regular curve $X$ becomes singular after a finite field extension.

*A twisted form in characteristic $2$.* Let $k = \mathbb F_2(t)$ and $f = y^2 + x^3 + t$ (which is $y^2 - x^3 - t$ in characteristic $2$). The Jacobian is $(3x^2, 2y) = (x^2, 0)$. So $X = V(f)$ is not smooth exactly at the points with $x = 0$, where $y^2 = t$. Since $t$ is not a square in $k$, the polynomial $y^2 + t$ is irreducible, and $P = (x, y^2 + t)$ is the only such point, with residue field $k(t^{1/2})$. In $P/P^2$ the classes of $x$ and $y^2 + t$ form a basis, and $f = (y^2 + t) + x^3 \equiv y^2 + t \pmod{P^2}$, because $x^3 \in P^2$. So $f \notin P^2$ and $X$ is regular at $P$, hence regular. Over $k(s)$ with $s^2 = t$, $f = (y + s)^2 + x^3$, a cusp at $(0, s)$.

The lesson is twofold. Regularity, not smoothness, is the right notion of a nonsingular point over the fields of this book: the curves above are regular and need no resolution, although they are not smooth. And regularity is not preserved by inseparable base change, so a resolution over $k$ cannot in general be obtained from a resolution over a perfect closure of $k$ by descent. Exercise 1.9.3 treats $y^2 = x^p - t$ for odd $p$. That the arithmetic genus of such curves drops after the inseparable base change is a theorem of Tate [Tat52].

**Example 1.1.8 (the node, and what characteristic 2 does to it).** Let $f = y^2 - x^2(x + 1)$ and $A = k[x, y]/(f)$.

Suppose first that $\operatorname{char} k \ne 2$. Put $t = y/x$ in the fraction field of $A$. Then $t^2 = y^2/x^2 = x + 1$, so $t$ is integral over $A$, and $x = t^2 - 1$, $y = tx = t(t^2 - 1)$ lie in $k[t]$. Hence $A[t] = k[t]$, which is integrally closed, and the normalization is $\nu \colon \mathbb A^1_k \to X$, $t \mapsto (t^2 - 1, t^3 - t)$. The fibre over the origin is $\operatorname{Spec} k[t]/(t^2 - 1, t^3 - t) = \operatorname{Spec} k[t]/(t^2 - 1)$, and since $2 \ne 0$ in $k$ the roots $t = 1$ and $t = -1$ are distinct, so the fibre consists of two reduced points, one on each branch of the node.

Suppose now that $\operatorname{char} k = 2$. The same computation gives $t^2 = x + 1$, so $x = t^2 + 1 = (t + 1)^2$ and the fibre over the origin is $\operatorname{Spec} k[t]/(t + 1)^2$: a single point with a non-reduced structure. The curve is unibranch at the origin. The reason is visible in the equation: in characteristic $2$,
$$y^2 + x^2 + x^3 = (y + x)^2 + x^3,$$
so in the coordinates $x$ and $y' = y + x$ the curve is $y'^2 = x^3$, a cusp. The parameter $\tau = t + 1 = y'/x$ gives $x = \tau^2$, $y' = \tau^3$, the parametrization of Example 1.1.7.

So a linear change of coordinates turns the familiar equation of a node into the equation of a cusp. Classifications of singularities by their equations must be redone in each characteristic, and the characteristic $p$ phenomena of Section 1.4 begin here: the square $(y + x)^2$ is a $p$-th power, and $p$-th powers are invisible to derivatives.
