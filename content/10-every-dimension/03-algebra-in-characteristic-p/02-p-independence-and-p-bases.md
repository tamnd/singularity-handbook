---
title: p-independence and p-bases
nodes: [SG0V100305, SG0V100306, SG0V100307, SG0V100308, SG0V100309, SG0V10030A, SG0V10030B, SG0V10030C, SG0V10030D]
sources: [Mat, Mac39, Har, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## $p$-independence and $p$-bases

Over a perfect field $k$, a function field $K/k$ has a separating transcendence basis, and its elements are the coordinates along which one differentiates. Over an imperfect field this fails twice. The extension $K/k$ may have no separating transcendence basis at all (Example 3.2.9), and even when it has one, derivations of $K$ that do not vanish on $k$ are invisible to it. The replacement is a $p$-basis of $K$ itself: a set $B$ such that $K$ is generated over the subfield $K^p$ by $B$, with no redundancy. A $p$-basis mixes transcendental coordinates and generators of the ground field, and its size, the $p$-degree, is the invariant that replaces the transcendence degree in this book.

### Definitions

For a subset $B$ of a field $K$ of characteristic $p$, a *$p$-monomial* in $B$ is a product $b^\alpha = \prod_{b \in B}b^{\alpha_b}$, where $\alpha \colon B \to \{0, 1, \dots, p-1\}$ has finite support. Since $b^p \in K^p$ for every $b$, the subring $K^p[B]$ is spanned over $K^p$ by the $p$-monomials, and it equals the subfield $K^p(B)$ because every element of $B$ is algebraic over $K^p$.

**Definition 3.2.1 ($p$-independence, $p$-basis, $p$-degree).** Let $K$ be a field of characteristic $p$. A subset $B \subseteq K$ is *$p$-independent* if the $p$-monomials in $B$ are linearly independent over $K^p$. It is a *$p$-basis* of $K$ if it is $p$-independent and $K = K^p(B)$. The *$p$-degree* $\operatorname{pdeg}K$ is the cardinality of a $p$-basis of $K$ (well defined by Theorem 3.2.3). For a field $k$ of characteristic $p$ we also write $\delta_k = \operatorname{pdeg}k$.

Node: SG0V100305 · Lean: `Singularity.IsPBasisSet`

Lean: `Singularity.IsPBasisSet` and `Singularity.IsPIndependentSet`, with the p-degree `Singularity.pDegree` in ENat.

The motivating problem is to count the independent directions of $K$ over $K^p$. Every additive derivation of $K$ kills $K^p$ (Section 3.3), so derivations see exactly these directions, and Theorem 3.3.4 shows that a $p$-basis gives coordinates for all derivations of $K$.

For $K = \mathbb F_p(t)$ the set $\{t\}$ is a $p$-basis: $K^p = \mathbb F_p(t^p)$ and $1, t, \dots, t^{p-1}$ is a basis of $K$ over it (Section 3.1). The same holds for $\mathbb F_p((t))$: every Laurent series is uniquely $\sum_{i=0}^{p-1}t^if_i(t^p)$ with $f_i \in \mathbb F_p((t))$, and $f_i(t^p) = f_i(t)^p$. If $k$ is perfect, $\{x_1, \dots, x_d\}$ is a $p$-basis of $k(x_1, \dots, x_d)$ (Theorem 3.2.4(a)). A perfect field has the empty $p$-basis and $p$-degree $0$. Two non-examples in $K = \mathbb F_p(t)$: the set $\{t, t+1\}$ is not $p$-independent, since $t + 1 = 1 \cdot t + 1 \cdot 1$ is a nontrivial $K^p$-relation among the monomials $1, t, t+1$; and $\{t^p\}$ is not $p$-independent, since $t^p \in K^p$.

A field $K$ of characteristic $p$ is *F-finite* if $[K : K^p] < \infty$; by Theorem 3.2.3 this means that $\operatorname{pdeg}K$ is finite, and then $[K : K^p] = p^{\operatorname{pdeg}K}$. Definition 3.4.1 below extends the notion to rings. The ground fields of this book are F-finite fields.

The second definition is the correct notion of separability for extensions that need not be algebraic. It is phrased through $p$-th powers so that it applies to infinitely generated extensions such as $\mathbb F_p((t))/\mathbb F_p(t)$.

**Definition 3.2.2 (separable extension, separably placed subfield).** An extension $K/k$ of fields of characteristic $p$ is *separable* if $k$ and $K^p$ are linearly disjoint over $k^p$, that is, if the multiplication map $k \otimes_{k^p}K^p \to K$ is injective. Equivalently, every family of elements of $k$ that is linearly independent over $k^p$ remains linearly independent over $K^p$. A subfield $E \subseteq K$ is *separably placed* in $K$ if $K/E$ is separable.

Node: SG0V100306 · Lean: `Singularity.IsSeparablyPlaced`

Lean: `Singularity.IsSeparablyPlaced`, in the equivalent form with linear independence over the p-th powers.

The equivalence in the definition holds because a $k^p$-independent family $(e_i)$ in $k$ extends to a $k^p$-basis, so $(e_i \otimes 1)$ is part of a basis of the free $K^p$-module $k \otimes_{k^p}K^p$; the family $(e_i)$ stays $K^p$-independent if the multiplication map is injective, and conversely if a basis stays independent the map is injective. For an algebraic extension the definition agrees with the usual one; Lemma 3.2.6 proves the direction used in this book, that a separable algebraic extension is separable in this sense. For example $k(x)/k$ is separable for $x$ transcendental: a $p$-basis $B$ of $k$ stays $p$-independent in $k(x)$ by Theorem 3.2.4(a), and Theorem 3.2.7 applies. A non-example is the function field of $y^2 + x^2 + t = 0$ over $\mathbb F_2(t)$, treated in Example 3.2.9.

### Existence and the degree count

**Theorem 3.2.3 (existence and invariance of $p$-bases).** Let $K$ be a field of characteristic $p$.

(a) Every $p$-independent subset of $K$ is contained in a $p$-basis. In particular $K$ has a $p$-basis.

(b) Any two $p$-bases of $K$ have the same cardinality.

(c) If $B$ is a $p$-basis, then for every $e \ge 1$ the monomials $b^\alpha$ with $0 \le \alpha_b < p^e$ form a basis of $K$ over $K^{p^e}$, and $K = K^{p^e}(B)$. If $B$ is finite, $[K : K^p] = p^{\lvert B\rvert}$.

Node: SG0V100307 · Lean: in parts, below

Lean: part (a) is `Singularity.IsPIndependentSet.exists_isPBasisSet_superset`, with the existence of a $p$-basis as `Singularity.exists_isPBasisSet`, and part (b) is `Singularity.IsPBasisSet.cardinalMk_eq`. Part (c) holds for every $e$ and every $p$-basis, finite or not: the monomials are linearly independent over $K^{p^e}$ by `Singularity.IsPIndependent.linearIndependent_iterateFrobenius`, they span $K$ over $K^{p^e}$ by `Singularity.IsPBasisSet.exists_mem_span_pMonomial`, and $K = K^{p^e}(B)$ is `Singularity.IsPBasisSet.adjoin_iterateFrobenius_eq_top`. For finite $B$, $[K : K^p] = p^{\lvert B\rvert}$ is `Singularity.finrank_frobenius_range_eq`, and the basis of $K$ over $K^{p^e}$ and its size $p^{e\lvert B\rvert}$ are `Singularity.IsPBasis.iterateFrobeniusBasis` and `Singularity.IsPBasis.finrank_iterateFrobenius_range_eq`.

*Idea of the proof.* The operator $S \mapsto K^p(S)$ behaves like linear span: adjoining one element raises the degree by $1$ or $p$, and this gives an exchange property. The $p$-independent sets are the sets with no redundant element, and the statements are those of the basis theorem for such an operator.

*Proof.* *Step 1: one element.* Let $E$ be a field with $K^p \subseteq E \subseteq K$ and let $b \in K \setminus E$. Then $b^p \in E$, and $b^p \notin E^p$ since $b^p = c^p$ with $c \in E$ would give $b = c$. By Proposition 3.1.4(b), $T^p - b^p$ is irreducible over $E$, so $[E(b) : E] = p$ with basis $1, b, \dots, b^{p-1}$. If $b \in E$ the degree is $1$.

*Step 2: a criterion.* For $b_1, \dots, b_r \in K$ the following are equivalent: (i) $\{b_1, \dots, b_r\}$ is $p$-independent, with $r$ distinct elements; (ii) $[K^p(b_1, \dots, b_r) : K^p] = p^r$; (iii) $b_i \notin K^p(b_j : j \ne i)$ for every $i$. The $p^r$ monomials span $K^p(b_1, \dots, b_r)$ over $K^p$, so the degree is at most $p^r$, with equality exactly when they are independent; this is (i) $\Leftrightarrow$ (ii). If (iii) fails for some $i$, the field is generated over $K^p$ by $r - 1$ elements and has degree at most $p^{r-1}$, so (ii) fails. If (iii) holds, then in the tower $K^p \subseteq K^p(b_1) \subseteq \dots \subseteq K^p(b_1, \dots, b_r)$ no step has degree $1$, since $b_i \notin K^p(b_1, \dots, b_{i-1})$; by Step 1 each step has degree $p$, and (ii) holds. A linear relation involves finitely many monomials, so an arbitrary subset $B$ is $p$-independent if and only if each finite subset is, that is, if and only if $b \notin K^p(B \setminus \{b\})$ for every $b \in B$ (the field $K^p(B \setminus \{b\})$ is the union of the fields $K^p(F)$ over finite $F \subseteq B \setminus \{b\}$).

*Step 3: exchange.* Let $S \subseteq K$ and $a, b \in K$ with $a \in K^p(S \cup \{b\}) \setminus K^p(S)$. Put $E = K^p(S)$. Then $b \notin E$, so $[E(b) : E] = p$ by Step 1, and $E \subsetneq E(a) \subseteq E(b)$ with $[E(a) : E] = p$. Hence $E(a) = E(b)$ and $b \in K^p(S \cup \{a\})$.

*Step 4: maximal sets are $p$-bases.* Let $S_0$ be $p$-independent. The union of a chain of $p$-independent sets containing $S_0$ is $p$-independent, since a relation involves finitely many elements. By Zorn's lemma there is a maximal $p$-independent $B \supseteq S_0$. Let $x \in K$ and suppose $x \notin K^p(B)$. We check the criterion of Step 2 for $B \cup \{x\}$. First, $x \notin K^p(B)$. Next, if some $b \in B$ lay in $K^p((B \setminus \{b\}) \cup \{x\})$, then since $b \notin K^p(B \setminus \{b\})$, Step 3 would give $x \in K^p(B)$, which is false. So $B \cup \{x\}$ is $p$-independent, against maximality. Hence $K = K^p(B)$ and $B$ is a $p$-basis. With $S_0 = \emptyset$ we obtain a $p$-basis of $K$. This proves (a).

*Step 5: the degree.* Let $B$ be a $p$-basis. The monomials in $B$ span $K^p[B] = K^p(B) = K$ over $K^p$ and are independent, so they form a basis. If $B$ is finite there are $p^{\lvert B\rvert}$ of them, so $[K : K^p] = p^{\lvert B\rvert}$. For (c) we induct on $e$, the case $e = 1$ being done. The map $F_K^e$ is an isomorphism of fields $K \to K^{p^e}$ carrying $K^p$ to $K^{p^{e+1}}$ and $b^\gamma$ to $(b^{p^e})^\gamma$. So the elements $b^{p^e\gamma}$ with $0 \le \gamma_b < p$ form a basis of $K^{p^e}$ over $K^{p^{e+1}}$. By induction the $b^\alpha$ with $0 \le \alpha_b < p^e$ form a basis of $K$ over $K^{p^e}$. The products $b^{\alpha + p^e\gamma}$ therefore form a basis of $K$ over $K^{p^{e+1}}$, and every exponent $\eta$ with $0 \le \eta_b < p^{e+1}$ is uniquely of the form $\alpha + p^e\gamma$. Since these monomials lie in $K^{p^{e+1}}[B]$, we get $K = K^{p^{e+1}}(B)$.

*Step 6: invariance.* Let $B, B'$ be $p$-bases. If $B$ is finite, then every finite $p$-independent set has at most $\log_p[K : K^p] = \lvert B\rvert$ elements by Step 2, so $B'$ is finite, and $p^{\lvert B'\rvert} = [K:K^p] = p^{\lvert B\rvert}$ by Step 5. Suppose both are infinite. Each $b' \in B'$ lies in $K^p(F_{b'})$ for a finite set $F_{b'} \subseteq B$. Let $F = \bigcup_{b' \in B'}F_{b'}$. Then $K = K^p(B') \subseteq K^p(F)$. If $b \in B \setminus F$, then $b \in K^p(F) \subseteq K^p(B \setminus \{b\})$, contradicting Step 2. So $B = F$ and $\lvert B\rvert \le \lvert B'\rvert \cdot \aleph_0 = \lvert B'\rvert$. By symmetry $\lvert B\rvert = \lvert B'\rvert$. This proves (b). $\square$

For an infinite $p$-basis $B$ the set of monomials has cardinality $\lvert B\rvert$, so in all cases $[K : K^p]$ is determined by $\operatorname{pdeg}K$ and conversely. The next theorem computes the $p$-degree of the fields that occur in algebraic geometry over an F-finite field.

**Theorem 3.2.4 (degree count).** Let $k$, $M$, $L$ be fields of characteristic $p$.

(a) If $x_1, \dots, x_d$ are algebraically independent over $k$ and $B$ is a $p$-basis of $k$, then $B \cup \{x_1, \dots, x_d\}$ is a $p$-basis of $k(x_1, \dots, x_d)$. So $\operatorname{pdeg}k(x_1, \dots, x_d) = d + \operatorname{pdeg}k$.

(b) If $L/M$ is finite, then $\operatorname{pdeg}L = \operatorname{pdeg}M$ and $[L : L^p] = [M : M^p]$.

(c) If $k$ is F-finite and $L/k$ is finitely generated, then $L$ is F-finite and
$$\operatorname{pdeg}L = \operatorname{trdeg}_kL + \operatorname{pdeg}k.$$

(d) Let $k$ be F-finite, $X$ an integral scheme of finite type over $k$ with function field $K$, and $x \in X$. Then
$$\operatorname{pdeg}K = \dim\mathcal O_{X,x} + \operatorname{pdeg}\kappa(x).$$

(e) If $L/M$ is algebraic and $M$ is F-finite, then $\operatorname{pdeg}L \le \operatorname{pdeg}M$.

Node: SG0V100308 · Lean: in parts, below

Lean: part (a) is `Singularity.isPBasisSet_union_of_algebraicIndependent`, for a $p$-basis of any cardinality and for $K$ separable algebraic over $k(x_1, \dots, x_d)$, with $\operatorname{pdeg}$ in the extended natural numbers as `Singularity.pDegree_eq_card_add_of_algebraicIndependent`. Part (b) is `Singularity.pDegree_eq_of_finite` with `Singularity.rank_frobenius_eq_of_finite`, parts (c) and (e) are `Singularity.pDegree_eq_trdeg_add` and `Singularity.pDegree_le_of_isAlgebraic`, and part (d) for the local rings of $X$ is `Singularity.pDegree_eq_ringKrullDim_add`.

*Proof.* (a) By induction on $d$ it suffices to treat one variable $x$ transcendental over $k$. We have $k(x)^p = k^p(x^p)$. *Spanning.* An element of $k(x)$ is $f/g = fg^{p-1}/g^p$ with $f, g \in k[x]$, and $g^p \in k(x)^p$. Since $k = k^p[B]$, the ring $k[x]$ is spanned over $k^p[x^p]$ by the elements $b^\alpha x^i$ with $0 \le i < p$. So $k(x) = k(x)^p(B \cup \{x\})$. *Independence.* Suppose $\sum_{\alpha, i}c_{\alpha,i}b^\alpha x^i = 0$ with $c_{\alpha,i} \in k^p(x^p)$, finitely many nonzero, $0 \le i < p$. Multiplying by a common denominator, which is a $p$-th power of a polynomial and lies in $k^p[x^p]$, we may assume $c_{\alpha,i} = \sum_jc_{\alpha,i,j}x^{pj}$ with $c_{\alpha,i,j} \in k^p$. The relation reads $\sum_{i,j}\big(\sum_\alpha c_{\alpha,i,j}b^\alpha\big)x^{pj+i} = 0$ in $k[x]$. The exponents $pj + i$ are pairwise distinct, so $\sum_\alpha c_{\alpha,i,j}b^\alpha = 0$ for all $i, j$, and $p$-independence of $B$ in $k$ gives $c_{\alpha,i,j} = 0$. So $B \cup \{x\}$ is a $p$-basis of $k(x)$.

(b) Consider the two towers $M^p \subseteq L^p \subseteq L$ and $M^p \subseteq M \subseteq L$. Multiplicativity of degrees, as cardinals, gives
$$[L : L^p]\,[L^p : M^p] = [L : M]\,[M : M^p].$$
The isomorphism $F_L \colon L \to L^p$ carries $M$ onto $M^p$, so $[L^p : M^p] = [L : M]$, a positive integer. If $[M : M^p]$ is finite, cancelling gives $[L : L^p] = [M : M^p]$. If it is infinite, then both sides are infinite and multiplying an infinite cardinal by a positive integer does not change it, so again $[L : L^p] = [M : M^p]$. Since $[K:K^p]$ determines $\operatorname{pdeg}K$, we get $\operatorname{pdeg}L = \operatorname{pdeg}M$.

(c) Let $x_1, \dots, x_d$ be a transcendence basis of $L/k$, so $d = \operatorname{trdeg}_kL$. Since $L$ is finitely generated and algebraic over $k(x)$, it is finite over $k(x)$. By (a) and (b), $\operatorname{pdeg}L = \operatorname{pdeg}k(x) = d + \operatorname{pdeg}k$, which is finite.

(d) Let $Z$ be the closure of $x$, an integral closed subscheme with function field $\kappa(x)$. For an integral scheme of finite type over a field, the dimension is the transcendence degree of the function field, and $\dim\mathcal O_{X,x} + \dim Z = \dim X$ [Har, Theorem I.1.8A and Exercise II.3.20]. So $\dim\mathcal O_{X,x} = \operatorname{trdeg}_kK - \operatorname{trdeg}_k\kappa(x)$. Both $K$ and $\kappa(x)$ are finitely generated over $k$, and (c) gives $\operatorname{pdeg}K - \operatorname{pdeg}\kappa(x) = \operatorname{trdeg}_kK - \operatorname{trdeg}_k\kappa(x) = \dim\mathcal O_{X,x}$.

(e) Let $S \subseteq L$ be $p$-independent and $F \subseteq S$ finite. Put $M' = M(F)$, a finite extension of $M$, so $\operatorname{pdeg}M' = \operatorname{pdeg}M$ by (b). The $p$-monomials in $F$ are independent over $L^p$, hence over the subfield $M'^p$, so $F$ is $p$-independent in $M'$ and extends to a $p$-basis of $M'$ by Theorem 3.2.3. So $\lvert F\rvert \le \operatorname{pdeg}M$. Thus every $p$-independent subset of $L$, in particular a $p$-basis, has at most $\operatorname{pdeg}M$ elements. $\square$

The inequality in (e) can be strict: $\mathbb F_p(t)^{\mathrm{perf}}$ is algebraic over $\mathbb F_p(t)$ and has $p$-degree $0$. Part (d) is the form in which the $p$-degree enters the local theory: the $p$-degree of the function field splits as the dimension of the local ring plus the $p$-degree of its residue field. For $X = \mathbb A^1_k$ with $k = \mathbb F_p(t)$ and $x$ the closed point $y^p - t = 0$, we get $\operatorname{pdeg}K = 2 = 1 + \operatorname{pdeg}\mathbb F_p(t^{1/p})$.

**Proposition 3.2.5 (perfect ground fields).** Let $k$ be a perfect field. Then $k$ is F-finite with empty $p$-basis. If $L/k$ is finitely generated, a subset of $L$ is a $p$-basis of $L$ if and only if it is a separating transcendence basis of $L/k$. In particular $L/k$ has a separating transcendence basis, and $\operatorname{pdeg}L = \operatorname{trdeg}_kL$.

Node: SG0V100309 · Lean: `Singularity.isPBasis_iff_isTranscendenceBasis_and_isSeparable`

Lean: the first claim is `Singularity.isPBasis_empty_iff`. For $L/k$ finitely generated, the comparison of $p$-bases with separating transcendence bases is `Singularity.isPBasis_iff_isTranscendenceBasis_and_isSeparable`, for finite subsets of $L$, which is no restriction since both kinds of bases are finite here; the last sentence is `Singularity.exists_isPBasis_card_eq_trdeg` and `Singularity.pDegree_eq_trdeg_of_perfectField`.

*Proof.* Since $k = k^p$, the empty set is a $p$-basis. Let $d = \operatorname{trdeg}_kL$; by Theorem 3.2.4(c), $\operatorname{pdeg}L = d$ and $[L : L^p] = p^d$.

Let $x_1, \dots, x_d$ be a separating transcendence basis and $M = k(x)$. For $\alpha \in L$ the element $\alpha$ is separable over $M$, hence over $M(\alpha^p)$, and it is a root of $T^p - \alpha^p \in M(\alpha^p)[T]$, whose only root is $\alpha$. A separable element whose minimal polynomial has a single root has degree $1$, so $\alpha \in M(\alpha^p) \subseteq L^p(M)$. Hence $L = L^p(M) = L^p(M^p(x)) = L^p(x)$, using $M = M^p(x)$ from Theorem 3.2.4(a). So the $p^d$ monomials in $x$ span $L$ over $L^p$, which has dimension $p^d$; they are independent and $\{x_1, \dots, x_d\}$ is a $p$-basis.

Conversely let $x_1, \dots, x_d$ be a $p$-basis of $L$ and put $E = k(x_1, \dots, x_d)$. Let $e = \operatorname{trdeg}_kE \le d$. By Theorem 3.2.4(c), $E$ has a $p$-basis $B_E$ with $e$ elements, and $E = E^p(B_E)$. Since $L = L^p(x) \subseteq L^p(E) = L^p(E^p(B_E)) = L^p(B_E)$, the $p^e$ monomials in $B_E$ span $L$ over $L^p$, so $p^d = [L : L^p] \le p^e$. Hence $e = d$: the $x_i$ are algebraically independent, $L/E$ is algebraic and, being finitely generated, finite. Let $E_s$ be the separable closure of $E$ in $L$. Then $L/E_s$ is purely inseparable and finite, so $L^{p^f} \subseteq E_s$ for some $f$. From $L = L^p(E)$ we get by induction $L = L^{p^j}(E)$ for every $j \ge 1$: if $L = L^{p^j}(E)$, applying $F_L$ gives $L^p = L^{p^{j+1}}(E^p) \subseteq L^{p^{j+1}}(E)$, so $L = L^p(E) \subseteq L^{p^{j+1}}(E)$. With $j = f$ this gives $L = L^{p^f}(E) \subseteq E_s$. So $L/E$ is separable and $x$ is a separating transcendence basis. Since $L$ has a $p$-basis with $d$ elements by Theorem 3.2.3, separating transcendence bases exist. $\square$

Proposition 3.2.5 recovers, over a perfect field, the classical fact that function fields are separably generated, and shows that the $p$-basis is then the familiar object. Over an imperfect field the two notions part ways, and the next lemma and theorem describe what survives.

**Lemma 3.2.6 (separable algebraic extensions).** Let $L/M$ be a separable algebraic extension of fields of characteristic $p$. Then $M$ and $L^p$ are linearly disjoint over $M^p$, $L = L^p(M)$, and every $p$-basis of $M$ is a $p$-basis of $L$. In particular $\operatorname{pdeg}L = \operatorname{pdeg}M$ and $L/M$ is separable in the sense of Definition 3.2.2.

Node: SG0V10030A · Lean: in parts, below

Lean: the linear disjointness, which is separability in the sense of Definition 3.2.2, is `Singularity.preservesPIndep_iff_isTranscendentalSeparable`, $L = L^p(M)$ is `Singularity.Algebra.pSubring_eq_top_of_isSeparable`, the claim on $p$-bases, finite or not, is `Singularity.IsPBasisSet.image_of_isSeparable`, and $\operatorname{pdeg}L = \operatorname{pdeg}M$ is `Singularity.pDegree_eq_of_isSeparable`.

*Proof.* Fix an algebraic closure $\Omega$ of $L$. Its Frobenius is an automorphism, and its inverse carries $M^p, M, L^p$ onto $M, M^{1/p}, L$. So it suffices to show that $M^{1/p}$ and $L$ are linearly disjoint over $M$, that is, that every family in $L$ linearly independent over $M$ stays independent over $M^{1/p}$. A finite family lies in a finite subextension, which is $M(\theta)$ for some $\theta$ by the primitive element theorem for separable extensions, so it suffices that $1, \theta, \dots, \theta^{r-1}$ stay independent over $M^{1/p}$, where $r = [M(\theta) : M]$. Let $g$ be the minimal polynomial of $\theta$ over $M$, and let $g_1 \in M^{1/p}[T]$ be the monic minimal polynomial of $\theta$ over $M^{1/p}$, a factor of $g$. The coefficients of $g_1$ are polynomials in roots of $g$, so they are separable over $M$; they also lie in $M^{1/p}$, so they are purely inseparable over $M$. An element that is both is a root of its minimal polynomial $T^{p^f} - c$ (Proposition 3.1.4(d)), which is separable only when $f = 0$, so it lies in $M$. Hence $g_1 \in M[T]$, so $g_1 = g$ and $[M^{1/p}(\theta) : M^{1/p}] = r$, as required.

For $\alpha \in L$ the element $\alpha$ is separable over $M(\alpha^p)$ and is the only root of $T^p - \alpha^p$, so $\alpha \in M(\alpha^p)$. Thus $L = L^p(M)$. If $B$ is a $p$-basis of $M$, then $L = L^p(M^p(B)) = L^p(B)$. The $p$-monomials in $B$ are linearly independent over $M^p$, so by linear disjointness they stay independent over $L^p$, and $B$ is a $p$-basis of $L$. $\square$

**Theorem 3.2.7 (Mac Lane criterion).** Let $K/k$ be an extension of fields of characteristic $p$. The following are equivalent:

(i) $K/k$ is separable;

(ii) the ring $K \otimes_kk^{1/p}$ is reduced;

(iii) some $p$-basis of $k$ is $p$-independent in $K$;

(iv) every $p$-basis of $k$ is $p$-independent in $K$.

If they hold, every $p$-basis of $k$ extends to a $p$-basis of $K$.

Node: SG0V10030B · Lean: in parts, below

Lean: conditions (i) and (ii) are equivalent for every extension, as `Singularity.isTranscendentalSeparable_iff_isReduced_tensorProduct`, with any field over $k$ whose $p$-th powers lie in $k$ and in which every element of $k$ is a $p$-th power in place of $k^{1/p}$ (one exists by `Singularity.exists_field_algebraMap_eq_pow`). Conditions (i), (iii) and (iv) are equivalent for every field $k$, as `Singularity.macLane_tfae_set`, and the last claim, for every $p$-basis of $k$, is `Singularity.exists_isPBasisSet_superset_image`.

*Proof.* Let $B$ be a $p$-basis of $k$. By Theorem 3.2.3 the $p$-monomials in $B$ form a basis of $k$ over $k^p$, and $B$ is $p$-independent in $K$ exactly when these monomials are linearly independent over $K^p$. By the remark after Definition 3.2.2, linear disjointness of $k$ and $K^p$ over $k^p$ holds if and only if one basis of $k$ over $k^p$ stays independent over $K^p$, if and only if every family independent over $k^p$ does. This gives (i) $\Rightarrow$ (iv) $\Rightarrow$ (iii) $\Rightarrow$ (i).

For (i) $\Leftrightarrow$ (ii), fix an algebraically closed field $\Omega \supseteq K$. The inverse of the Frobenius of $\Omega$ carries $k^p, k, K^p$ onto $k, k^{1/p}, K$, so (i) says that the multiplication map $\mu \colon K \otimes_kk^{1/p} \to \Omega$ is injective. Its image is the ring $K[k^{1/p}]$, which is a field because $k^{1/p}$ is algebraic over $k$. So if $\mu$ is injective, the tensor product is a field and in particular reduced. Conversely let $z = \sum_ix_i \otimes y_i$ be in the kernel of $\mu$. Since $y_i^p \in k$,
$$z^p = \sum_ix_i^p \otimes y_i^p = \Big(\sum_ix_i^py_i^p\Big) \otimes 1 = \mu(z)^p \otimes 1 = 0,$$
so $z$ is nilpotent, and if the tensor product is reduced, $z = 0$.

The last assertion follows from (iv) and Theorem 3.2.3(a). $\square$

Condition (iii) is the one used in computations: one $p$-basis of $k$ suffices, and one checks that it stays $p$-independent. Condition (ii) says that $K/k$ is separable exactly when the generic fibre of $\operatorname{Spec}K \to \operatorname{Spec}k$ stays reduced after the base change to $k^{1/p}$; Examples 3.2.9 and 3.3.9 show the failure of this in the geometric form.

### Worked examples

The twisted cusp $C_t \colon y^2 = x^3 + t$ over $\mathbb F_3(t)$ of Example 1.1.7 shows how the $p$-basis of the function field mixes the coordinate $x$ with the parameter $t$.

**Example 3.2.8 (the twisted cusp in characteristic 3).** Let $k = \mathbb F_3(t)$ and let $K$ be the function field of $C_t \colon y^2 = x^3 + t$, so $K = k(x, y)$ with $t = y^2 - x^3$. Hence $K = \mathbb F_3(x, y)$, and $x, y$ are algebraically independent over $\mathbb F_3$ since $\operatorname{trdeg}_{\mathbb F_3}K = \operatorname{trdeg}_{\mathbb F_3}k + \operatorname{trdeg}_kK = 2$.

*A $p$-basis.* By Theorem 3.2.4(a) applied over the perfect field $\mathbb F_3$, the set $\{x, y\}$ is a $p$-basis of $K$, $K^3 = \mathbb F_3(x^3, y^3)$, and the nine monomials $x^iy^j$, $0 \le i, j \le 2$, form a basis of $K$ over $K^3$. So $\operatorname{pdeg}K = 2 = \operatorname{trdeg}_kK + \operatorname{pdeg}k$, as Theorem 3.2.4(c) predicts.

*Separability.* In the basis $x^iy^j$ the element $t = y^2 - x^3 = 1 \cdot y^2 + (-x^3) \cdot 1$ has a nonzero coefficient on $y^2$, while every element of $K^3$ is a multiple of the basis vector $1$. So $t \notin K^3$, the $p$-basis $\{t\}$ of $k$ stays $p$-independent in $K$, and $K/k$ is separable by Theorem 3.2.7(iii).

*Extending $\{t\}$.* By Theorem 3.2.7, $\{t\}$ extends to a $p$-basis of $K$. The set $\{t, x\}$ is one: $y^2 = t + x^3 \in K^3(t, x)$, and $y = y^3/y^2$ with $y^3 \in K^3$, so $y \in K^3(t, x)$ and $K = K^3(x, y) = K^3(t, x)$. Two elements generating an extension of degree $9 = 3^2$ are $p$-independent by Step 2 of the proof of Theorem 3.2.3. The set $\{t, y\}$ is not a $p$-basis: $K^3(t, y) = K^3(y^2 - x^3, y) = K^3(y) = \mathbb F_3(x^3, y)$, which has degree $3$ over $K^3$ and does not contain $x$. So the choice of the complement matters: $x$ is a good complement to $t$ and $y$ is not, although both are coordinates on the plane. In Example 3.3.8 the same fact appears as the nonvanishing of the column $\partial_t$ of the Jacobian matrix.

The next example is a function field that is not separable over its ground field, although its defining polynomial is irreducible. It is the algebraic shadow of a curve that is regular and nowhere smooth.

**Example 3.2.9 (an inseparable function field).** Let $k = \mathbb F_2(t)$, $f = y^2 + x^2 + t \in k[x, y]$ and $z = x + y$, so $f = z^2 + t$. The polynomial $z^2 + t$ is irreducible in $k(x)[z]$, because $t$ is not a square in $k(x) = \mathbb F_2(t, x)$: by Theorem 3.2.4(a), $\{t, x\}$ is a $2$-basis of $\mathbb F_2(t, x)$, so $t \notin \mathbb F_2(t, x)^2$. Hence $f$ is irreducible in $k[x, y] = k[x, z]$ and $K = \operatorname{Frac}(k[x, y]/(f)) = k(x)(\sqrt t)$.

In $K$ we have $t = z^2 = (x + y)^2 \in K^2$. So the $p$-basis $\{t\}$ of $k$ is not $p$-independent in $K$, and $K/k$ is not separable by Theorem 3.2.7. In particular $K/k$ has no separating transcendence basis (Corollary 3.2.10). As a field, $K = \mathbb F_2(x, z)$ with $t = z^2$, so $\{x, z\}$ is a $2$-basis and $\operatorname{pdeg}K = 2 = \operatorname{trdeg}_kK + \operatorname{pdeg}k$: the degree count of Theorem 3.2.4(c) holds whether or not $K/k$ is separable. The ring $K \otimes_kk^{1/2}$ contains $z \otimes 1 + 1 \otimes \sqrt t$, whose square is $t \otimes 1 + 1 \otimes t = 0$; this is a nonzero nilpotent, in accordance with Theorem 3.2.7(ii).

A subfield that contains a $p$-basis of $K$ need not be separably placed. Let $M = \mathbb F_p(t)^{\mathrm{perf}}$, $K = M(s)$ with $s$ transcendental, and $K_0 = \mathbb F_p(s, t) \subseteq K$. By Theorem 3.2.4(a), $\{s\}$ is a $p$-basis of $K$, and $s \in K_0$. But $t = (t^{1/p})^p \in K^p$, so the $p$-basis $\{s, t\}$ of $K_0$ is not $p$-independent in $K$, and $K/K_0$ is not separable.

### Separable generation and thickenings

**Corollary 3.2.10 (separably generated extensions are separable).** Let $K/k$ be an extension of fields of characteristic $p$, and let $X \subseteq K$ be algebraically independent over $k$ with $K/k(X)$ separable algebraic. Then $K/k$ is separable.

Node: SG0V10030C · Lean: `Singularity.preservesPIndep_of_algebraicIndependent`

Lean: separability is that of Definition 3.2.2. In the sense of Mathlib the corollary is `Singularity.isTranscendentalSeparable_of_algebraicIndependent`, and for a separably generated extension `Singularity.isTranscendentalSeparable_of_isSeparablyGenerated`.

*Proof.* Let $B$ be a $p$-basis of $k$. By Theorem 3.2.4(a), applied to each finite subset of $X$ (a $p$-dependence involves finitely many elements), $B \cup X$ is $p$-independent in $k(X)$, and it spans $k(X)$ over $k(X)^p$ because every element of $k(X)$ lies in $k(X')$ for a finite $X' \subseteq X$. So $B \cup X$ is a $p$-basis of $k(X)$. By Lemma 3.2.6 it is a $p$-basis of $K$, so $B$ is $p$-independent in $K$, and Theorem 3.2.7 applies. $\square$

For finitely generated extensions the converse holds: a finitely generated separable extension has a separating transcendence basis [Mat, Section 26], [Mac39]. We do not use it.

The last result of the section is a lifting property. It says that a field is determined, up to unique isomorphism, by its $p$-basis on any infinitesimal thickening of characteristic $p$. It drives the construction of the Taylor map in Section 3.3 and of coefficient fields in Section 3.5.

**Lemma 3.2.11 (lifting along thickenings).** Let $K$ be a field of characteristic $p$ with $p$-basis $B$. Let $A$ be a ring of characteristic $p$ and $I \subseteq A$ an ideal with $i^p = 0$ for all $i \in I$. Let $\varphi_0 \colon K \to A/I$ be a ring homomorphism and $\beta \colon B \to A$ a map with $\beta(b) + I = \varphi_0(b)$ for all $b$. Then there is a unique ring homomorphism $\varphi \colon K \to A$ with $\varphi(x) + I = \varphi_0(x)$ for all $x \in K$ and $\varphi(b) = \beta(b)$ for all $b \in B$.

Node: SG0V10030D · Lean: `Singularity.IsPBasisSet.existsUnique_lift`

Lean: for a $p$-basis of any cardinality, and for any surjection $A \to A'$ whose kernel has $a^p = 0$ for all its elements, in place of $A \to A/I$. The form for a finite $p$-basis is `Singularity.IsRingPBasis.existsUnique_lift`.

*Proof.* By Theorem 3.2.3 every $f \in K$ has a unique expansion $f = \sum_\alpha f_\alpha^pb^\alpha$ over exponents $\alpha$ with $0 \le \alpha_b < p$, with $f_\alpha \in K$ almost all zero; the $f_\alpha$ are unique because $F_K$ is injective. For $x, y \in A$ with $x - y \in I$ we have $x^p = y^p$, since $(y + i)^p = y^p + i^p$ in characteristic $p$.

*Uniqueness.* Let $\varphi$ be a lift with $\varphi(b) = \beta(b)$, and let $\tilde f_\alpha \in A$ be any element mapping to $\varphi_0(f_\alpha)$. Then $\varphi(f_\alpha) - \tilde f_\alpha \in I$, so $\varphi(f_\alpha)^p = \tilde f_\alpha^p$ and
$$\varphi(f) = \sum_\alpha\tilde f_\alpha^p\,\beta^\alpha,\qquad \beta^\alpha = \prod_b\beta(b)^{\alpha_b}.$$
So $\varphi$ is determined.

*Existence.* Define $\varphi(f)$ by this formula. It does not depend on the lifts $\tilde f_\alpha$, by the remark above. The expansion of $f + g$ has coefficients $f_\alpha + g_\alpha$, and $\tilde f_\alpha + \tilde g_\alpha$ lifts $\varphi_0(f_\alpha + g_\alpha)$, so $\varphi$ is additive. Reducing modulo $I$ gives $\sum_\alpha\varphi_0(f_\alpha)^p\varphi_0(b)^\alpha = \varphi_0(f)$, so $\varphi$ lifts $\varphi_0$; and $\varphi(1) = 1$, $\varphi(b) = \beta(b)$. For multiplicativity let $g = \sum_\gamma g_\gamma^pb^\gamma$. For each pair $(\alpha, \gamma)$ write $\alpha + \gamma = p\varepsilon + \sigma$ with $0 \le \sigma_b < p$ and $\varepsilon_b \in \{0, 1\}$. Then $b^{\alpha + \gamma} = (b^\varepsilon)^pb^\sigma$ and
$$fg = \sum_\sigma\Big(\sum_{\alpha + \gamma = p\varepsilon + \sigma}f_\alpha g_\gamma b^\varepsilon\Big)^pb^\sigma,$$
so $(fg)_\sigma = \sum f_\alpha g_\gamma b^\varepsilon$, with the sum over pairs with residue $\sigma$. The element $\sum\tilde f_\alpha\tilde g_\gamma\beta^\varepsilon$ lifts $\varphi_0((fg)_\sigma)$, so
$$\varphi(fg) = \sum_\sigma\Big(\sum\tilde f_\alpha\tilde g_\gamma\beta^\varepsilon\Big)^p\beta^\sigma = \sum_{\alpha,\gamma}\tilde f_\alpha^p\tilde g_\gamma^p\beta^{p\varepsilon + \sigma} = \varphi(f)\varphi(g). \qquad\square$$

Both hypotheses are needed. Without prescribed values on $B$ uniqueness fails: for $K = \mathbb F_p(t)$, $A = K[\epsilon]/(\epsilon^2)$ and $I = (\epsilon)$, the maps $f \mapsto f + c\,\partial_tf\,\epsilon$ for $c \in K$ are pairwise different ring maps lifting the identity (this is the first order part of Example 3.3.10). Without characteristic $p$ on $A$ existence fails: $\mathbb F_p$ has the empty $p$-basis, and the identity $\mathbb F_p \to \mathbb Z/p\mathbb Z = (\mathbb Z/p^2\mathbb Z)/(p)$ does not lift to a ring map $\mathbb F_p \to \mathbb Z/p^2\mathbb Z$, since $p \cdot 1 \ne 0$ in $\mathbb Z/p^2\mathbb Z$.
