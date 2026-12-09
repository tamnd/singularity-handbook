---
title: Henselization and ramification
nodes: [SG0V10040K, SG0V10040Q, SG0V10040M, SG0V10040N, SG0V10040G]
sources: [EP, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselization and ramification

Defect, ramification and inertia are clean only over a henselian field, where a valuation extends uniquely to every algebraic extension. Every valued field has a smallest henselian extension, its henselization, and the henselization changes neither the value group nor the residue field. Over a henselian field, ramification theory cuts every finite Galois extension into three layers: an unramified layer seen by the residue field, a tame layer seen by the value group, and a wild layer of $p$-power degree. The defect lives in the wild layer. This section sets up these notions, states the main theorem of ramification theory with references, and deduces from it that tame extensions are defectless and Ostrowski's lemma (Theorem 4.4.4). It ends with the groups of the finite levels of E3 and of a Kummer extension.

### Henselian fields

Over $k(x)$ with the $x$-adic valuation and $p \ne 2$, the polynomial $T^2 - (1 + x)$ has two roots in $k[[x]]$ and two extensions of the valuation to $k(x)(\sqrt{1 + x})$, one for each root. Counting $e$ and $f$ for one of them sees only half of the degree. The defect of Definition 4.4.2 is meant to measure a different loss, and we remove this one by passing to a field over which valuations extend uniquely.

**Definition 4.5.1 (henselian field, henselization).** A valued field $(K, v)$ is *henselian* if $v$ has exactly one extension to every algebraic extension of $K$. [This holds if and only if $\mathcal O_v$ satisfies *Hensel's lemma*: for every monic $F \in \mathcal O_v[T]$ and every simple root $\alpha \in \kappa_v$ of the reduction $\bar F \in \kappa_v[T]$ there is $a \in \mathcal O_v$ with $F(a) = 0$ and residue $\alpha$]{.unproved latex-cmd="hbwarn"} [EP, Theorem 4.1.3]. Let $K^s$ be a separable closure of $K$, $v^s$ an extension of $v$ to $K^s$, and $G^Z = \{\sigma \in \operatorname{Gal}(K^s/K) : v^s \circ \sigma = v^s\}$ its decomposition group. The *henselization* $(K^h, v^h)$ of $(K, v)$ is the fixed field of $G^Z$ with the restriction of $v^s$. It has the following properties [EP, Section 5.2]: [it is henselian; $K^h/K$ is separable algebraic and immediate; and for every henselian extension $(F, u)$ of $(K, v)$ there is exactly one $K$-embedding $K^h \to F$ under which $u$ restricts to $v^h$]{.unproved latex-cmd="hbwarn"}. In particular $K^h$ does not depend on the choice of $v^s$, up to unique isomorphism.

Node: SG0V10040K · Lean: `Singularity.Monomialization.IsHenselian`

Lean: `Singularity.Monomialization.IsHenselian` and `Singularity.henselizationOver`. The properties of the henselization that Proposition 4.6.7(a) uses, an immediate henselian algebraic extension, are proved as `Singularity.Monomialization.exists_isImmediate_isHenselian`, through the henselization inside an algebraic closure.

An algebraic extension $L$ of a henselian field $K$ is henselian: an extension of the valuation of $L$ to an algebraic extension $M$ of $L$ is an extension of $v$ to $M$, and there is only one. In particular the unique extension $w$ of $v$ to a finite extension $L$ is henselian, and the defect $d(L/K)$ of Definition 4.4.2 is always defined over a henselian field.

*Example.* The field $k((x))$ with the $x$-adic valuation is henselian. Let $F \in k[[x]][T]$ be monic and $a_0 \in k$ a simple root of $\bar F$. Put $a_{n+1} = a_n - F(a_n)/F'(a_n)$. By Taylor's formula $F(a + h) = F(a) + F'(a)h + h^2G(a, h)$ with $G$ a polynomial over $k[[x]]$. If $a_n \in k[[x]]$ has residue $a_0$, then $F'(a_n)$ has residue $\bar F'(a_0) \ne 0$ and is a unit; with $h = -F(a_n)/F'(a_n)$ we get $F(a_{n+1}) = h^2G(a_n, h)$, so $\operatorname{ord}_xF(a_{n+1}) \ge 2\operatorname{ord}_xF(a_n)$, and $a_{n+1}$ again has residue $a_0$. Since $\operatorname{ord}_xF(a_1) \ge 1$, the orders of $F(a_n)$ tend to infinity, and so do the orders of the steps $a_{n+1} - a_n$. The limit $a \in k[[x]]$ is a root of $F$ with residue $a_0$. The same argument shows that every field that is complete for a valuation of rank one is henselian.

*Non-example.* The field $k(x)$ with the $x$-adic valuation is not henselian. If $p \ne 2$, the polynomial $T^2 - (1 + x)$ reduces to $T^2 - 1$, which has the simple root $1$, but $1 + x$ is not a square in $k(x)$: from $a^2 = (1 + x)b^2$ with polynomials $a, b \ne 0$ we would get $2\deg a = 1 + 2\deg b$. If $p = 2$, the polynomial $T^2 + T + x$ reduces to $T(T + 1)$, with the simple roots $0$ and $1$, but has no root in $k(x)$: a root $a/b$ in lowest terms gives $a^2 + ab = xb^2$, so $b$ divides $a^2$, $b$ is constant, and the polynomial $g = a/b$ satisfies $g^2 + g = x$, which is impossible for degree reasons. In both cases the roots exist in $k[[x]]$ by the example, and they lie in the henselization $k(x)^h \subseteq k((x))$.

### Decomposition, inertia and ramification groups

Over a henselian field every automorphism of a Galois extension preserves the valuation. Two subgroups measure how close an automorphism is to the identity: on the residue field, and on the values of elements.

**Definition 4.5.2 (decomposition, inertia and ramification groups).** Let $(K, v)$ be a valued field, $L/K$ a finite Galois extension with group $G$, and $w$ an extension of $v$ to $L$. The *decomposition group*, the *inertia group* and the *ramification group* of $w$ are
$$G^Z = \{\sigma \in G : w \circ \sigma = w\},$$
$$G^T = \{\sigma \in G^Z : w(\sigma a - a) > 0 \text{ for all } a \in \mathcal O_w\},$$
$$G^V = \{\sigma \in G^Z : w(\sigma a - a) > w(a) \text{ for all } a \in L^\times\}.$$
Their fixed fields $K^Z \subseteq K^T \subseteq K^V$ are the *decomposition field*, the *inertia field* and the *ramification field*. If $(K, v)$ is henselian, the extension $L/K$ is *tame* if $G^V = 1$, that is, $L = K^V$, and *wild* otherwise.

Node: SG0V10040Q · Lean: `Singularity.Monomialization.ramificationGroup`

Lean: the definition. The groups $G^T$ and $G^V$ are `Singularity.Monomialization.inertiaGroup` and `Singularity.Monomialization.ramificationGroup`, $G^Z$ is the decomposition subgroup of Mathlib, and the fields $K^Z$, $K^T$ and $K^V$ are `Singularity.Monomialization.decompositionField`, `Singularity.Monomialization.inertiaField` and `Singularity.Monomialization.ramificationField`. The inclusions are `Singularity.Monomialization.ramificationGroup_le_inertiaGroup`, `Singularity.Monomialization.inertiaGroup_le_decompositionSubgroup`, `Singularity.Monomialization.decompositionField_le_inertiaField` and `Singularity.Monomialization.inertiaField_le_ramificationField`.

The groups are subgroups of $G$, and $G^V \subseteq G^T$: for $a \in \mathcal O_w$, $w(\sigma a - a) > w(a) \ge 0$. If $(K, v)$ is henselian, then $G^Z = G$. The condition defining $G^V$ says that $\sigma a/a$ has residue $1$ for every $a \ne 0$.

*Example.* Let $K = k((x))$ with $k$ of characteristic $p$, and $L = K(\vartheta)$ with $\vartheta^p - \vartheta = x^{-1}$, the finite level of E3. Then $G = G^V \cong \mathbb Z/p$ and $L/K$ is wild (Example 4.5.6).

*Non-example.* Let $m \ge 2$ be prime to the characteristic of $k$, assume that $k$ contains the group $\mu_m$ of $m$-th roots of unity, and let $L = k((x))(x^{1/m})$. Then $G^V = 1$ and $L/k((x))$ is tame (Example 4.5.6).

### The main theorem of ramification theory

The three layers of a Galois extension of a henselian field are described by the following theorem. We cite it.

**Theorem 4.5.3 (ramification theory [EP, Theorems 5.2.7, 5.2.9 and 5.3.3]).** Let $(K, v)$ be a henselian valued field with residue characteristic exponent $p$, let $L/K$ be a finite Galois extension with group $G$, and let $w$ be the extension of $v$ to $L$, with value group $\Gamma_w$ and residue field $\kappa_w$.

(a) $G^T$ is a normal subgroup of $G$, the extension $\kappa_w/\kappa_v$ is normal, and $\sigma \mapsto (\bar a \mapsto \overline{\sigma a})$ induces an isomorphism $G/G^T \cong \operatorname{Aut}(\kappa_w/\kappa_v)$.

(b) $G^V$ is a normal subgroup of $G$ and the unique Sylow $p$-subgroup of $G^T$ (so $G^V = 1$ if $p = 1$). The map sending $\sigma$ to the homomorphism $w(a) + \Gamma_v \mapsto \overline{\sigma a/a}$ induces an isomorphism $G^T/G^V \cong \operatorname{Hom}(\Gamma_w/\Gamma_v, \kappa_w^\times)$, an abelian group of order prime to $p$.

(c) $K^T/K$ is unramified: its residue field is the separable closure $\kappa_v^{\mathrm{sep}}$ of $\kappa_v$ in $\kappa_w$, its value group is $\Gamma_v$, and $[K^T : K] = [\kappa_v^{\mathrm{sep}} : \kappa_v]$. So $e(K^T/K) = 1$ and $d(K^T/K) = 1$.

(d) $K^V/K^T$ has residue field $\kappa_v^{\mathrm{sep}}$, and its value group $\Gamma_{K^V}$ is the subgroup of $\Gamma_w$ with $\Gamma_{K^V}/\Gamma_v$ the prime to $p$ part of $\Gamma_w/\Gamma_v$, and $[K^V : K^T] = (\Gamma_{K^V} : \Gamma_v)$, so $f(K^V/K^T) = 1$ and $d(K^V/K^T) = 1$.

(e) $[L : K^V] = \lvert G^V\rvert$ is a power of $p$, $\Gamma_w/\Gamma_{K^V}$ is a $p$-group, and $\kappa_w/\kappa_v^{\mathrm{sep}}$ is purely inseparable.

Node: SG0V10040M · Lean: in parts, below

Lean: the parts that Corollaries 4.5.4 and 4.5.5 use, stated as `Singularity.Monomialization.RamificationTheory` and proved as `Singularity.Monomialization.ramificationTheory`: $[L : K^V]$ is a power of $p$, $\Gamma_w/\Gamma_{K^V}$ is a $p$-group, $\kappa_w$ is purely inseparable over the residue field of $K^V$, and $K^V/K$ is defectless, with $\Gamma_v$ of index prime to $p$ in $\Gamma_{K^V}$ and residue field separable over $\kappa_v$. The proof counts: $(G^T : G^V) \le e(K^V/K)$ is `Singularity.Monomialization.relIndex_ramificationGroup_le_ramificationIndex`, $(G : G^T)$ is at most the separable degree of the residue extension of $K^V/K$ by `Singularity.Monomialization.index_inertiaGroup_le_finSepDegree`, and the fundamental inequality makes these bounds equalities, with `Singularity.Monomialization.relIndex_valueGroupImage`. Parts of the group theory are proved. Over a henselian field the decomposition group is the whole group, `Singularity.Monomialization.decompositionSubgroup_eq_top`, $G^T$ and $G^V$ are normal, `Singularity.Monomialization.inertiaGroup_normal_of_isHenselian` and `Singularity.Monomialization.ramificationGroup_normal_of_isHenselian`, and $K^T$ and $K^V$ are Galois over $K$, `Singularity.Monomialization.isGalois_inertiaField` and `Singularity.Monomialization.isGalois_ramificationField`. For $L/K$ finite, $G^V$ is a $p$-group, `Singularity.Monomialization.isPGroup_ramificationGroup`, so $[L : K^V]$ is a power of $p$, `Singularity.Monomialization.exists_finrank_ramificationField_eq_pow`; the character of $G^T$, `Singularity.Monomialization.inertiaCharacter`, has kernel $G^V$, `Singularity.Monomialization.ker_inertiaCharacter`, so $G^V$ is normal in $G^T$, `Singularity.Monomialization.ramificationGroup_subgroupOf_normal`, with abelian quotient, `Singularity.Monomialization.commutator_mem_ramificationGroup`, of order prime to $p$, `Singularity.Monomialization.coprime_relIndex_ramificationGroup`. In (e), $\Gamma_w/\Gamma_{K^V}$ is a $p$-group, `Singularity.Monomialization.isPGroup_valueGroup_quotient_ramificationField`, and $\kappa_w$ is purely inseparable over the residue field of $K^V$, `Singularity.Monomialization.isPurelyInseparable_residueField_ramificationField`, through `Singularity.Monomialization.mem_ramificationGroup_ramificationField`, `Singularity.Monomialization.valuation_algebraMap_norm_of_forall_mem_ramificationGroup` and `Singularity.Monomialization.residue_algebraMap_norm_of_forall_mem_ramificationGroup`. Part (a) is proved. The decomposition group acts on $\kappa_w$, `Singularity.Monomialization.residueAutHom`, with kernel $G^T$, `Singularity.Monomialization.ker_residueAutHom`, and every automorphism of $\kappa_w$ over $\kappa_v$ comes from $G$, `Singularity.Monomialization.residueAutHom_surjective`. So $\kappa_w/\kappa_v$ is normal, `Singularity.Monomialization.normal_residueField`, and $\sigma \mapsto (\bar a \mapsto \overline{\sigma a})$ induces the isomorphism $G/G^T \cong \operatorname{Aut}(\kappa_w/\kappa_v)$, `Singularity.Monomialization.inertiaQuotientEquiv` with `Singularity.Monomialization.inertiaQuotientEquiv_mk`. Parts (c) and (d) are proved. The inertia field has residue field $\kappa_v^{\mathrm{sep}}$, `Singularity.Monomialization.residueIntermediateField_inertiaField`, and value group $\Gamma_v$, `Singularity.Monomialization.valueGroupImage_inertiaField`, so $e(K^T/K) = 1$, `Singularity.Monomialization.ramificationIndex_inertiaField`; its degree is $[\kappa_v^{\mathrm{sep}} : \kappa_v]$, `Singularity.Monomialization.finrank_inertiaField_eq_finrank_separableClosure`, and $d(K^T/K) = 1$, `Singularity.Monomialization.isDefectlessExtension_inertiaField`. The ramification field has residue field $\kappa_v^{\mathrm{sep}}$, `Singularity.Monomialization.residueIntermediateField_ramificationField`, an element of $\Gamma_w$ lies in $\Gamma_{K^V}$ exactly when a power of it with exponent prime to $p$ lies in $\Gamma_v$, `Singularity.Monomialization.mem_valueGroupImage_ramificationField_iff`, and $[K^V : K^T] = (\Gamma_{K^V} : \Gamma_v)$, `Singularity.Monomialization.relfinrank_inertiaField_ramificationField`, with $f(K^V/K^T) = 1$, `Singularity.Monomialization.inertiaDegree_ramificationField_inertiaField`, and $d(K^V/K^T) = 1$, `Singularity.Monomialization.isDefectlessExtension_ramificationField_inertiaField`. The isomorphism $G^T/G^V \cong \operatorname{Hom}(\Gamma_w/\Gamma_v, \kappa_w^\times)$ of (b) is not in Lean.

In words: the inertia field collects the separable part of the residue extension without changing the value group; the ramification field adds the part of the value group extension of order prime to $p$ without changing the residue field; and what remains has $p$-power degree, $p$-power index and purely inseparable residue extension. In residue characteristic $0$ the last layer is trivial. In residue characteristic $p$ the defect, if any, sits in $L/K^V$, as the next two corollaries make precise.

**Corollary 4.5.4 (tame extensions are defectless).** Let $(K, v)$ be henselian and $L/K$ a finite tame Galois extension. Then $[L : K] = ef$, the ramification index $e$ is prime to the residue characteristic, and $\kappa_w/\kappa_v$ is separable.

Node: SG0V10040N · Lean: `Singularity.Monomialization.IsTame.finrank_eq`

Lean: $[L : K] = ef$ is `Singularity.Monomialization.IsTame.finrank_eq`, $e$ prime to $p$ is `Singularity.Monomialization.IsTame.coprime_ramificationIndex` and the separability of $\kappa_w/\kappa_v$ is `Singularity.Monomialization.IsTame.isSeparable_residueField`, all from the parts of Theorem 4.5.3 that Lean proves, `Singularity.Monomialization.ramificationTheory`.

*Proof.* Since $L = K^V$, Theorem 4.5.3(c) and (d) and Proposition 4.4.5 give $d(L/K) = d(L/K^T)d(K^T/K) = 1$, that is, $[L : K] = ef$. By (d), $\Gamma_w = \Gamma_{K^V}$ and $\Gamma_w/\Gamma_v$ is its own prime to $p$ part, so $e$ is prime to $p$. By (c) and (d), $\kappa_w = \kappa_v^{\mathrm{sep}}$ is separable over $\kappa_v$. $\square$

**Corollary 4.5.5 (Ostrowski).** Theorem 4.4.4 holds: if $(K, v)$ is henselian with residue characteristic exponent $p$ and $L/K$ is finite, then $d(L/K)$ is a power of $p$.

Node: SG0V10040G · Lean: `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian`

*Proof.* Recall that $d(L/K) \ge 1$ for every finite extension, and that a rational number at least $1$ that is a quotient of two powers of $p$ is itself a power $p^\nu$ with $\nu \ge 0$. If $p = 1$, then $K$ has characteristic $0$, Step 1 below is empty, and every power of $p$ equals $1$.

Step 1: purely inseparable extensions. Let $L/K$ be purely inseparable of degree $p^m$, with valuation $w$. For every $a \in L$, $a^{p^m} \in K$. So $p^m\Gamma_w \subseteq \Gamma_v$, and the finite group $\Gamma_w/\Gamma_v$ is a $p$-group; and $\kappa_w^{p^m} \subseteq \kappa_v$, so $\kappa_w/\kappa_v$ is purely inseparable and $f$ is a power of $p$. Hence $d(L/K) = p^m/(ef)$ is a power of $p$.

Step 2: Galois extensions. Let $L/K$ be Galois. By Theorem 4.5.3(c), (d) and Proposition 4.4.5, $d(K^V/K) = 1$ and $d(L/K) = d(L/K^V)$. By (e), $[L : K^V]$ and $e(L/K^V) = (\Gamma_w : \Gamma_{K^V})$ are powers of $p$, and $f(L/K^V) = [\kappa_w : \kappa_v^{\mathrm{sep}}]$ is the degree of a finite purely inseparable extension, also a power of $p$. So $d(L/K^V)$ is a power of $p$.

Step 3: separable extensions. Let $L/K$ be separable, let $N$ be a Galois closure of $L$ over $K$, with group $G$ and $H = \operatorname{Gal}(N/L)$, and let $V = K^V$ be the ramification field of $N/K$, the fixed field of $G^V$. Since $L$ is henselian, the ramification group of $N/L$ is $\{\sigma \in H : w(\sigma a - a) > w(a) \text{ for all } a\} = H \cap G^V$, and its fixed field is the compositum $LV$. By Theorem 4.5.3(c), (d) and Proposition 4.4.5, applied to $N/L$ and to $N/K$, we get $d(LV/L) = 1$ and $d(V/K) = 1$. The degree $[N : V]$ is a power of $p$ by Theorem 4.5.3(e), so $[N : LV]$ and $[LV : V]$ are powers of $p$. The indices and residue degrees of $N/LV$ and $LV/V$ multiply to those of $N/V$, which are powers of $p$ by Theorem 4.5.3(e), so they are powers of $p$ as well, and $d(N/LV)$ and $d(LV/V)$ are powers of $p$. Proposition 4.4.5 applied to the towers $K \subseteq L \subseteq LV \subseteq N$ and $K \subseteq V \subseteq LV \subseteq N$ gives
$$d(N/LV)\,d(LV/L)\,d(L/K) = d(N/K) = d(N/LV)\,d(LV/V)\,d(V/K),$$
so $d(L/K) = d(LV/V)$ is a power of $p$.

Step 4: the general case. Let $L_s$ be the separable closure of $K$ in $L$. Then $L/L_s$ is purely inseparable and $L_s$ is henselian, so Steps 1 and 3 and Proposition 4.4.5 show that $d(L/K) = d(L/L_s)d(L_s/K)$ is a power of $p$. $\square$

### The groups of E3 at the finite level

**Example 4.5.6 (E3 at the finite level, the groups).** Let $k$ have characteristic $p$, $K = k((x))$ with $v(x) = 1$, and $L = K(\vartheta)$ with $\vartheta^p - \vartheta = x^{-1}$. As in Example 2.6.3, the unique extension $w$ of $v$ has $w(\vartheta) = -1/p$. So $\Gamma_w$ contains $-1/p$, $e = p = [L : K]$, $f = d = 1$, and the polynomial $T^p - T - x^{-1}$ has no root in $K$, so $L/K$ is Galois with group $G = \{\sigma_j : \vartheta \mapsto \vartheta + j\}_{j \in \mathbb F_p} \cong \mathbb Z/p$ by Theorem 3.6.2. The values $w(\vartheta^i) = -i/p$, $0 \le i < p$, represent the cosets of $\mathbb Z$ in $\frac1p\mathbb Z$, so by Lemma 4.4.7 the powers $1, \vartheta, \dots, \vartheta^{p-1}$ form a valuation basis:
$$w\Bigl(\sum_{i<p}c_i\vartheta^i\Bigr) = \min_i\Bigl(v(c_i) - \frac ip\Bigr).$$
Let $\sigma = \sigma_1$ and $1 \le i < p$. Then $\sigma(\vartheta^i) - \vartheta^i = (\vartheta + 1)^i - \vartheta^i = \sum_{j<i}\binom ij\vartheta^j$, and since $i \ne 0$ in $k$, the term $i\vartheta^{i-1}$ has the least value, so
$$w\bigl(\sigma(c_i\vartheta^i) - c_i\vartheta^i\bigr) = w(c_i\vartheta^i) + \frac1p.$$
For $a = \sum_{i<p}c_i\vartheta^i \ne 0$, the term with $i = 0$ is fixed, and $\sigma a - a = \sum_{1 \le i<p}c_i\bigl((\vartheta + 1)^i - \vartheta^i\bigr)$ has value at least $\min_{i \ge 1}w(c_i\vartheta^i) + \frac1p \ge w(a) + \frac1p > w(a)$. So $\sigma \in G^V$, and $G = G^T = G^V$: the extension is wild, $K^V = K$, and $[L : K^V] = p$, as Theorem 4.5.3(e) predicts. The extension is ramified, $e = p$, and has no defect; the defect of E3 appears only over the perfect hull (Section 4.7).

Compare a Kummer extension. Let $m \ge 2$ be prime to $p$, assume $\mu_m \subseteq k$, and let $L' = K(x^{1/m}) = k((x^{1/m}))$, a Galois extension of degree $m$ with group $\{\sigma_\zeta : x^{1/m} \mapsto \zeta x^{1/m}\}_{\zeta \in \mu_m}$. Here $e = m$ and $f = 1$. For $a = \sum_ic_ix^{i/m} \in k[[x^{1/m}]]$ we have $\sigma_\zeta a - a = \sum_ic_i(\zeta^i - 1)x^{i/m}$, which has no constant term, so $\sigma_\zeta \in G^T$. For $\zeta \ne 1$ and $a = x^{1/m}$, $w(\sigma_\zeta a - a) = w\bigl((\zeta - 1)x^{1/m}\bigr) = w(a)$, so $\sigma_\zeta \notin G^V$. Hence $G = G^T$ and $G^V = 1$: the extension is tame, $K^T = K$ and $K^V = L'$. The isomorphism of Theorem 4.5.3(b) sends $\sigma_\zeta$ to the homomorphism $\frac1m + \mathbb Z \mapsto \overline{\sigma_\zeta(x^{1/m})/x^{1/m}} = \zeta$, so
$$G \cong \operatorname{Hom}\bigl(\tfrac1m\mathbb Z/\mathbb Z, k^\times\bigr) \cong \mu_m.$$
