---
title: Integral dependence
nodes: []
sources: [AM69, Mat, Lan02, Stacks, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Integral dependence

This section recalls the definitions and the facts from [AM69, Chapter 5] that we use. We give the proofs that are short, and references for the others.

*Why integral dependence.* The normalization is the first tool of resolution. Section 2.5 resolves each curve by its normalization, in each characteristic. For a surface the normalization is not a resolution, but it leaves only finitely many singular points, and Volume 4, Section 1.2 starts there. The normalization is built from integral elements: it is the ring of the fractions that are integral over the ring. Three facts make it useful. An integral extension keeps the dimension, so the normalization of a curve is a curve. A finite ring map gives a finite morphism, and a finite morphism is proper, which a resolution needs. An integrally closed Noetherian local domain of dimension 1 is regular (Theorem 1.4.2). This section gives the definitions and these facts.

**Definition 2.1.1.** Let $A \subseteq B$ be rings. An element $b \in B$ is *integral* over $A$ if it is a root of a monic polynomial with coefficients in $A$, that is, if
$$b^n + a_1 b^{n-1} + \dots + a_n = 0$$
for some $n \ge 1$ and some $a_1, \dots, a_n \in A$. The *integral closure* of $A$ in $B$ is the set of the elements of $B$ that are integral over $A$. The ring $B$ is *integral* over $A$ if each element of $B$ is integral over $A$.

Lean: `IsIntegral`, `integralClosure` (in Mathlib)

The definition also applies to a ring map $A \to B$ that is not injective. We then use the image of $A$.

The basic facts are as follows [AM69, Proposition 5.1 and Corollaries 5.2 to 5.4].

1. An element $b \in B$ is integral over $A$ if and only if the ring $A[b]$ is a finitely generated $A$-module.
2. If $b_1, \dots, b_n \in B$ are integral over $A$, then $A[b_1, \dots, b_n]$ is a finitely generated $A$-module. In particular, the integral closure of $A$ in $B$ is a subring of $B$.
3. Let $A \subseteq B \subseteq C$ be rings. If $B$ is integral over $A$ and $c \in C$ is integral over $B$, then $c$ is integral over $A$.

The third fact is the transitivity of integral dependence. We use it in Section 2.3 in the following form.

**Lemma 2.1.2.** Let $A \subseteq B \subseteq L$ be rings such that $B$ is integral over $A$. Then the integral closure of $B$ in $L$ is equal to the integral closure of $A$ in $L$.

Lean: `isIntegral_trans` (in Mathlib)

*Proof.* An element of $L$ that is integral over $A$ is integral over $B$, because a monic polynomial over $A$ is a monic polynomial over $B$. The converse is the third fact above. $\square$

### Integrally closed domains

**Definition 2.1.3.** A domain $A$ is *integrally closed* if it is equal to its integral closure in $\operatorname{Frac} A$. A domain is also called *normal* when it is integrally closed. The integral closure of $A$ in $\operatorname{Frac} A$ is the *normalization* of $A$, and we write it $\tilde{A}$.

Lean: `IsIntegrallyClosed` (in Mathlib)

The normalization $\tilde{A}$ is integrally closed [AM69, Corollary 5.5]. Integral closure commutes with localization: for a multiplicative subset $S$ of $A$, the normalization of $S^{-1} A$ is $S^{-1} \tilde{A}$ [AM69, Proposition 5.12]. Thus a localization of an integrally closed domain is integrally closed, and a domain is integrally closed if and only if all its localizations at maximal ideals are integrally closed [AM69, Proposition 5.13].

**Proposition 2.1.4.** A unique factorization domain is integrally closed.

Lean: `UniqueFactorizationMonoid.instIsIntegrallyClosed` (in Mathlib)

*Proof.* Let $A$ be a unique factorization domain and let $f \in \operatorname{Frac} A$ be integral over $A$. Write $f = g/h$ with $g, h \in A$, $h \ne 0$, such that $g$ and $h$ have no common prime factor. Let
$$f^n + a_1 f^{n-1} + \dots + a_n = 0$$
with $a_i \in A$. We multiply by $h^n$ and get
$$g^n = -h\,(a_1 g^{n-1} + a_2 g^{n-2} h + \dots + a_n h^{n-1}).$$
Assume that $h$ is not a unit, and let $\pi$ be a prime factor of $h$. Then $\pi$ divides $g^n$, so $\pi$ divides $g$. This contradicts the choice of $g$ and $h$. Thus $h$ is a unit, and $f = g h^{-1} \in A$. $\square$

**Example 2.1.5.** Let $k$ be a field. The polynomial ring $k[x_1, \dots, x_n]$ is a unique factorization domain by Gauss's lemma [Mat, Section 20], so it is integrally closed. The ring $\mathbb{Z}$ is integrally closed for the same reason.

**Example 2.1.6.** Let $k$ be a field and let $A = k[t^2, t^3] \subseteq k[t]$. This is the coordinate ring of the cusp $y^2 = x^3$ (Example 1.4.4). Then $\operatorname{Frac} A = k(t)$, because $t = t^3/t^2$. The element $t$ is integral over $A$, because it is a root of $T^2 - t^2$. Thus $k[t] \subseteq \tilde{A}$. Since $k[t]$ is integrally closed (Example 2.1.5) and has the same field of fractions, $\tilde{A} = k[t]$. Here $\tilde{A}$ is a finite $A$-module, generated by $1$ and $t$.

### Finite and integral ring maps

A ring map $A \to B$ is *finite* if $B$ is a finitely generated $A$-module. A finite ring map is integral [AM69, Proposition 5.1]. Conversely, if $B$ is a finitely generated $A$-algebra and is integral over $A$, then $B$ is a finite $A$-module [AM69, Corollary 5.2]. If $A \to B$ and $B \to C$ are finite, then $A \to C$ is finite: if $b_1, \dots, b_m$ generate $B$ over $A$ and $c_1, \dots, c_n$ generate $C$ over $B$, then the products $b_i c_j$ generate $C$ over $A$.

An integral extension keeps the dimension. Let $A \subseteq B$ be rings such that $B$ is integral over $A$. Then $\dim A = \dim B$. This follows from the theorems of lying over and going up [AM69, Corollary 5.9 and Theorems 5.10 and 5.11].

### Notes and references

The facts of this section are in [AM69, Chapter 5] and [Mat, Section 9]. The basic facts 1 to 3 are [AM69, Proposition 5.1 and Corollaries 5.2 to 5.4]. Proposition 2.1.4 is [Stacks, Tag 0AFV]. The commutation of integral closure with localization is [AM69, Proposition 5.12] and [Stacks, Tag 0307]. The lemma of Gauss and the fact that a polynomial ring over a unique factorization domain is a unique factorization domain are in [Lan02, Chapter IV, Section 2]. The equality $\dim A = \dim B$ for an integral extension is [AM69, Corollary 5.9 and Theorems 5.10 and 5.11]. In Mathlib, the ring $\tilde{A}$ is `integralClosure A (FractionRing A)`. The general form `IsIntegralClosure C A L` says that a ring $C$ is the integral closure of $A$ in $L$, and Mathlib uses it to move results between isomorphic models of the integral closure.

### Two worked examples

**Example 2.1.7 (a ring of integers that is not integrally closed).** Let $A = \mathbb{Z}[\sqrt{-3}] \subseteq \mathbb{C}$, and let $\omega = (-1 + \sqrt{-3})/2$. Then $\omega \in \operatorname{Frac} A = \mathbb{Q}(\sqrt{-3})$.

*The element $\omega$ is integral over $A$.* We have $2\omega + 1 = \sqrt{-3}$, so $(2\omega + 1)^2 = -3$, that is, $4\omega^2 + 4\omega + 4 = 0$. Thus $\omega^2 + \omega + 1 = 0$, and $\omega$ is a root of the monic polynomial $T^2 + T + 1 \in \mathbb{Z}[T]$.

*The element $\omega$ is not in $A$.* Each element of $A$ is $a + b\sqrt{-3}$ with $a, b \in \mathbb{Z}$, and $1, \sqrt{-3}$ are linearly independent over $\mathbb{Q}$. The coordinates of $\omega$ are $-1/2$ and $1/2$, which are not integers.

Thus $A$ is not integrally closed. By Proposition 2.1.4, $A$ is not a unique factorization domain. We check this directly. In $A$,
$$4 = 2 \cdot 2 = (1 + \sqrt{-3})(1 - \sqrt{-3}).$$
The norm $N(a + b\sqrt{-3}) = a^2 + 3b^2$ is multiplicative. The elements $2$ and $1 \pm \sqrt{-3}$ have norm $4$. No element of $A$ has norm $2$, because $a^2 + 3b^2 = 2$ has no integer solution. Thus each of the three elements is irreducible, and $2$ is not associate to $1 \pm \sqrt{-3}$, because the only units of $A$ are $\pm 1$ (the elements of norm $1$). So the two factorizations of $4$ are different. The normalization of $A$ is $\mathbb{Z}[\omega]$, which is a unique factorization domain (Exercise 2).

**Example 2.1.8 (lying over and going up for $t \mapsto t^2$).** Let $k$ be a field of characteristic different from $2$, let $B = k[t]$ and let $A = k[t^2] \subseteq B$. Then $B = A + At$, and $t$ is a root of $T^2 - t^2$, so $B$ is a finite and integral extension of $A$. Both rings are polynomial rings in one variable, so $\dim A = \dim B = 1$, as the last paragraph of the section above says. We compute the primes of $B$ over each prime of $A$. Write $u = t^2$, so $A = k[u]$.

*Over $0$.* A prime $\mathfrak{q}$ of $B$ with $\mathfrak{q} \cap A = 0$ is $0$. Indeed, if $g \in \mathfrak{q}$ with $g \ne 0$, then $g(t) g(-t)$ is a nonzero element of $\mathfrak{q} \cap A$, because it is invariant under $t \mapsto -t$ and so it is a polynomial in $t^2$.

*Over a maximal ideal $(u - a)$ with $a \in k$.* A prime of $B$ over $(u - a)$ contains $t^2 - a$, so it is $(h)$ for a monic irreducible factor $h$ of $t^2 - a$. If $a = c^2$ with $c \ne 0$ in $k$, then $t^2 - a = (t - c)(t + c)$ with $c \ne -c$, and there are two primes, $(t - c)$ and $(t + c)$. If $a = 0$, there is one prime, $(t)$. If $a$ is not a square in $k$, then $t^2 - a$ is irreducible, and $(t^2 - a)$ is the only prime over $(u - a)$.

In each case there is at least one prime over the given prime (lying over), and two primes over the same prime are not contained in one another (incomparability). Over the maximal ideals of $A$ of the form $(g)$ with $g$ irreducible of higher degree, the same argument applies to the factors of $g(t^2)$. For example, over $\mathbb{R}$ the ideal $(u + 1)$ of $\mathbb{R}[u]$ has the single prime $(t^2 + 1)$ of $\mathbb{R}[t]$ over it, and the residue field grows from $\mathbb{R}[u]/(u + 1) = \mathbb{R}$ to $\mathbb{R}[t]/(t^2 + 1) = \mathbb{C}$.

### Exercises

1. Let $A = k[t^2, t^3] \subseteq k[t]$, the ring of Example 2.1.6. Show that $t^2$ and $t^3$ are irreducible in $A$ and that $(t^2)^3 = (t^3)^2$ gives two different factorizations of $t^6$. Deduce again from Proposition 2.1.4 that $A$ is not integrally closed. Hint: $A$ is spanned over $k$ by the monomials $t^i$ with $i \ne 1$. If $t^2 = gh$ with $g, h \in A$, compare the lowest and the highest degrees of $g$ and $h$, and use that $A$ has no element whose lowest degree is $1$.
2. Show that $\mathbb{Z}[\omega]$ with $\omega = (-1 + \sqrt{-3})/2$ is the integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt{-3})$. Hint: an element $x = a + b\sqrt{-3}$ with $a, b \in \mathbb{Q}$ and $b \ne 0$ has the minimal polynomial $T^2 - 2aT + (a^2 + 3b^2)$. By Lemma 2.3.2, $x$ is integral over $\mathbb{Z}$ if and only if $2a \in \mathbb{Z}$ and $a^2 + 3b^2 \in \mathbb{Z}$. Show that this forces $2a, 2b \in \mathbb{Z}$ with $2a \equiv 2b \pmod 2$.
3. Let $A \subseteq B$ be domains with $B$ integral over $A$. Show that $A$ is a field if and only if $B$ is a field. This is [AM69, Proposition 5.7]. Hint: for $b \ne 0$ in $B$, take a monic equation of $b$ over $A$ of the least degree. Its constant term is not $0$, because $B$ is a domain. If $A$ is a field, solve the equation for $b^{-1}$.
