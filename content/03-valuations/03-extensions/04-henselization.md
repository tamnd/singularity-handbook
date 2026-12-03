---
title: The henselization
nodes: []
sources: [ZS2, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The henselization

The defect of Section 3.2 is defined for a henselian field. For a valued field $(K, v)$ that is not henselian, one passes to the henselization $K^h$, and the defect of a finite extension is the defect of the extension of henselizations. Volume 5, Lemma 1.3.3 uses $K^h$ in this way. Two facts about $K^h$ make this work: $K^h/K$ is immediate, so it changes neither the value group nor the residue field, and $K^h$ is henselian, so each algebraic extension of $K^h$ has exactly one extension of the valuation. In this section we construct $K^h$ as a decomposition field inside a separable closure of $K$, and we prove both facts with no gaps. We also prove that the valuation ring of a field is henselian in the sense of Definition 3.1.3 if it satisfies Hensel's lemma. The method is the decomposition theory of Hilbert for valuations [ZS2, Chapter VI, Section 12].

In this section $v$ is a valuation of a field $K$, and $\mathcal{O}_v$, $\mathfrak{m}_v$, $\Gamma_v$ and $Kv$ are its valuation ring, maximal ideal, value group and residue field. Let $L/K$ be an algebraic extension. An *extension* of $v$ to $L$ is a valuation $w$ of $L$ with $\mathcal{O}_w \cap K = \mathcal{O}_v$. As in Section 3.1 we identify two extensions with the same valuation ring (Theorem 1.1.7), and then $\mathcal{O}_w \cap K = \mathcal{O}_v$ says that $w$ restricted to $K$ is equivalent to $v$. We write $B$ for the integral closure of $\mathcal{O}_v$ in $L$, and $\mathfrak{M}_w = \mathfrak{m}_w \cap B$ for the *center* of $w$ on $B$.

### Centers on the integral closure

**Lemma 3.4.1 (centers).** Let $L/K$ be algebraic and let $w$ be an extension of $v$ to $L$.

1. $B \subseteq \mathcal{O}_w$, and $B \cap K = \mathcal{O}_v$.
2. $\mathfrak{M}_w$ is a maximal ideal of $B$.
3. $\mathcal{O}_w = B_{\mathfrak{M}_w}$. In particular, if $w'$ is another extension with $\mathfrak{M}_{w'} = \mathfrak{M}_w$, then $w' = w$.

Lean: `Singularity.exists_isIntegral_mul_eq_one`, `Singularity.exists_isIntegral_mul_eq_one_of_mem` (the elements $u$ and $u\beta$ of the proof of part 3)

*Proof.* Part 1. Let $V$ be a valuation ring of a field $E$, and let $x \in E$ be integral over a subring $A \subseteq V$, with $x^n + a_{n-1}x^{n-1} + \dots + a_0 = 0$ and $a_i \in A$. If $x \notin V$, then $x^{-1} \in \mathfrak{m}_V$, and division by $x^n$ gives $1 = -(a_{n-1}x^{-1} + \dots + a_0x^{-n}) \in \mathfrak{m}_V$. This is false. So $x \in V$. With $V = \mathcal{O}_w$ and $A = \mathcal{O}_v$ this gives $B \subseteq \mathcal{O}_w$. With $V = \mathcal{O}_v$ it gives $B \cap K = \mathcal{O}_v$.

Part 2. The ideal $\mathfrak{M}_w$ is prime, and $\mathfrak{M}_w \cap \mathcal{O}_v = \mathfrak{m}_w \cap \mathcal{O}_v = \mathfrak{m}_v$. So $B/\mathfrak{M}_w$ is a domain that is integral over the field $\mathcal{O}_v/\mathfrak{m}_v = Kv$. A domain $R$ that is integral over a field is a field: for $b \in R$ with $b \ne 0$, take an equation $b^n + c_{n-1}b^{n-1} + \dots + c_0 = 0$ of least degree. Then $c_0 \ne 0$, because $R$ is a domain, and $b \cdot (b^{n-1} + \dots + c_1) = -c_0$ shows that $b$ is a unit. So $\mathfrak{M}_w$ is maximal.

Part 3. An element of $B \setminus \mathfrak{M}_w$ has value 0, so it is a unit of $\mathcal{O}_w$. Thus $B_{\mathfrak{M}_w} \subseteq \mathcal{O}_w$. Conversely, let $\beta \in \mathcal{O}_w$ with $\beta \ne 0$. Take the minimal polynomial of $\beta$ over $K$ and divide it by a coefficient of least value. The result is a polynomial $h = \sum_{i=0}^m b_iX^i$ with $b_i \in \mathcal{O}_v$, $\min_i v(b_i) = 0$ and $h(\beta) = 0$. Let $j$ be the largest index with $v(b_j) = 0$, and let
$$u = \sum_{i=j}^m b_i\beta^{i-j}.$$
The equation $h(\beta) = 0$ gives $u = -\sum_{i<j} b_i\beta^{i-j}$. So $u$ and $u\beta$ lie in $\mathcal{O}_v[\beta]$ and in $\mathcal{O}_v[\beta^{-1}]$, because $i - j + 1 \le 0$ for $i < j$. Each valuation ring $U$ of $L$ with $\mathcal{O}_v \subseteq U$ contains $\beta$ or $\beta^{-1}$, so it contains $u$ and $u\beta$. By Corollary 1.3.4, $u$ and $u\beta$ lie in $B$. In the first formula for $u$ the term $b_j$ has value 0, and the terms with $i > j$ have positive value, because $v(b_i) > 0$ and $w(\beta) \ge 0$. By Lemma 1.1.3, $w(u) = 0$. So $u \notin \mathfrak{M}_w$, and $\beta = u\beta/u \in B_{\mathfrak{M}_w}$. For the last claim, $\mathcal{O}_{w'} = B_{\mathfrak{M}_{w'}} = B_{\mathfrak{M}_w} = \mathcal{O}_w$. $\square$

**Corollary 3.4.2 (separation).** Let $L/K$ be algebraic and let $w \ne w'$ be extensions of $v$ to $L$. Then there is $b \in B$ with $w(b - 1) > 0$ and $w'(b) > 0$.

Lean: `Singularity.exists_isIntegral_sub_one_of_ne`

*Proof.* By Lemma 3.4.1, $\mathfrak{M}_w$ and $\mathfrak{M}_{w'}$ are distinct maximal ideals of $B$. So $\mathfrak{M}_w + \mathfrak{M}_{w'} = B$, and $1 = a + b$ with $a \in \mathfrak{M}_w$ and $b \in \mathfrak{M}_{w'}$. Then $w'(b) > 0$ and $w(b - 1) = w(-a) > 0$. $\square$

### Conjugate extensions

Let $L/K$ be a Galois extension, of finite or infinite degree, with group $G$. For $\sigma \in G$ and an extension $w$ of $v$ to $L$, let $\sigma w$ be the valuation $x \mapsto w(\sigma^{-1}x)$. Its valuation ring is $\sigma(\mathcal{O}_w)$, and $\sigma(\mathcal{O}_w) \cap K = \sigma(\mathcal{O}_w \cap K) = \mathcal{O}_v$, because $\sigma$ fixes $K$. So $\sigma w$ is again an extension of $v$. Note that $w(\sigma x) = (\sigma^{-1}w)(x)$.

**Definition 3.4.3 (decomposition group).** The *decomposition group* of $w$ is $D(w) = \{\sigma \in G : \sigma(\mathcal{O}_w) = \mathcal{O}_w\}$. The *decomposition field* $L^Z$ of $w$ is the fixed field of $D(w)$, with the valuation $w_Z$, the restriction of $w$ to $L^Z$.

Lean: `ValuationSubring.decompositionSubgroup` (Mathlib)

The set $D(w)$ is a subgroup of $G$, and $D(\tau w) = \tau D(w)\tau^{-1}$ for $\tau \in G$.

**Theorem 3.4.4 (conjugation).** Let $L/K$ be a Galois extension with group $G$, and let $w$ and $w'$ be extensions of $v$ to $L$. Then $w' = \sigma w$ for some $\sigma \in G$.

Lean: `Singularity.exists_mem_smul_eq_of_comap_fixedField_eq` (finite degree, for the fixed field of each subgroup of $G$), `Singularity.exists_algEquiv_apply_mem_iff_of_comap_eq` (each degree)

*Proof.* First let $L/K$ be finite. Assume that $w' \ne \sigma w$ for each $\sigma \in G$. For each $\sigma$, Corollary 3.4.2 for the pair $w'$, $\sigma w$ gives $b_\sigma \in B$ with $w'(b_\sigma - 1) > 0$ and $(\sigma w)(b_\sigma) > 0$. Let $y = 1 - \prod_{\sigma \in G} b_\sigma$. Each $b_\sigma$ is congruent to 1 modulo $\mathfrak{M}_{w'}$, so $y \in \mathfrak{M}_{w'}$. For each $\tau \in G$ the factor $b_\tau$ lies in $\mathfrak{M}_{\tau w}$, and the other factors lie in $B$, so $y \equiv 1$ modulo $\mathfrak{M}_{\tau w}$ and $(\tau w)(y) = 0$. Let $N = \prod_{\tau \in G} \tau(y)$. It is fixed by $G$, so $N \in K$. The ring $B$ is stable under $G$, so each factor lies in $B$, and the factor $y$ lies in $\mathfrak{M}_{w'}$. So $w'(N) > 0$. On the other hand $w(\tau(y)) = (\tau^{-1}w)(y) = 0$ for each $\tau$, so $w(N) = 0$. But $w$ and $w'$ have the same valuation ring $\mathcal{O}_v$ on $K$, so $w(N) > 0$ if and only if $w'(N) > 0$. This is a contradiction.

Now let $L/K$ be infinite. We use the Krull topology on $G$: a basis of open sets is the cosets $\sigma\operatorname{Gal}(L/M)$ for $\sigma \in G$ and finite extensions $M/K$ inside $L$. The group $G$ is compact: the map $\sigma \mapsto (\sigma|_M)_M$ identifies $G$ with a closed subset of the product of the finite discrete groups $\operatorname{Gal}(M/K)$, over the finite Galois extensions $M$ inside $L$, and the product is compact by the theorem of Tychonoff. For a finite Galois extension $M/K$ inside $L$ let
$$C_M = \{\sigma \in G : \sigma(\mathcal{O}_w \cap M) = \mathcal{O}_{w'} \cap M\}.$$
The set $C_M$ is not empty. Indeed, the restrictions of $w$ and $w'$ to $M$ are extensions of $v$, so the finite case gives $\rho \in \operatorname{Gal}(M/K)$ with $\rho(\mathcal{O}_w \cap M) = \mathcal{O}_{w'} \cap M$, and $\rho$ is the restriction of an element of $G$, because $L/K$ is normal. The condition on $\sigma$ depends only on $\sigma|_M$, so $C_M$ is a union of cosets of the open subgroup $\operatorname{Gal}(L/M)$. Its complement is also such a union, so $C_M$ is closed. If $M \subseteq M'$, then $C_{M'} \subseteq C_M$. So a finite intersection $C_{M_1} \cap \dots \cap C_{M_r}$ contains $C_{M_1 \cdots M_r}$, which is not empty. By compactness there is $\sigma$ in all the sets $C_M$. Each $x \in L$ lies in a finite Galois extension $M$ of $K$ inside $L$, so $x \in \sigma(\mathcal{O}_w)$ if and only if $x \in \mathcal{O}_{w'}$. Thus $\sigma(\mathcal{O}_w) = \mathcal{O}_{w'}$, that is, $\sigma w = w'$. $\square$

**Proposition 3.4.5 (restriction).** Let $L/K$ be Galois, let $M \subseteq L$ be an intermediate field with $M/K$ Galois, and let $w$ be an extension of $v$ to $L$ with restriction $w_M$ to $M$. Then the restriction $\sigma \mapsto \sigma|_M$ maps $D(w)$ onto $D(w_M) \subseteq \operatorname{Gal}(M/K)$. In particular, $L^Z \cap M = M^Z$, where $M^Z$ is the decomposition field of $w_M$.

Lean: `Singularity.exists_mem_decompositionSubgroup_algebraMap_eq`, `Singularity.algebraMap_mem_fixedField_decompositionSubgroup_iff`

*Proof.* Let $\delta \in D(w)$. Then $\delta(M) = M$, and $\delta(\mathcal{O}_w \cap M) = \mathcal{O}_w \cap M$, so $\delta|_M \in D(w_M)$. Conversely let $\sigma \in D(w_M)$. Since $L/K$ is normal, $\sigma$ is the restriction of some $\rho \in G$. Then $\rho(\mathcal{O}_w) \cap M = \rho(\mathcal{O}_w \cap M) = \sigma(\mathcal{O}_w \cap M) = \mathcal{O}_w \cap M$. So $\rho w$ and $w$ are two extensions of $w_M$ to $L$. The extension $L/M$ is Galois, so Theorem 3.4.4 gives $\tau \in \operatorname{Gal}(L/M)$ with $\tau\rho w = w$. Then $\tau\rho \in D(w)$, and $(\tau\rho)|_M = \sigma$, because $\tau$ fixes $M$. For the last claim, let $x \in M$. Then $x \in L^Z$ if and only if $\delta|_M(x) = x$ for each $\delta \in D(w)$, and by the first claim this holds if and only if $\sigma(x) = x$ for each $\sigma \in D(w_M)$. $\square$

### The decomposition field of a finite Galois extension

In this subsection $L/K$ is a finite Galois extension with group $G$, $w$ is an extension of $v$ to $L$, $D = D(w)$ and $Z = L^Z$.

**Lemma 3.4.6.** There is $z \in B \cap Z$ with $w(z - 1) > 0$ and $w(\sigma z) > 0$ for each $\sigma \in G \setminus D$.

Lean: `Singularity.exists_mem_fixedField_decompositionSubgroup`

*Proof.* For each $\tau \in G \setminus D$ we have $\tau w \ne w$, and Corollary 3.4.2 gives $b_\tau \in B$ with $w(b_\tau - 1) > 0$ and $(\tau w)(b_\tau) > 0$. Let $b = \prod_{\tau \notin D} b_\tau$. Each factor is congruent to 1 modulo $\mathfrak{M}_w$, so $w(b - 1) > 0$. For $\tau \notin D$ one factor lies in $\mathfrak{M}_{\tau w}$ and the others lie in $B$, so $(\tau w)(b) > 0$. Let $z = \prod_{\delta \in D} \delta(b)$. Then $z \in B$, and $z$ is fixed by $D$, so $z \in Z$. For $\delta \in D$ we have $w(\delta(b) - 1) = (\delta^{-1}w)(b - 1) = w(b - 1) > 0$, so $w(z - 1) > 0$. Let $\sigma \in G \setminus D$. Then $\sigma\delta \notin D$ for each $\delta \in D$, so $(\sigma\delta)^{-1} \notin D$, and $w(\sigma\delta(b)) = ((\sigma\delta)^{-1}w)(b) > 0$. Thus $w(\sigma z) = \sum_{\delta \in D} w(\sigma\delta(b)) > 0$. $\square$

For a finite set $R$ of elements of $L$ and $t \ge 0$, let $e_t(R) = \sum_U \prod_{r \in U} r$, the sum over the subsets $U \subseteq R$ with $t$ elements. If $P = \prod_{r \in R}(X - r)$, then the coefficient of $X^{|R| - t}$ in $P$ is $(-1)^te_t(R)$.

**Lemma 3.4.7 (dominant term).** Let $w$ be a valuation of $L$, let $R \subseteq L$ be finite, and let $T \subseteq R$ have $t$ elements, such that $w(r) < w(r')$ for each $r \in T$ and each $r' \in R \setminus T$. Then $w(e_t(R)) = \sum_{r \in T} w(r)$.

Lean: `Singularity.valuation_sum_powersetCard_prod_eq`

*Proof.* If $T = R$, then $e_t(R) = \prod_{r \in T} r$. Otherwise the elements of $T$ have finite values. Let $U \ne T$ be a subset of $R$ with $t$ elements. Then $U \setminus T$ and $T \setminus U$ have the same number $m \ge 1$ of elements. Each element of $U \setminus T$ has a larger value than each element of $T \setminus U$, so
$$\sum_{r \in U} w(r) = \sum_{r \in U \cap T} w(r) + \sum_{r \in U \setminus T} w(r) > \sum_{r \in U \cap T} w(r) + \sum_{r \in T \setminus U} w(r) = \sum_{r \in T} w(r).$$
So the term for $T$ has a smaller value than each other term of $e_t(R)$, and Lemma 1.1.3 gives the claim. $\square$

**Theorem 3.4.8 (the decomposition field).** Let $L/K$ be a finite Galois extension, let $w$ be an extension of $v$ to $L$, and let $Z$ be its decomposition field.

1. $w$ is the only extension of $w_Z$ to $L$.
2. For each $y \in Z$ with $w(y) \ge 0$ there is $c \in \mathcal{O}_v$ with $w(y - c) > 0$. So $Zw_Z = Kv$.
3. For each $y \in Z^\times$ there is $c \in K^\times$ with $w(y) = v(c)$. So $\Gamma_{w_Z} = \Gamma_v$.

So $Z/K$ is immediate.

Lean: `Singularity.eq_of_comap_decompositionField_eq` (part 1), `Singularity.exists_valuation_sub_lt_one_of_mem_decompositionField` (part 2), `Singularity.exists_valuation_algebraMap_eq_of_mem_decompositionField` (part 3)

*Proof.* Part 1. The extension $L/Z$ is Galois with group $D$. Let $w'$ be an extension of $w_Z$ to $L$. Theorem 3.4.4 for $L/Z$ gives $\delta \in D$ with $w' = \delta w = w$.

For parts 2 and 3 we use the trace. Choose a set $S \subseteq G$ of representatives of the left cosets $\sigma D$, with $1 \in S$. The $K$-embeddings of $Z$ into $L$ are the maps $\sigma|_Z$ for $\sigma \in S$, and they are distinct, because $\sigma|_Z = \sigma'|_Z$ if and only if $\sigma^{-1}\sigma' \in \operatorname{Gal}(L/Z) = D$. So $\operatorname{Tr}_{Z/K}(x) = \sum_{\sigma \in S}\sigma(x)$ for $x \in Z$. Let $z$ be the element of Lemma 3.4.6.

Part 2. Let $B_Z = B \cap Z$, the integral closure of $\mathcal{O}_v$ in $Z$. By Lemma 3.4.1 for $Z/K$, $y = b_1/b_2$ with $b_1, b_2 \in B_Z$ and $w(b_2) = 0$. Let $c_i = \operatorname{Tr}_{Z/K}(zb_i)$ for $i = 1, 2$. Then $c_i \in K$, and $c_i$ is a sum of elements of $B$, so $c_i \in B \cap K = \mathcal{O}_v$. We have
$$c_i - zb_i = \sum_{\sigma \in S \setminus \{1\}} \sigma(z)\sigma(b_i),$$
and each term has value $w(\sigma z) + w(\sigma b_i) > 0$, because $\sigma \notin D$ and $\sigma b_i \in B \subseteq \mathcal{O}_w$. Also $w(zb_i - b_i) = w(z - 1) + w(b_i) > 0$. So $w(c_i - b_i) > 0$. In particular $w(c_2) = w(b_2) = 0$, so $c_2$ is a unit of $\mathcal{O}_v$. Let $c = c_1/c_2 \in \mathcal{O}_v$. Then
$$y - c = \frac{b_1c_2 - c_1b_2}{b_2c_2} = \frac{b_1(c_2 - b_2) - b_2(c_1 - b_1)}{b_2c_2}.$$
The numerator has positive value and the denominator has value 0, so $w(y - c) > 0$.

Part 3. Let $y \in Z^\times$. Since $w(z - 1) > 0$, we have $w(z) = 0$, and $z \ne 0$. For $\sigma \notin D$ and $k \ge 0$,
$$w(\sigma(yz^k)) - w(yz^k) = w(\sigma y) - w(y) + k\,w(\sigma z).$$
Since $w(\sigma z) > 0$, this is strictly increasing in $k$, so it is 0 for at most one $k$. As $G$ is finite, there is $k \ge 0$ such that $y' = yz^k$ satisfies $w(\sigma y') \ne w(y')$ for each $\sigma \notin D$. Also $y' \in Z$ and $w(y') = w(y)$. Let $P$ be the minimal polynomial of $y'$ over $K$, and let $R$ be its set of roots. Then $R = \{\sigma y' : \sigma \in G\}$, and $\sigma y' = y'$ for $\sigma \in D$. So each $r \in R$ with $r \ne y'$ is $\sigma y'$ with $\sigma \notin D$, and $w(r) \ne w(y')$. Let $T = \{r \in R : w(r) < w(y')\}$, with $t$ elements, and let $T' = T \cup \{y'\}$. The elements of $R \setminus T'$ have values larger than $w(y')$. So Lemma 3.4.7 applies to $T$ and to $T'$, and gives
$$w(e_{t+1}(R)) = \sum_{r \in T} w(r) + w(y') = w(e_t(R)) + w(y').$$
In particular $e_t(R) \ne 0$. The elements $e_t(R)$ and $e_{t+1}(R)$ are coefficients of $P$ up to sign, so they lie in $K$. Then $c = e_{t+1}(R)/e_t(R) \in K^\times$ has $v(c) = w(y') = w(y)$. $\square$

The degree $[L : Z]$ is $|D|$. One can show that $|D| = e f d$, where $e$ and $f$ are the ramification index and the residue degree of $w$ over $w_Z$, and $d$ is a power of the characteristic exponent of $Kv$, the defect. We do not prove this formula here.

### The henselization

Fix a separable closure $K^{\mathrm{sep}}$ of $K$ and an extension $w$ of $v$ to $K^{\mathrm{sep}}$. It exists by Corollary 1.3.5. Let $G = \operatorname{Gal}(K^{\mathrm{sep}}/K)$ and $D = D(w)$.

**Definition 3.4.9 (henselization).** The *henselization* of $(K, v)$ is the decomposition field $K^h = (K^{\mathrm{sep}})^D$ of $w$, with the valuation $v^h$, the restriction of $w$ to $K^h$.

Lean: `Singularity.henselizationOver` (inside a field $\Omega$ with an extension of $v$, as the decomposition field in the separable closure of $K$ in $\Omega$)

Another choice of $w$ is $\tau w$ for some $\tau \in G$, by Theorem 3.4.4, and $D(\tau w) = \tau D\tau^{-1}$ has the fixed field $\tau(K^h)$. So $(K^h, v^h)$ does not depend on the choice up to a $K$-isomorphism of valued fields.

The next lemma reduces the uniqueness in Definition 3.1.3 to finite Galois extensions. Let $q$ be the characteristic exponent of $K$: $q = \operatorname{char} K$ if this is positive, and $q = 1$ otherwise.

**Lemma 3.4.10.** Assume that $v$ has exactly one extension to each finite Galois extension of $K$. Then $(K, v)$ is henselian.

Lean: `Singularity.pow_mem_valuationSubring_iff` (the step from $x$ to $x^{q^n}$)

*Proof.* By Corollary 1.3.5, $v$ has an extension to each algebraic extension. Let $E/K$ be finite separable, and let $N$ be a normal closure of $E/K$. Two extensions of $v$ to $E$ extend to $N$ by Corollary 1.3.5. These are equal, because $N/K$ is finite Galois, so their restrictions to $E$ are equal. Now let $E/K$ be algebraic, and let $u_1, u_2$ be extensions of $v$ to $E$. Let $x \in E$. There is $n \ge 0$ such that $x^{q^n}$ is separable over $K$: the minimal polynomial of $x$ is $g(X^{q^n})$ for a separable polynomial $g$. The restrictions of $u_1$ and $u_2$ to the finite separable extension $K(x^{q^n})$ are equal. Since $u_i(x^{q^n}) = q^n u_i(x)$, we have $x \in \mathcal{O}_{u_i}$ if and only if $x^{q^n} \in \mathcal{O}_{u_i}$. So $x \in \mathcal{O}_{u_1}$ if and only if $x \in \mathcal{O}_{u_2}$. Thus $\mathcal{O}_{u_1} = \mathcal{O}_{u_2}$. $\square$

**Theorem 3.4.11 (the henselization).**

1. Let $L \subseteq K^{\mathrm{sep}}$ be a finite Galois extension of $K$. Then $L \cap K^h$ is the decomposition field of the restriction of $w$ to $L$.
2. $K^h/K$ is immediate: $\Gamma_{v^h} = \Gamma_v$ and $K^hv^h = Kv$. More precisely, for each $x \in K^h$ there is $c \in K$ with $w(x) = v(c)$, and if $w(x) \ge 0$ there is $c \in \mathcal{O}_v$ with $w(x - c) > 0$.
3. $(K^h, v^h)$ is henselian.

Lean: `Singularity.mem_henselizationOver_iff`, `Singularity.henselizationOver_inf_eq` (part 1), `Singularity.exists_valuation_algebraMap_eq_of_mem_henselizationOver`, `Singularity.exists_valuation_sub_lt_one_of_mem_henselizationOver` (part 2), `Singularity.henselianLocalRing_henselizationOver` (part 3 in the form of Hensel's lemma; with Theorem 3.4.12 it gives part 3)

*Proof.* Part 1 is Proposition 3.4.5 for $K^{\mathrm{sep}}/K$ and $M = L$.

Part 2. Let $x \in K^h$. Let $L$ be the normal closure of $K(x)$ inside $K^{\mathrm{sep}}$. It is finite Galois over $K$, and $x \in L \cap K^h$. By part 1, $x$ lies in the decomposition field of $w$ restricted to $L$, and Theorem 3.4.8 gives the two claims.

Part 3. We use Lemma 3.4.10 for $(K^h, v^h)$. The field $K^{\mathrm{sep}}$ is a separable closure of $K^h$, so each finite Galois extension of $K^h$ is $K^h$-isomorphic to a subfield $E$ of $K^{\mathrm{sep}}$. Each extension of $v^h$ to $E$ extends to $K^{\mathrm{sep}}$ by Corollary 1.3.5. So it suffices to show that $w$ is the only extension of $v^h$ to $K^{\mathrm{sep}}$. Let $w'$ be such an extension. Theorem 3.4.4 for the Galois extension $K^{\mathrm{sep}}/K^h$ gives $\tau \in \operatorname{Gal}(K^{\mathrm{sep}}/K^h)$ with $w' = \tau w$. Let $L \subseteq K^{\mathrm{sep}}$ be a finite Galois extension of $K$, and let $D_L$ be the decomposition group of $w$ restricted to $L$. The automorphism $\tau|_L$ fixes $L \cap K^h$, which is the fixed field of $D_L$ by part 1. By the Galois theory of $L/K$, $\tau|_L \in D_L$. So $\tau(\mathcal{O}_w \cap L) = \mathcal{O}_w \cap L$ for each $L$. The field $K^{\mathrm{sep}}$ is the union of these $L$, so $\tau(\mathcal{O}_w) = \mathcal{O}_w$, and $w' = w$. $\square$

The henselization has a universal property: for each henselian valued field $(E, u)$ that is an extension of $(K, v)$, there is exactly one $K$-embedding of $(K^h, v^h)$ into $(E, u)$ [Kuh-book]. In Lean the minimality is `Singularity.henselizationOver_le`: inside $\Omega$, the field $K^h$ lies in each intermediate field whose valuation ring satisfies Hensel's lemma.

### Hensel's lemma gives a unique extension

We say that $\mathcal{O}_v$ *satisfies Hensel's lemma* if each monic polynomial $f \in \mathcal{O}_v[X]$ whose reduction $\bar{f} \in Kv[X]$ has a simple root $\alpha \in Kv$ has a root $a \in \mathcal{O}_v$ with residue $\alpha$. This is the property `HenselianLocalRing` of Mathlib for $\mathcal{O}_v$. For a complete local ring it is Lemma 4.4.3 of Volume 1.

**Theorem 3.4.12.** If $\mathcal{O}_v$ satisfies Hensel's lemma, then $(K, v)$ is henselian: $v$ has exactly one extension to each algebraic extension of $K$.

Lean: `Singularity.decompositionSubgroup_eq_top_of_henselian` (Step 1), `Singularity.valuationSubring_eq_of_henselian` (finite Galois extensions), `Singularity.eq_comap_of_henselianLocalRing`, `Singularity.existsUnique_comap_eq_of_henselianLocalRing` (each algebraic extension inside a field $\Omega$)

*Proof.* Step 1. Let $L/K$ be finite Galois with group $G$, let $w$ be an extension of $v$ to $L$, and let $D = D(w)$. We show that $D = G$. Assume that $D \ne G$, and let $z$ be the element of Lemma 3.4.6. Let $P$ be the minimal polynomial of $z$ over $K$. Its coefficients are, up to sign, sums of products of the conjugates $\sigma z$, which lie in $B$. So the coefficients lie in $B \cap K = \mathcal{O}_v$. The roots of $P$ are the elements $\sigma z$, and $\sigma z = z$ for $\sigma \in D$. So each root $r \ne z$ is $\sigma z$ with $\sigma \notin D$, and $w(r) > 0$. Since $w(z) = 0$, each factor of $P'(z) = \prod_{r \ne z}(z - r)$ has value 0, and $P'(z)$ is a unit of $\mathcal{O}_w$. Now reduce modulo $\mathfrak{m}_w$. The residue of $z$ is 1, because $w(z - 1) > 0$. So $\bar{P}(1)$ is the residue of $P(z) = 0$, and $\bar{P}'(1)$ is the residue of $P'(z)$, which is not 0. Thus 1 is a simple root of $\bar{P}$. By Hensel's lemma, $P$ has a root in $\mathcal{O}_v$. The polynomial $P$ is irreducible over $K$, so it has degree 1, and $z \in K$. Then $\sigma z = z$ for each $\sigma \in G$. For $\sigma \notin D$ this gives $w(\sigma z) = w(z) = 0$, against $w(\sigma z) > 0$. So $D = G$.

Step 2. Let $L/K$ be finite Galois, and let $w, w'$ be extensions of $v$ to $L$. By Theorem 3.4.4, $w' = \sigma w$ for some $\sigma \in G$, and $\sigma \in D(w)$ by Step 1. So $w' = w$. Lemma 3.4.10 now gives the theorem. $\square$

The Lean proof of the last step takes another route. Over a field that satisfies Hensel's lemma, conjugate elements have the same value (Exercise 2 below, `Singularity.valuation_aeval_eq_of_isConjRoot`). So a separable element $x$ of degree $n$ with minimal polynomial $P$ has $w(P(0)) = n\,w(x)$ (`Singularity.valuation_algebraMap_coeff_zero_eq_pow`), and whether $x$ lies in $\mathcal{O}_w$ depends only on $v(P(0))$. This gives the uniqueness without the normal closure. The converse of Theorem 3.4.12 also holds: the valuation ring of a henselian field satisfies Hensel's lemma [Kuh-book]. So Theorem 3.4.11, part 3, also says that the valuation ring of $K^h$ satisfies Hensel's lemma. Lean proves this form directly (`Singularity.henselianLocalRing_henselizationOver`).

**Example 3.4.13 (the henselization of $\mathbb{Q}$ at $p$).** Let $p$ be a prime and let $v_p$ be the $p$-adic valuation of $\mathbb{Q}$. Let $\Omega$ be an algebraic closure of $\mathbb{Q}_p$, and let $\overline{\mathbb{Q}} \subseteq \Omega$ be the set of elements that are algebraic over $\mathbb{Q}$. It is an algebraic closure of $\mathbb{Q}$, and a separable closure, because the characteristic is 0. The field $\mathbb{Q}_p$ is complete for a valuation of rank 1, so it is henselian (Section 3.1), and $v_p$ has exactly one extension $w$ to $\Omega$. We use the restriction of $w$ to $\overline{\mathbb{Q}}$ in Definition 3.4.9. We show that
$$\mathbb{Q}^h = \mathbb{Q}_p \cap \overline{\mathbb{Q}}.$$
So $\mathbb{Q}^h$ is the field of the $p$-adic numbers that are algebraic over $\mathbb{Q}$.

First, $\mathbb{Q}^h \subseteq \mathbb{Q}_p$. Let $x \in \mathbb{Q}^h$, and let $M \subseteq \overline{\mathbb{Q}}$ be a finite Galois extension of $\mathbb{Q}$ with $x \in M$. The compositum $M\mathbb{Q}_p$ in $\Omega$ is a finite Galois extension of $\mathbb{Q}_p$. Let $\tau \in \operatorname{Gal}(M\mathbb{Q}_p/\mathbb{Q}_p)$. Then $\tau w$ is an extension of $v_p$ from $\mathbb{Q}_p$ to $M\mathbb{Q}_p$, so $\tau w = w$, because $\mathbb{Q}_p$ is henselian. Also $\tau(M) = M$, because $M/\mathbb{Q}$ is normal. So $\tau|_M$ is in the decomposition group of $w$ restricted to $M$. By Theorem 3.4.11, part 1, $x$ is in the decomposition field of this restriction, so $\tau(x) = x$. This holds for each $\tau$, so $x \in \mathbb{Q}_p$.

Second, $\mathbb{Q}_p \cap \overline{\mathbb{Q}} \subseteq \mathbb{Q}^h$. Let $x \in \mathbb{Q}_p \cap \overline{\mathbb{Q}}$ and let $\sigma \in D(w)$. Let $M$ be as above, with $x \in M$. We show first that $w(\sigma y) = w(y)$ for $y \in M^\times$. Since $\sigma(\mathcal{O}_w \cap M) = \mathcal{O}_w \cap M$, units of $\mathcal{O}_w \cap M$ go to units. By Corollary 2.1.3 there is $e \ge 1$ with $e\,w(y) = v_p(a)$ for some $a \in \mathbb{Q}^\times$. Then $y^e/a$ is a unit, so $\sigma(y^e/a) = \sigma(y)^e/a$ is a unit, and $e\,w(\sigma y) = v_p(a) = e\,w(y)$. Since value groups have no torsion, $w(\sigma y) = w(y)$. So $\sigma|_M$ is an isometry of $M$. The field $M\mathbb{Q}_p$ is complete, because it is a finite extension of $\mathbb{Q}_p$ (J. Neukirch, *Algebraic Number Theory*, Chapter II, Theorem 4.8). The field $M$ is dense in $M\mathbb{Q}_p$: if $m_1, \dots, m_d$ is a basis of $M$ over $\mathbb{Q}$, then $M\mathbb{Q}_p = \sum_i \mathbb{Q}_pm_i$, because the right side is a domain of finite dimension over $\mathbb{Q}_p$ and hence a field, and $\mathbb{Q}$ is dense in $\mathbb{Q}_p$. So $\sigma|_M$ extends by continuity to a continuous field homomorphism $\hat{\sigma}$ of $M\mathbb{Q}_p$. It fixes $\mathbb{Q}$, so it fixes the closure $\mathbb{Q}_p$ of $\mathbb{Q}$. Thus $\sigma(x) = \hat{\sigma}(x) = x$. This holds for each $\sigma \in D(w)$, so $x \in \mathbb{Q}^h$.

Now a computation for $p = 5$ and $L = \mathbb{Q}(i)$ with $i^2 = -1$. Since $-1 \equiv 2^2 \pmod 5$, Hensel's lemma for $\mathbb{Z}_5$ gives a square root of $-1$ in $\mathbb{Q}_5$ with residue 2. Its expansion starts as follows. We need $x_1 = 2 + 5k$ with $x_1^2 \equiv -1 \pmod{25}$, that is, $4 + 20k \equiv 24 \pmod{25}$, or $4k \equiv 4 \pmod 5$. So $k = 1$ and $x_1 = 7$, and indeed $7^2 + 1 = 50$. Next $x_2 = 7 + 25k$ with $49 + 350k \equiv -1 \pmod{125}$, that is, $100k \equiv 75 \pmod{125}$, or $4k \equiv 3 \pmod 5$. So $k = 2$ and $x_2 = 57$, and indeed $57^2 + 1 = 3250 = 26 \cdot 125$. Choose $i \in \Omega$ to be this root, so $i = 2 + 1 \cdot 5 + 2 \cdot 5^2 + \dots$. Then $L \subseteq \mathbb{Q}_5$, and $L \cap \mathbb{Q}^h = L$ by the result above. We check this with Theorem 3.4.11, part 1. In $\mathbb{Z}[i]$ we have $5 = (2 + i)(2 - i)$, and $w(2 - i) > 0$, because $i \equiv 2$ modulo $\mathfrak{m}_w$. The conjugate $\bar{w}$ of $w$ under complex conjugation $c \colon i \mapsto -i$ has $\bar{w}(2 + i) = w(2 - i) > 0$, and $w(2 + i) = 0$, because $2 + i \equiv 4$ modulo $\mathfrak{m}_w$. So $\bar{w} \ne w$, the decomposition group of $w$ on $L$ is trivial, and the decomposition field is $L$. The element of Lemma 3.4.6 is $z = -2 - i$: we have $z - 1 = -(3 + i)$ and $3 + i \equiv 5 \equiv 0$ modulo $\mathfrak{m}_w$, so $w(z - 1) > 0$, and $c(z) = -(2 - i)$ has $w(c(z)) > 0$. Its minimal polynomial is $P = X^2 + 4X + 5$, with $\bar{P} = X(X - 1)$ over $\mathbb{F}_5$. The simple root 1 of $\bar{P}$ lifts to the root $z$ of $P$ in $\mathbb{Z}_5$, as in the proof of Theorem 3.4.12. The residue field of $w$ on $L$ is $\mathbb{Z}[i]/(2 - i) = \mathbb{F}_5$ and its value group is $\mathbb{Z}$, as Theorem 3.4.8 predicts.

### The henselization of an algebraic extension

Volume 5, Lemma 1.3.3 compares the henselization of a field with the henselization of a finite extension. The next proposition shows that the second one is the compositum of the first one with the extension, and it computes its degree. So the defect of a finite extension of a field that is not henselian is the defect of a finite extension of henselian fields, and the degree $[K^h L : K^h]$ is $e f d$. This is the degree count of the proof of Volume 5, Lemma 1.3.3.

Let $L/K$ be an algebraic extension and let $u$ be an extension of $v$ to $L$. Fix a separable closure $L^{\mathrm{sep}}$ of $L$ and an extension $w$ of $u$ to $L^{\mathrm{sep}}$. It exists by Corollary 1.3.5. An element that is separable over $K$ is separable over $L$, so the elements of $L^{\mathrm{sep}}$ that are separable over $K$ form a separable closure $K^{\mathrm{sep}}$ of $K$. We define $K^h \subseteq K^{\mathrm{sep}}$ with the restriction of $w$ to $K^{\mathrm{sep}}$, and $L^h \subseteq L^{\mathrm{sep}}$ with $w$. We write $K^hL$ for the compositum of $K^h$ and $L$ in $L^{\mathrm{sep}}$.

**Proposition 3.4.14 (the henselization of an extension).** In this situation:

1. $K^h \subseteq L^h$, and $L^h = K^hL$.
2. Let $L/K$ be finite, with ramification index $e = (\Gamma_u : \Gamma_v)$ and residue degree $f = [Lu : Kv]$. Then $L^h/K^h$ is finite, $[L^h : K^h] \le [L : K]$, and $L^h/K^h$ has ramification index $e$ and residue degree $f$. So, with the defect $d = d(L^h/K^h)$ of Definition 3.2.1, $$[K^hL : K^h] = e f d.$$
3. In part 2, $[K^hL : K^h] = f$ if and only if $e = 1$ and $d = 1$.

Lean: `Singularity.henselizationOver_le_restrictScalars`, `Singularity.restrictScalars_henselizationOver_eq_sup`, `Singularity.restrictScalars_henselizationOver_eq_adjoin` (part 1), `Singularity.finiteDimensional_adjoin_henselizationOver`, `Singularity.ramificationIndex_henselizationOver`, `Singularity.residueDegree_henselizationOver`, `Singularity.ramificationIndex_mul_residueDegree_mul_henselizationDefect`, `Singularity.one_le_henselizationDefect` (part 2), `Singularity.finrank_adjoin_henselizationOver_eq_residueDegree_iff` (part 3), inside an algebraically closed field $\Omega$ with a valuation ring, where `Singularity.henselizationDefect` is the defect $d$

*Proof.* Part 1. Let $D_L \subseteq \operatorname{Gal}(L^{\mathrm{sep}}/L)$ be the decomposition group of $w$, and let $D_K \subseteq \operatorname{Gal}(K^{\mathrm{sep}}/K)$ be the decomposition group of the restriction of $w$ to $K^{\mathrm{sep}}$. Let $\sigma \in D_L$. The extension $K^{\mathrm{sep}}/K$ is normal and $\sigma$ fixes $K$, so $\sigma(K^{\mathrm{sep}}) = K^{\mathrm{sep}}$. The restriction $\sigma|_{K^{\mathrm{sep}}}$ maps $\mathcal{O}_w \cap K^{\mathrm{sep}}$ onto $\sigma(\mathcal{O}_w) \cap K^{\mathrm{sep}} = \mathcal{O}_w \cap K^{\mathrm{sep}}$, so it lies in $D_K$. Thus $\sigma$ fixes $K^h$. This holds for each $\sigma \in D_L$, so $K^h$ lies in the fixed field $L^h$ of $D_L$. Also $L \subseteq L^h$, so $K^hL \subseteq L^h$.

For the converse, let $E = K^hL$. First, $(E, w|_E)$ is henselian. Indeed, let $E'/E$ be algebraic, and let $u_1$ and $u_2$ be extensions of $w|_E$ to $E'$. Then $E'/K^h$ is algebraic, and $u_1$ and $u_2$ are extensions of $v^h$ to $E'$. The field $(K^h, v^h)$ is henselian by Theorem 3.4.11, part 3, so $u_1 = u_2$. Now let $\tau \in \operatorname{Gal}(L^{\mathrm{sep}}/E)$. The valuation $\tau w$, with valuation ring $\tau(\mathcal{O}_w)$, is an extension of $w|_E$ to $L^{\mathrm{sep}}$, because $\tau$ fixes $E$. So $\tau w = w$, and $\tau \in D_L$. Thus $\operatorname{Gal}(L^{\mathrm{sep}}/E) \subseteq D_L$. The extension $L^{\mathrm{sep}}/E$ is Galois, so $E$ is the fixed field of $\operatorname{Gal}(L^{\mathrm{sep}}/E)$. The fixed field of the larger group $D_L$ is smaller, so $L^h \subseteq E$.

Part 2. Let $b_1, \dots, b_n$ be a basis of $L/K$. The ring $K^h[b_1, \dots, b_n]$ is a domain of finite dimension over $K^h$, so it is a field, and it is $K^hL$. It is spanned by $b_1, \dots, b_n$ over $K^h$, so $[K^hL : K^h] \le n$. By part 1, $L^h = K^hL$, so $L^h/K^h$ is finite with $[L^h : K^h] \le n$. By Theorem 3.4.11, part 2, for $K$ and for $L$, the value group of $v^h$ is $\Gamma_v$, the residue field of $v^h$ is $Kv$, the value group of $w|_{L^h}$ is $\Gamma_u$, and the residue field of $w|_{L^h}$ is $Lu$. So $L^h/K^h$ has ramification index $(\Gamma_u : \Gamma_v) = e$ and residue degree $[Lu : Kv] = f$. The field $K^h$ is henselian, so $w|_{L^h}$ is the only extension of $v^h$ to $L^h$, and Definition 3.2.1 gives $[L^h : K^h] = e f d$. With $L^h = K^hL$ this is the formula.

Part 3. By Theorem 3.1.2 for the henselian field $K^h$, $ef \le [L^h : K^h]$, so $d \ge 1$. Also $e \ge 1$ and $f \ge 1$. If $e = d = 1$, then $[K^hL : K^h] = f$ by part 2. Conversely, if $[K^hL : K^h] = f$, then $ed = 1$ by part 2. Since $e \ge 1$ and $d \ge 1$, this gives $e = 1$ and $d = 1$. $\square$

So the defect of a finite extension $L/K$ in the sense of the start of this section is $d(L/K) = [K^hL : K^h]/(ef)$, where $e$ and $f$ are the invariants of $L/K$ itself. The degree $[K^hL : K^h]$ can be smaller than $[L : K]$ when $v$ has more than one extension to $L$, as the next example shows.

**Example 3.4.15 (the Gaussian numbers over $\mathbb{Q}^h$).** Let $K = \mathbb{Q}$ and $L = \mathbb{Q}(i)$, with the $p$-adic valuation $v_p$ and an extension $u$ of $v_p$ to $L$. We compute $[\mathbb{Q}^h(i) : \mathbb{Q}^h]$ for $p = 2, 3, 5$ with Proposition 3.4.14, without an explicit description of $\mathbb{Q}^h$.

For $p = 5$, choose $u$ with $u(2 - i) > 0$. Example 3.4.13 shows that the decomposition group of $u$ in $\operatorname{Gal}(L/\mathbb{Q})$ is trivial. So $L \cap \mathbb{Q}^h = L$ by Theorem 3.4.11, part 1, and $i \in \mathbb{Q}^h$. Thus $\mathbb{Q}^h(i) = \mathbb{Q}^h$ and its degree is 1. The residue field of $u$ is $\mathbb{Z}[i]/(2 - i) = \mathbb{F}_5$. Also $5 = (2 + i)(2 - i)$ with $u(2 + i) = 0$, so $u(2 - i) = 1$ and the value group is $\mathbb{Z}$. So $e = f = 1$. Then $1 = e f d$ gives $d = 1$. Here $[L^h : K^h] = 1 < 2 = [L : K]$, and $v_5$ has two extensions to $L$.

For $p = 3$, the ideal $(3)$ is prime in $\mathbb{Z}[i]$, because $X^2 + 1$ has no root modulo 3. So $u$ has residue field $\mathbb{Z}[i]/(3) = \mathbb{F}_9$ and value group $\mathbb{Z}$, and $e = 1$, $f = 2$. Part 2 gives $2 \le e f d = [\mathbb{Q}^h(i) : \mathbb{Q}^h] \le 2$. So the degree is 2, $d = 1$, and $i \notin \mathbb{Q}^h$.

For $p = 2$, we have $2 = -i(1 + i)^2$, so $u(1 + i) = \frac{1}{2}$, and $e = 2$, $f = 1$. Again $2 \le e f d \le 2$, so $[\mathbb{Q}^h(i) : \mathbb{Q}^h] = 2$ and $d = 1$. Here the degree 2 comes from the value group, and for $p = 3$ it comes from the residue field.

### Exercises

1. Let $p = 3$ and let $w$ be as in Example 3.4.13. Show that $3$ stays prime in $\mathbb{Z}[i]$, that $v_3$ has exactly one extension to $\mathbb{Q}(i)$, and that $\mathbb{Q}(i) \cap \mathbb{Q}^h = \mathbb{Q}$. Then show that $\mathbb{Q}(\sqrt{-2}) \subseteq \mathbb{Q}^h$, and find an element $z$ as in Lemma 3.4.6 for $L = \mathbb{Q}(\sqrt{-2})$. Hint: $\mathbb{Z}[i]/(3)$ is a field with 9 elements, so the decomposition group is the whole Galois group. For $\sqrt{-2}$, use $-2 \equiv 1 \pmod 3$ and $3 = (1 + \sqrt{-2})(1 - \sqrt{-2})$, and try $z = \pm(1 \pm \sqrt{-2})$.
2. Let $\mathcal{O}_v$ satisfy Hensel's lemma, let $L/K$ be finite Galois with group $G$, and let $w$ be the extension of $v$ to $L$. Show that $w(\sigma x) = w(x)$ for each $\sigma \in G$ and each $x \in L$, and deduce that $w(N_{L/K}(x)) = [L : K]\,w(x)$. Hint: by Theorem 3.4.12, $\sigma(\mathcal{O}_w) = \mathcal{O}_w$, so $w(\sigma x) \le w(\sigma y)$ if and only if $w(x) \le w(y)$. If $w(\sigma x) < w(x)$, apply $\sigma$ repeatedly and use $\sigma^n = 1$ for $n = |G|$ to get $w(x) < w(x)$.
3. Let $L = K(x)$ be a finite separable extension of $K$, with the notation of Proposition 3.4.14, and let $P$ be the minimal polynomial of $x$ over $K$. Let $P_1$ be the minimal polynomial of $x$ over $K^h$. Show that $P_1$ is an irreducible factor of $P$ over $K^h$, and that $\deg P_1 = e f d$. Then find $P_1$ for $K = \mathbb{Q}$, $v = v_5$, $x = i$ and $u(2 - i) > 0$. Hint: $K^hL = K^h(x)$, so $[K^hL : K^h] = \deg P_1$. For the last part use Example 3.4.15.

### Notes

The decomposition theory of this section is in [ZS2, Chapter VI, Section 12] and in Engler and Prestel, *Valued Fields*, Sections 5.1 and 5.2, where the henselization is also defined as a decomposition field. The universal property and the converse of Theorem 3.4.12 are in [Kuh-book]. The Lean library proves Lemma 3.4.6, Theorem 3.4.4, Proposition 3.4.5, Theorem 3.4.8, Theorem 3.4.11, parts 1 and 2, Theorem 3.4.12 and Proposition 3.4.14 in the forms named above. It does not prove the degree formula $[L : L^Z] = e f d$ for the decomposition field of a finite Galois extension, and it compares the value groups and residue fields of $K^h$ and $K$ element by element, with no bundled isomorphisms.
