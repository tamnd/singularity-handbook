---
title: The extension theorem of Chevalley
nodes: []
sources: [ZS2, Stacks, AM69, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The extension theorem of Chevalley

In this section we prove that each local subring of a field is dominated by a valuation ring. This theorem gives the existence of valuations with a prescribed center, and it is the main tool to construct valuations.

*Why the theorem of Chevalley.* Section 1.1 gave valuations by explicit formulas. Most valuations of this volume are not given in this way. We need valuations with a prescribed property: a valuation that has a given point of a variety as its center (Section 1.4), a valuation of a large field that extends a given one (Corollary 1.3.5), or a valuation that excludes a given element that is not integral (Corollary 1.3.4). The theorem of Chevalley gives all of these at once, by the lemma of Zorn. The price is that the valuation is not explicit and in general not unique (Example 1.3.8). Atiyah and Macdonald prove the theorem in the form of homomorphisms to an algebraically closed field [AM69, Theorem 5.21], and they deduce the description of the integral closure [AM69, Corollary 5.22]. We prove it in the form of local rings and domination, which is the form that we use for centers.

**Definition 1.3.1 (domination).** Let $A$ and $B$ be local subrings of a field $K$. Then $B$ *dominates* $A$ if $A \subseteq B$ and $\mathfrak{m}_B \cap A = \mathfrak{m}_A$.

Domination is a partial order on the set of local subrings of $K$. If $A \subseteq B$ are local, then $B$ dominates $A$ if and only if $\mathfrak{m}_A \subseteq \mathfrak{m}_B$, because $\mathfrak{m}_B \cap A$ is a proper ideal of $A$ and so it is contained in $\mathfrak{m}_A$.

**Theorem 1.3.2 (Chevalley).** Let $K$ be a field and let $A \subseteq K$ be a local subring. Then there is a valuation ring of $K$ that dominates $A$. The valuation rings of $K$ are exactly the local subrings of $K$ that are maximal for domination.

Lean: `LocalSubring.exists_le_valuationSubring` (in Mathlib, for the first claim)

*Proof.* We prove three claims.

Step 1: a maximal element exists. Let $\Sigma$ be the set of local subrings of $K$ that dominate $A$. It contains $A$. Let $(B_i)_{i \in I}$ be a nonempty chain in $\Sigma$, and let $B = \bigcup_i B_i$ and $\mathfrak{n} = \bigcup_i \mathfrak{m}_{B_i}$. Since the $B_i$ form a chain, $B$ is a ring and $\mathfrak{n}$ is an ideal of $B$. If $j \ge i$ in the chain, then $\mathfrak{m}_{B_j} \cap B_i = \mathfrak{m}_{B_i}$. Let $x \in \mathfrak{m}_{B_i}$. If $x$ is a unit of $B$, then $x^{-1} \in B_j$ for some $j \ge i$, and $x \in \mathfrak{m}_{B_j}$ is a unit of $B_j$, which is false. Let $x \in B \setminus \mathfrak{n}$. Then $x \in B_i \setminus \mathfrak{m}_{B_i}$ for some $i$, so $x$ is a unit of $B_i$ and of $B$. Thus $\mathfrak{n}$ is the set of nonunits of $B$, so $B$ is local with maximal ideal $\mathfrak{n}$. Also $\mathfrak{n} \cap B_i = \mathfrak{m}_{B_i}$, so $B$ dominates each $B_i$, and $B \in \Sigma$. By the lemma of Zorn, $\Sigma$ has a maximal element $V$. It is maximal among all local subrings of $K$ for domination, since a local ring that dominates $V$ also dominates $A$.

Step 2: $V$ is a valuation ring. Let $x \in K^\times$. First we show: if $x \notin V$, then $\mathfrak{m}_V V[x] = V[x]$. Assume the contrary. Then $\mathfrak{m}_V V[x]$ is contained in a maximal ideal $\mathfrak{n}$ of $V[x]$. The ideal $\mathfrak{n} \cap V$ contains $\mathfrak{m}_V$ and does not contain $1$, so it is $\mathfrak{m}_V$. The local ring $V[x]_\mathfrak{n} \subseteq K$ contains $V$, and its maximal ideal meets $V$ in $\mathfrak{n} \cap V = \mathfrak{m}_V$. Thus $V[x]_\mathfrak{n}$ dominates $V$, so it equals $V$ by maximality, and $x \in V$. This is a contradiction.

Now assume that $x \notin V$ and $x^{-1} \notin V$. By the first part there are relations
$$1 = a_0 + a_1x + \dots + a_nx^n, \qquad 1 = b_0 + b_1x^{-1} + \dots + b_kx^{-k}$$
with all $a_i, b_j \in \mathfrak{m}_V$. Choose such relations with $n$ and $k$ as small as possible. Since $x$ and $x^{-1}$ play the same role, we may assume $n \ge k$. Also $n \ge 1$, since $1 \notin \mathfrak{m}_V$. The element $1 - b_0$ is a unit of $V$. Let $c_j = b_j/(1 - b_0) \in \mathfrak{m}_V$. Then $1 = c_1x^{-1} + \dots + c_kx^{-k}$, and we multiply by $x^n$:
$$x^n = c_1x^{n-1} + \dots + c_kx^{n-k}.$$
We put this into the first relation. We get $1 = a_0 + a_1x + \dots + a_{n-1}x^{n-1} + a_n(c_1x^{n-1} + \dots + c_kx^{n-k})$. This is a relation of degree at most $n - 1$ with coefficients in $\mathfrak{m}_V$, which contradicts the choice of $n$. So $x \in V$ or $x^{-1} \in V$.

Step 3: each valuation ring is maximal. Let $W$ be a valuation ring of $K$ and let $B$ be a local subring that dominates $W$. Let $x \in B$. If $x \notin W$, then $x^{-1} \in W$, and $x^{-1}$ is not a unit of $W$. So $x^{-1} \in \mathfrak{m}_W \subseteq \mathfrak{m}_B$. But $x^{-1}$ is a unit of $B$, because $x \in B$. This is a contradiction, so $B = W$.

Steps 1 and 2 give the first claim. Steps 2 and 3 give the second claim: a maximal local subring is the ring $V$ of Step 1 for $A = V$, so it is a valuation ring. $\square$

This is [ZS2, Chapter VI, Section 4] and [Stacks, Tag 00IA]. Atiyah and Macdonald prove the same theorem in a form with homomorphisms to an algebraically closed field [AM69, Theorem 5.21]. The proof uses the axiom of choice. The valuation ring is not unique in general, and the examples of Section 1.6 give many valuation rings that dominate the same local ring.

**Corollary 1.3.3.** Let $K$ be a field, let $A \subseteq K$ be a subring and let $\mathfrak{p}$ be a prime ideal of $A$. Then there is a valuation ring $V$ of $K$ with $A \subseteq V$ and $\mathfrak{m}_V \cap A = \mathfrak{p}$.

Lean: `Singularity.exists_valuationSubring_of_isPrime`

*Proof.* The ring $A$ is a domain, and $A_\mathfrak{p}$ is a local subring of $K$. By Theorem 1.3.2 there is a valuation ring $V$ that dominates $A_\mathfrak{p}$. Then $\mathfrak{m}_V \cap A = \mathfrak{m}_V \cap A_\mathfrak{p} \cap A = \mathfrak{p}A_\mathfrak{p} \cap A = \mathfrak{p}$. $\square$

**Corollary 1.3.4.** Let $K$ be a field and let $A \subseteq K$ be a subring. The integral closure of $A$ in $K$ is the intersection of the valuation rings of $K$ that contain $A$.

Lean: `iInf_valuationSubring_superset` (in Mathlib)

*Proof.* Let $V$ be a valuation ring with $A \subseteq V$. By Lemma 1.1.8, $V$ is integrally closed, so it contains the integral closure of $A$. Conversely, let $x \in K$ be not integral over $A$. Then $x \ne 0$. Let $y = x^{-1}$. We claim that $y$ is not a unit of $A[y]$. Otherwise $1 = y(c_0 + c_1y + \dots + c_my^m)$ with $c_i \in A$. We multiply by $x^{m+1}$ and get $x^{m+1} = c_0x^m + c_1x^{m-1} + \dots + c_m$, so $x$ is integral over $A$, which is false. Thus $y$ lies in a maximal ideal $\mathfrak{n}$ of $A[y]$. By Corollary 1.3.3 there is a valuation ring $V$ with $A[y] \subseteq V$ and $\mathfrak{m}_V \cap A[y] = \mathfrak{n}$. Then $y \in \mathfrak{m}_V$, so $x = y^{-1} \notin V$. $\square$

This is [AM69, Corollary 5.22] and [Mat, Theorem 10.4]. Corollary 1.3.3 is [Mat, Theorem 10.2]. In particular an integrally closed domain is the intersection of the valuation rings of its field of fractions that contain it. In Mathlib this is `Subring.eq_iInf_of_isIntegrallyClosedIn`.

### Extension to a larger field

**Corollary 1.3.5.** Let $L/K$ be a field extension and let $v$ be a valuation of $K$. Then there is a valuation $w$ of $L$ whose restriction to $K$ is equivalent to $v$.

Lean: `Singularity.Valuation.exists_hasExtension`, `Singularity.ValuationSubring.exists_comap_eq` (the form with valuation rings)

*Proof.* The ring $\mathcal{O}_v$ is a local subring of $L$. By Theorem 1.3.2 there is a valuation ring $W$ of $L$ that dominates $\mathcal{O}_v$. The ring $W \cap K$ is a valuation ring of $K$, since for $x \in K^\times$ one of $x$ and $x^{-1}$ lies in $W$, and it contains $\mathcal{O}_v$. Its maximal ideal is $\mathfrak{m}_W \cap K$: an element $x \ne 0$ of $W \cap K$ is a unit of $W \cap K$ if and only if $x^{-1} \in W$, that is, if and only if $x \notin \mathfrak{m}_W$. This maximal ideal meets $\mathcal{O}_v$ in $\mathfrak{m}_W \cap \mathcal{O}_v = \mathfrak{m}_v$. So $W \cap K$ dominates $\mathcal{O}_v$, and $W \cap K = \mathcal{O}_v$ by Step 3 of the proof of Theorem 1.3.2. The valuation $w = v_W$ restricts to a valuation of $K$ with ring $W \cap K = \mathcal{O}_v$. By Theorem 1.1.7 this restriction is equivalent to $v$. $\square$

When $w$ extends $v$, we identify $\Gamma_v$ with a subgroup of $\Gamma_w$, and $Kv$ with a subfield of $Lw$. We write $(L/K, w)$ for this situation, and we call $w$ an *extension* of $v$.

The extension theorem is also Engler and Prestel, Valued Fields, Section 3.1, and [ZS2, Chapter VI, Section 4].

### Worked examples

The first example computes all extensions of the $p$-adic valuation to the field $\mathbb{Q}(i)$, in the three cases that can occur. The second computes an integral closure by Corollary 1.3.4. The third shows that the valuation ring of Theorem 1.3.2 is far from unique.

**Example 1.3.6 (the extensions of $v_p$ to $\mathbb{Q}(i)$).** Let $L = \mathbb{Q}(i)$ with $i^2 = -1$, and let $v_p$ be the valuation of Example 1.1.9. The ring $\mathbb{Z}[i]$ is a principal ideal domain, since it is Euclidean for the norm $N(a + bi) = a^2 + b^2$. For a prime element $\pi$ of $\mathbb{Z}[i]$, the order $w_\pi$ of $\pi$ in a fraction is a valuation of $L$, with ring $\mathbb{Z}[i]_{(\pi)}$, residue field $\mathbb{Z}[i]/(\pi)$ and value group $\mathbb{Z}$. The proof is that of Example 1.1.9, with unique factorization in $\mathbb{Z}[i]$.

*All extensions.* Let $W$ be a valuation ring of $L$ whose restriction to $\mathbb{Q}$ is $\mathbb{Z}_{(p)}$, as in Corollary 1.3.5. The element $i$ is integral over $\mathbb{Z}$, and $W$ is integrally closed (Lemma 1.1.8, part 4), so $\mathbb{Z}[i] \subseteq W$. The prime $\mathfrak{q} = \mathfrak{m}_W \cap \mathbb{Z}[i]$ satisfies $\mathfrak{q} \cap \mathbb{Z} = \mathfrak{m}_W \cap \mathbb{Z}_{(p)} \cap \mathbb{Z} = p\mathbb{Z}$. So $\mathfrak{q} = (\pi)$ for a prime factor $\pi$ of $p$ in $\mathbb{Z}[i]$. By Lemma 1.4.2, $W$ dominates the valuation ring $\mathbb{Z}[i]_{(\pi)}$, so $W = \mathbb{Z}[i]_{(\pi)}$ by Step 3 of the proof of Theorem 1.3.2. Conversely, each $\mathbb{Z}[i]_{(\pi)}$ with $\pi \mid p$ contains $\mathbb{Z}_{(p)}$: if $\pi$ divides an integer $m$, then $N(\pi)$, a power of $p$ greater than 1, divides $N(m) = m^2$, so $p \mid m$. Thus the extensions of $v_p$ to $L$ correspond to the prime factors of $p$ in $\mathbb{Z}[i]$, up to units. We write $e$ for the index $(\Gamma_w : \Gamma_{v_p})$ and $f$ for the degree $[Lw : \mathbb{F}_p]$.

*The prime $p = 5$ splits.* We have $5 = (2 + i)(2 - i)$, and both factors have norm 5, so they are prime. They are not associate: the associates of $2 - i$ are $2 - i$, $1 + 2i$, $-2 + i$ and $-1 - 2i$. So $v_5$ has two extensions $w_{2+i}$ and $w_{2-i}$. They differ on $2 + i$: $w_{2+i}(2 + i) = 1$ and $w_{2-i}(2 + i) = 0$. Both have $w(5) = 1$, so $e = 1$. Both residue fields have $N(2 \pm i) = 5$ elements, so $f = 1$. In $\mathbb{Z}[i]/(2 + i)$ we have $i \equiv -2$, and in $\mathbb{Z}[i]/(2 - i)$ we have $i \equiv 2$.

*The prime $p = 3$ is inert.* If $3 = \alpha\beta$ with nonunits $\alpha, \beta$, then $N(\alpha) = 3$, but $a^2 + b^2 = 3$ has no integer solution. So $3$ is prime in $\mathbb{Z}[i]$, and $v_3$ has one extension $w_3$, with $w_3(3) = 1$ and $e = 1$. Its residue field is $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[X]/(X^2 + 1)$. The polynomial $X^2 + 1$ has no root in $\mathbb{F}_3$, so the residue field is $\mathbb{F}_9$ and $f = 2$.

*The prime $p = 2$ ramifies.* We have $2 = -i(1 + i)^2$, and $1 + i$ is prime of norm 2. So $v_2$ has one extension $w = w_{1+i}$, and $w(2) = 2$. The restriction of $w$ to $\mathbb{Q}$ is $2v_2$, which is equivalent to $v_2$. With the identification of Corollary 1.3.5 we use $w/2$, with value group $\frac{1}{2}\mathbb{Z} \supseteq \mathbb{Z}$, so $e = 2$. The residue field $\mathbb{Z}[i]/(1 + i)$ has 2 elements, so $f = 1$.

In the three cases the sum of the products $ef$ over the extensions is $1 + 1 = 2$, $2$ and $2$, which is $[L : \mathbb{Q}]$. Theorem 3.1.2 proves that this sum is at most the degree in general, and Section 3.2 studies the defect, the case where it is smaller.

**Example 1.3.7 (an integral closure by valuations).** Let $k$ be a field, $K = k(t)$ and $A = k[t^2, t^3]$. Then $\operatorname{Frac} A = K$, since $t = t^3/t^2$. We compute the integral closure of $A$ in $K$ by Corollary 1.3.4. Let $V$ be a valuation ring of $K$ with $A \subseteq V$, and let $v = v_V$. If $v(t) < 0$, then $v(t^2) = 2v(t) < 0$, which contradicts $t^2 \in V$. So $t \in V$ and $k[t] \subseteq V$. The valuation rings of $K$ that contain $k[t]$ are $K$ and the rings $k[t]_{(P)}$ for the monic irreducible polynomials $P$ (Example 1.5.6). Their intersection is $k[t]$: if $f = g/h$ with coprime polynomials and $h$ not constant, choose an irreducible factor $P$ of $h$; then $P \nmid g$, and $f \notin k[t]_{(P)}$. So the intersection of the valuation rings that contain $A$ is $k[t]$, and by Corollary 1.3.4 the integral closure of $A$ is $k[t]$. One checks this directly: $t$ is a root of $T^2 - t^2 \in A[T]$, and $k[t]$ is integrally closed because it is factorial. The proof of Corollary 1.3.4 for the element $x = 1/t$, which is not integral, takes $y = t$, the maximal ideal $\mathfrak{n} = (t)$ of $A[y] = k[t]$, and the valuation ring $V = k[t]_{(t)}$ of Example 1.1.10. Indeed $x \notin V$.

**Example 1.3.8 (many valuation rings dominate one local ring).** Let $k$ be a field, $K = k(x, y)$ and $A = k[x, y]_{(x, y)}$, the local ring of the origin of the plane. We give three valuation rings of $K$ that dominate $A$.

1. The valuation $v$ of Example 1.1.11, with $v(x) = (0, 1)$ and $v(y) = (1, 0)$ in $\mathbb{Z}^2$ with the lexicographic order.
2. The valuation $v'$ with $v'(x) = (1, 0)$ and $v'(y) = (0, 1)$. It is the valuation of Example 1.1.11 with the roles of $x$ and $y$ exchanged.
3. The order $v_1(f) = \max\{n : f \in (x, y)^n\}$ of Example 1.6.2, with $v_1(x) = v_1(y) = 1$ in $\mathbb{Z}$.

Each of them dominates $A$. Indeed, each monomial has a value $\ge 0$, so each polynomial has a value $\ge 0$. A polynomial $f$ with $f(0, 0) \ne 0$ has value $0$, because its constant term has value $0$ and each other monomial has a positive value. So $A \subseteq \mathcal{O}$, and $x, y$ have positive values, so $\mathfrak{m}_A = (x, y)A \subseteq \mathfrak{m}$, in each case. The three rings are distinct. The element $y/x$ has $v(y/x) = (1, -1) > 0$, $v'(y/x) = (-1, 1) < 0$ and $v_1(y/x) = 0$. So $y/x \in \mathfrak{m}_v$, $y/x \notin \mathcal{O}_{v'}$, and $y/x$ is a unit of $\mathcal{O}_{v_1}$. Their invariants differ too: the value groups are $\mathbb{Z}^2$, $\mathbb{Z}^2$ and $\mathbb{Z}$, and the residue fields are $k$, $k$ and $k(\overline{y/x})$, with $\overline{y/x}$ transcendental over $k$ (Example 1.6.2).

In Step 2 of the proof of Theorem 1.3.2, the element $y/x$ or its inverse must lie in the maximal ring $V$. The ring $\mathcal{O}_v$ takes $y/x$, the ring $\mathcal{O}_{v'}$ takes $x/y$, and $\mathcal{O}_{v_1}$ takes both. The lemma of Zorn makes such a choice for each element of $K$ at once. Geometrically, $A[y/x]$ is the ring of a chart of the blowup of the origin, and the choice decides on which chart, and at which point of the exceptional curve, the center of the valuation lies (Section 1.4 and Exercise 3 of Section 1.4).

### Exercises

1. Let $L = \mathbb{Q}(\sqrt{2})$. Find all extensions of $v_7$, $v_2$ and $v_3$ to $L$, with their indices $e$ and degrees $f$, as in Example 1.3.6. Hint: $\mathbb{Z}[\sqrt{2}]$ is the integral closure of $\mathbb{Z}$ in $L$, and it is a principal ideal domain (it is Euclidean for $|a^2 - 2b^2|$). For $p = 7$, use $7 = (3 + \sqrt{2})(3 - \sqrt{2})$. The two primes are distinct, because in $\mathbb{Z}[\sqrt{2}]/(3 + \sqrt{2}) \cong \mathbb{F}_7$ the class of $\sqrt{2}$ is $4$, and in $\mathbb{Z}[\sqrt{2}]/(3 - \sqrt{2})$ it is $3$. For $p = 2$, use $2 = \sqrt{2}^2$. For $p = 3$, check that $2$ is not a square modulo $3$.
2. Let $a, b \ge 1$ be coprime, and let $v_{a,b}$ be the monomial valuation of Example 1.6.2 with $v(x) = a$ and $v(y) = b$. Show that each $v_{a,b}$ dominates $A = k[x, y]_{(x, y)}$, and that the rings of $v_{a,b}$ and $v_{a',b'}$ are distinct for $(a, b) \ne (a', b')$. So infinitely many valuation rings dominate $A$. Hint: $v_{a',b'}(x^b/y^a) = a'b - b'a$, and this is not $0$ when the two pairs are distinct and each pair is coprime.
3. Let $K = \mathbb{Q}(\sqrt{-3})$ and $\omega = (1 + \sqrt{-3})/2$, so that $\omega^2 = \omega - 1$. Show without Lemma 1.1.8 that each valuation ring $V$ of $K$ with $\mathbb{Z}[\sqrt{-3}] \subseteq V$ contains $\omega$. Deduce from Corollary 1.3.4 that $\mathbb{Z}[\sqrt{-3}]$ is not integrally closed. Hint: if $v(\omega) < 0$, then $v(\omega^2) = 2v(\omega) < \min(v(\omega), v(1))$, but $v(\omega - 1) \ge \min(v(\omega), 0)$. The element $\omega$ is not in $\mathbb{Z}[\sqrt{-3}]$.
4. Let $L/K$ be an algebraic field extension and let $W$ be a valuation ring of $L$. Show that $W = L$ if and only if $W \cap K = K$. Deduce that a nontrivial valuation of $L$ restricts to a nontrivial valuation of $K$. Hint: if $K \subseteq W$, each $x \in L^\times$ is integral over $K$, and so is $x^{-1}$. Use part 4 of Lemma 1.1.8.
