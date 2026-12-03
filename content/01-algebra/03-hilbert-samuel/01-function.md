---
title: The Hilbert-Samuel function
nodes: [SG0000000Q, SG0000002D]
sources: [AM69, Nag62, Stacks, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Hilbert-Samuel function

In this section $R$ is a commutative ring, $I$ is an ideal of $R$ and $M$ is an $R$-module. We write $\ell(M) = \ell_R(M)$ for the length of $M$. It is the supremum of the lengths $n$ of the chains $0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_n = M$ of submodules, so it is an element of $\mathbb{N} \cup \{\infty\}$. We use two facts about length. First, for each exact sequence $0 \to N \to M \to P \to 0$ we have $\ell(M) = \ell(N) + \ell(P)$, with the rule $a + \infty = \infty$ [AM69, Proposition 6.9]. Second, a vector space over a field has length equal to its dimension [AM69, Proposition 6.10].

Lean: `Module.length` (in Mathlib)

*Why the Hilbert-Samuel function.* A resolution must make a singular point better, and so we need a number that says how bad a point is. The Hilbert-Samuel function of a local ring $(R, \mathfrak{m})$ counts the length of $R/\mathfrak{m}^n$. For a regular local ring of dimension $d$ it is the number $\binom{n + d - 1}{d}$ of monomials of degree less than $n$ in $d$ variables (Theorem 3.3.13). A singular point has a larger function: for the cusp it is $2n - 1$ in place of $n$ (Example 3.1.8). The leading coefficient of the function gives the multiplicity of Section 3.3. Volume 2 and Volume 7 use the order and the multiplicity of a hypersurface, which are read off from this function (Proposition 3.3.15). This section gives the definition and proves that the values are finite.

### The definition

**Definition 3.1.1.** The *Hilbert-Samuel function* of $M$ with respect to $I$ is the function
$$\chi_{I,M} : \mathbb{N} \to \mathbb{N} \cup \{\infty\}, \qquad \chi_{I,M}(n) = \ell_R(M / I^n M).$$
When $M = R$ we write $\chi_I$, and when $(R, \mathfrak{m})$ is a local ring we write $\chi_R = \chi_{\mathfrak{m}, R}$.

Node: SG0000000Q · Lean: `Singularity.Algebra.hilbertSamuel`

Some books use the function $n \mapsto \ell(M/I^{n+1}M)$. It is $\chi_{I,M}(n+1)$ in our notation, so the two choices give the same theory. Our choice gives $\chi_{I,M}(0) = 0$, and it makes the recursion of Proposition 3.1.3 simple.

**Lemma 3.1.2.** Let $N \subseteq P$ be submodules of $M$. Then $\ell(M/N) = \ell(P/N) + \ell(M/P)$.

Lean: `Singularity.Algebra.length_quotient_eq_add`

*Proof.* The inclusion $P \to M$ gives an injective map $P/N \to M/N$, and the identity of $M$ gives a surjective map $M/N \to M/P$, because $N \subseteq P$. The kernel of the second map is the set of classes of elements of $P$, and this is the image of the first map. Thus the sequence $0 \to P/N \to M/N \to M/P \to 0$ is exact, and the formula is the additivity of length. $\square$

### The basic laws

**Proposition 3.1.3.** The function $\chi = \chi_{I,M}$ has these properties.

1. $\chi(0) = 0$.
2. $\chi(n+1) = \chi(n) + \ell(I^n M / I^{n+1} M)$ for each $n$.
3. $\chi(n) \le \chi(n+1)$ for each $n$, so $\chi$ is monotone.
4. If $I \subseteq J$, then $\chi_{J,M}(n) \le \chi_{I,M}(n)$ for each $n$.
5. If $J$ is an ideal with $J^k \subseteq I$, then $\chi_{I,M}(n) \le \chi_{J,M}(kn)$ for each $n$.

Lean: `Singularity.Algebra.hilbertSamuel_zero`, `Singularity.Algebra.hilbertSamuel_succ`, `Singularity.Algebra.hilbertSamuel_mono`, `Singularity.Algebra.hilbertSamuel_anti`, `Singularity.Algebra.hilbertSamuel_le_of_pow_le`

*Proof.* For 1, $I^0 = R$, so $I^0 M = M$ and $M/I^0M = 0$. For 2, apply Lemma 3.1.2 to $N = I^{n+1}M$ and $P = I^n M$. Here $N \subseteq P$, because $I^{n+1} \subseteq I^n$. Statement 3 follows from 2.

For 4 and 5, let $I'$ and $J'$ be ideals with $I' \subseteq J'$. Then $I'M \subseteq J'M$, so the identity of $M$ gives a surjective map $M/I'M \to M/J'M$. A quotient of a module has a smaller length, by the additivity of length. For 4, take $I' = I^n$ and $J' = J^n$. For 5, take $I' = J^{kn} = (J^k)^n$ and $J' = I^n$. $\square$

**Lemma 3.1.4.** Let $R$ be a Noetherian ring and let $\mathfrak{m}$ be a maximal ideal of $R$ with residue field $\kappa = R/\mathfrak{m}$. Let $Q$ be a finitely generated $R$-module with $\mathfrak{m} Q = 0$. Then $\ell_R(Q) = \dim_\kappa Q$, and in particular $\ell_R(Q)$ is finite.

Lean: `Singularity.Algebra.length_ne_top_of_smul_eq_bot`

*Proof.* Since $\mathfrak{m}$ annihilates $Q$, the action of $R$ on $Q$ comes from an action of $\kappa$. The $R$-submodules of $Q$ are the $\kappa$-subspaces of $Q$, so $\ell_R(Q) = \ell_\kappa(Q) = \dim_\kappa Q$. A set of generators of $Q$ over $R$ spans $Q$ over $\kappa$, so $\dim_\kappa Q$ is finite. $\square$

The hypothesis that $R$ is Noetherian is not necessary for the lemma. We use it in the next theorem, to know that each $\mathfrak{m}^n M$ is finitely generated.

**Theorem 3.1.5.** Let $R$ be a Noetherian ring, let $M$ be a finitely generated $R$-module and let $\mathfrak{m}$ be a maximal ideal of $R$. Let $I$ be an ideal of $R$ that contains a power $\mathfrak{m}^k$ of $\mathfrak{m}$. Then $\chi_{I,M}(n)$ is finite for each $n$.

Node: SG0000002D · Lean: `Singularity.Algebra.hilbertSamuel_ne_top`

*Proof.* By Proposition 3.1.3, part 5, $\chi_{I,M}(n) \le \chi_{\mathfrak{m},M}(kn)$. Thus it is sufficient to prove the theorem for $I = \mathfrak{m}$. We use induction on $n$. For $n = 0$ the value is $0$. Assume that $\chi_{\mathfrak{m},M}(n)$ is finite. By Proposition 3.1.3, part 2, it is sufficient to show that $Q = \mathfrak{m}^n M / \mathfrak{m}^{n+1} M$ has finite length. The module $M$ is Noetherian, because $R$ is Noetherian and $M$ is finitely generated [AM69, Proposition 6.5]. Thus the submodule $\mathfrak{m}^n M$ is finitely generated, and so is its quotient $Q$. For $a \in \mathfrak{m}$ and $x \in \mathfrak{m}^n M$ we have $ax \in \mathfrak{m}^{n+1} M$, so $\mathfrak{m} Q = 0$. Lemma 3.1.4 gives the result. $\square$

Let $(R, \mathfrak{m})$ be a Noetherian local ring. An ideal $I$ is $\mathfrak{m}$-primary if and only if $\mathfrak{m}^k \subseteq I \subseteq \mathfrak{m}$ for some $k$ [AM69, Corollary 7.16]. Thus Theorem 3.1.5 applies to each $\mathfrak{m}$-primary ideal, and this is the case of interest.

### Examples

**Example 3.1.6.** Let $\mathfrak{m}$ be a maximal ideal of $R$. Then $\chi_{\mathfrak{m}}(1) = \ell(R/\mathfrak{m}) = 1$, because $R/\mathfrak{m}$ is a field, and a field has no ideals other than $0$ and itself.

Lean: `Singularity.Algebra.hilbertSamuel_self_one`

Now let $k$ be a field, let $A = k[x_1, \dots, x_d]$ and let $R = A_\mathfrak{n}$ with $\mathfrak{n} = (x_1, \dots, x_d)$. We write $j$ for the index, to avoid a clash with the ideal $\mathfrak{n}$. By Lemma 3.1.4 and Proposition 3.1.3, part 2, $\chi_R(j+1) - \chi_R(j) = \dim_k \mathfrak{m}^j / \mathfrak{m}^{j+1}$. Each element $s \in A \setminus \mathfrak{n}$ is a unit modulo $\mathfrak{n}^{j+1}$, because its image in $A/\mathfrak{n}^{j+1}$ is outside the only maximal ideal. Thus $A/\mathfrak{n}^{j+1} = R/\mathfrak{m}^{j+1}$, and $\mathfrak{m}^j/\mathfrak{m}^{j+1}$ is isomorphic to $\mathfrak{n}^j/\mathfrak{n}^{j+1}$. It has a basis of the monomials of degree $j$, and there are $\binom{j+d-1}{d-1}$ of them. Thus
$$\chi_R(j) = \sum_{i=0}^{j-1} \binom{i+d-1}{d-1} = \binom{j+d-1}{d}.$$
For large $j$ this is a polynomial in $j$ of degree $d = \dim R$ with leading coefficient $1/d!$.

Lean: `Singularity.Algebra.isRegularLocalRing_affineOriginRing`, `Singularity.Algebra.hilbertSamuel_affineOriginRing_succ`, `Singularity.Algebra.length_grPiece_affineOriginRing`, `Singularity.Algebra.samuelMultiplicity_affineOriginRing` (the local ring at the origin of affine space).

**Remark 3.1.7 (the multiplicity).** Let $(R, \mathfrak{m})$ be a Noetherian local ring of dimension $d$, let $I$ be an $\mathfrak{m}$-primary ideal and let $M$ be a finitely generated $R$-module. By the theorem of Hilbert and Samuel, there is a polynomial $P$ with rational coefficients such that $\chi_{I,M}(n) = P(n)$ for large $n$. Section 3.3 proves this result (Theorem 3.3.6). The degree of $P$ is at most $d$, and for $M = R$ it is exactly $d$ [AM69, Theorem 11.14]. The *multiplicity* $e(I, M)$ is $d!$ times the coefficient of $n^d$ in $P$, and $e(R) = e(\mathfrak{m}, R)$. Section 3.3 defines it, proves its first laws and proves that $e(R) = 1$ for each regular local ring (Theorem 3.3.13). Example 3.1.6 gives $e(R) = 1$ for the local ring of affine space at the origin. A theorem of Nagata says that an unmixed local ring $R$ is regular if and only if $e(R) = 1$ [Nag62, Section 40]. Section 3.3 proves the equality of the degree with the dimension. This edition does not prove the theorem of Nagata.

Lean: `Singularity.Algebra.exists_primary_isEventuallyPolynomial_hilbertSamuel` (for one primary ideal with $\dim R$ generators), `Singularity.Algebra.isEventuallyPolynomial_hilbertSamuel_iff_of_pow_le` (the bound for each primary ideal), `Singularity.Algebra.natDegree_eq_ringKrullDim_of_hilbertSamuel` (the degree is the dimension).

### Worked examples

**Example 3.1.8 (the cusp).** Let $k$ be a field, let $S = k[[x, y]]$ with maximal ideal $\mathfrak{n} = (x, y)$, let $f = y^2 - x^3$ and let $R = S/(f)$, with maximal ideal $\mathfrak{m} = \mathfrak{n}R$. The ring $S$ is a Noetherian local ring [Stacks, Tag 0306], so $R$ is one too. We show that
$$\chi_R(n) = \ell(R/\mathfrak{m}^n) = 2n - 1 \quad \text{for each } n \ge 1.$$

*Reduction to a computation in $S$.* We have $R/\mathfrak{m}^n = S/(\mathfrak{n}^n + fS)$. The exact sequence
$$0 \to (\mathfrak{n}^n + fS)/\mathfrak{n}^n \to S/\mathfrak{n}^n \to S/(\mathfrak{n}^n + fS) \to 0$$
and the additivity of length give $\chi_R(n) = \ell(S/\mathfrak{n}^n) - \ell((\mathfrak{n}^n + fS)/\mathfrak{n}^n)$.

*The first term.* A power series is in $\mathfrak{n}^n$ if and only if each of its monomials has degree at least $n$. So the monomials $x^i y^j$ with $i + j < n$ are a basis of $S/\mathfrak{n}^n$ over $k$, and $\ell(S/\mathfrak{n}^n) = \binom{n+1}{2}$ by Lemma 3.1.4 and Proposition 3.1.3.

*The second term.* The module $(\mathfrak{n}^n + fS)/\mathfrak{n}^n$ is the image of the map $S \to S/\mathfrak{n}^n$, $g \mapsto fg$. We claim that its kernel is $\mathfrak{n}^{n-2}$ for $n \ge 2$. If $g \in \mathfrak{n}^{n-2}$, then $fg \in \mathfrak{n}^n$, because $f \in \mathfrak{n}^2$. Conversely, let $g \ne 0$ and let $g_i$ be its homogeneous part of lowest degree $i$. Then the homogeneous part of lowest degree of $fg$ is $y^2 g_i$, of degree $i + 2$, and it is not $0$ because $k[x, y]$ is a domain. So $fg \in \mathfrak{n}^n$ implies $i + 2 \ge n$, that is, $g \in \mathfrak{n}^{n-2}$. Thus the image is isomorphic to $S/\mathfrak{n}^{n-2}$, of length $\binom{n-1}{2}$.

*The result.* For $n \ge 2$,
$$\chi_R(n) = \binom{n+1}{2} - \binom{n-1}{2} = \frac{(n+1)n - (n-1)(n-2)}{2} = \frac{4n - 2}{2} = 2n - 1.$$
For $n = 1$ we have $\chi_R(1) = 1 = 2 \cdot 1 - 1$ by Example 3.1.6. We can also see a basis: in $R/\mathfrak{m}^n$ the relation $y^2 = x^3$ replaces each monomial $x^i y^j$ with $j \ge 2$ by $x^{i+3} y^{j-2}$, of larger degree. So the classes of the monomials $x^i$ with $i < n$ and $x^i y$ with $i < n - 1$ span $R/\mathfrak{m}^n$. There are $n + (n - 1) = 2n - 1$ of them, so they are a basis.

The function $2n - 1$ is a polynomial of degree $1 = \dim R$ in $n$, and $\chi_R(n+1) - \chi_R(n) = 2$. So the multiplicity of the cusp is $e(R) = 2$ (Definition 3.3.7), while a regular local ring of dimension $1$ has $\chi(n) = n$ and multiplicity $1$ (Example 3.3.10). The same count holds for the local ring $k[x, y]_{(x, y)}/(f)$, because it has the same quotients $k[x, y]/((x, y)^n + (f))$ (see the computation after Example 3.1.6). Proposition 3.3.15 gives the formula for each plane curve.

**Example 3.1.9 (a fat point).** Let $R = k[x]/(x^3)$, with $\mathfrak{m} = (x)$. Then $\mathfrak{m}^n = (x^n)$ for $n \le 3$ and $\mathfrak{m}^n = 0$ for $n \ge 3$. The classes of $1, x, \dots, x^{\min(n, 3) - 1}$ are a basis of $R/\mathfrak{m}^n$, so
$$\chi_R(n) = \min(n, 3).$$
The function is eventually the constant $3$, a polynomial of degree $0 = \dim R$. The constant is the length of $R$, and it is the multiplicity of $R$ in Definition 3.3.7. A field has the constant $1$ (Example 3.3.9). So the number $3$ measures how far $R$ is from regular.

The results of this section are classical. The additivity of length is [AM69, Proposition 6.9] and [Stacks, Tag 00IV]. Theorem 3.1.5 is part of [AM69, Proposition 11.4], and the polynomial form of $\chi_{I,M}$ in a Noetherian local ring is [Stacks, Tag 00K8].

### Exercises

1. Let $R = k[x, y]_{(x, y)}/(x^2, xy)$, the ring of Example 1.5.2. Show that $\chi_R(n) = n + 1$ for $n \ge 2$. Hint: $R/\mathfrak{m}^n = k[x, y]/(x^2, xy, (x, y)^n)$, and the monomials that survive are $1$, $x$ and $y^j$ for $1 \le j < n$.
2. Let $R = k[x, y]_{(x, y)}$ and $I = \mathfrak{m}^2$. Show that $\chi_I(n) = n(2n + 1)$ for each $n$. Hint: $(\mathfrak{m}^2)^n = \mathfrak{m}^{2n}$, and the computation after Example 3.1.6 gives $\chi_\mathfrak{m}(j) = \binom{j+1}{2}$. Example 3.3.18 treats the ideal $(x^2, y)$, which lies between $\mathfrak{m}^2$ and $\mathfrak{m}$.
3. Let $R = k[x, y]_{(x, y)}$ and $I = (x)$. Show that $\chi_I(1) = \infty$. Thus the hypothesis of Theorem 3.1.5 that $I$ contains a power of $\mathfrak{m}$ is needed. Hint: $R/xR$ is the local ring $k[y]_{(y)}$, and the ideals $(y^j)$ make an infinite chain.
