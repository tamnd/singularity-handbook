---
title: "The inseparable descent"
nodes: [SG0000001H]
sources: [KK09, Mat, Eke87, KN82, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The inseparable descent

The descent $\mathrm{D}^{\mathrm{ins}}_4(p)$ of Definition 14.10.2 asks to move a uniformizing model from $k' = k(\alpha)$, with $\alpha^p = a \in k \setminus k^p$, down to $k$. Corollary 14.10.20 reduces it to the valuations of reduced type, and Proposition 14.10.11 treats the inert case, where the residue $\bar a$ of $a$ is not a $p$-th power in $\kappa_\nu$. This section sorts the instances by the behaviour of $\nu$ under the step $F \subset F' = F(\alpha)$, and it asks, for each type, how far the descent goes.

The answer is in three parts. First, there are three types: residual ($[\kappa_{\nu'} : \kappa_\nu] = p$), ramified ($(\Gamma' : \Gamma) = p$) and immediate. The inert case is a part of the residual type. All three types occur for valuations of reduced type (Examples 14.12.11 and 14.12.12), so $\mathrm{D}^{\mathrm{ins}}_4(p)$ does not reduce to the inert case, and a tower of $p$-th roots cannot avoid the steps that are not inert (Lemma 14.12.3). Second, for valuations of rank one, a scaled vector field $gD'$ can be nonsingular on the valuation ring $\mathcal{O}_{\nu'}$ exactly in the residual type and in the ramified type with a discrete value group (Proposition 14.12.6). In these *monogenic* types the descent of Proposition 14.10.10 is sharp: at each model over $k'$ that contains a fixed element $\beta$, the model over $k$ is regular if and only if a fixed vector field $E_\beta$ maps the model into itself, and the conclusion of an instance of $\mathrm{D}^{\mathrm{ins}}_4(p)$ holds if and only if some uniformizing model over $k'$ that contains $\beta$ is stable under $E_\beta$ (Theorem 14.12.8). In the inert case this gives the converse of Proposition 14.10.11, part 4. Third, at a single regular model, the hypothesis of Proposition 14.10.10, part 2, is the statement that one fractional ideal, the foliation ideal, is principal (Lemma 14.12.4). By the theorem of Kimura and Niitsuma, it is also necessary (Proposition 14.12.5). So at each uniformizing model over $k'$, the ring of constants is a uniformizing model over $k$ if and only if the saturated vector field does not vanish at the center.

No case of $\mathrm{D}^{\mathrm{ins}}_4(p)$ is proved here. In each type the open step is the same: from a uniformizing model over $k'$, which exists by hypothesis, produce one on which the vector field is nonsingular at the center. Theorem 14.12.13 states what is left. When $\kappa/k$ is separable, every step is inert, regular centers are smooth centers, and the descent is equivalent to local uniformization over $k'$ with a model that is stable under $D'$ (Theorem 14.12.14). Proposition 14.12.15 reads this condition in local coordinates.

### Setting

We keep the setting of Sections 14.5 and 14.10. The field $k$ has characteristic $p$, $a \in k \setminus k^p$, $\alpha \in \bar k$ with $\alpha^p = a$, $k' = k(\alpha)$, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$. So $\nu$ is trivial on $k$, and $k \subseteq \mathcal{O}_\nu$. We put $F' = F[k'] = F(\alpha)$ and we write $\nu'$ for the unique extension of $\nu$ to $F'$. Except in Lemmas 14.12.1 and 14.12.3, we assume $a \notin F^p$, so $[F' : F] = p$, and we use the vector field $D'$ of the step: the derivation of $F'$ with $D'(F) = 0$ and $D'(\alpha) = 1$.

We write $\Gamma$ and $\Gamma'$ for the value groups of $\nu$ and $\nu'$, $\kappa = \kappa_\nu$ and $\kappa' = \kappa_{\nu'}$ for the residue fields, $\mathcal{O} = \mathcal{O}_\nu$ and $\mathcal{O}' = \mathcal{O}_{\nu'}$ for the valuation rings, and $\mathfrak{m}_\nu$ and $\mathfrak{m}_{\nu'}$ for their maximal ideals. We put $e = (\Gamma' : \Gamma)$ and $f = [\kappa' : \kappa]$. A *model over $k'$* is a finitely generated $k'$-algebra $A'$ with $\operatorname{Frac} A' = F'$ and $A' \subseteq \mathcal{O}'$. For a model $A'$ over $k'$ we use the notation of Lemma 14.10.9: $\mathfrak{q}' = \mathfrak{m}_{\nu'} \cap A'$, $A = A' \cap F$, $\mathfrak{q} = \mathfrak{q}' \cap A$, $R' = A'_{\mathfrak{q}'}$ and $R_0 = A_{\mathfrak{q}} = R' \cap F$, with the maximal ideals $\mathfrak{m}'$ and $\mathfrak{m}_0$. The ring $R'$ is a finite $R_0$-module, and $R'^p \subseteq R_0$, by Lemma 14.10.9, parts 1 and 4.

Two facts are used often. (F1) If $E$ is a derivation of $F'$ with $E(F) = 0$ and $E(x) = 1$ for some $x \in F'$, then $E^p = 0$. This is in the proof of Proposition 14.10.10, part 2. (F2) If $B \subseteq F'$ is a subring and $E$ is a derivation of $F'$ with $E(F) = 0$, $E(B) \subseteq B$ and $E(x) = 1$ for some $x \in B$, then $B$ is a free module over $B \cap F$ with the basis $1, x, \dots, x^{p-1}$. This is Lemma 14.10.6 for the restriction of $E$ to $B$, with $V = B$ and $\nabla = E$. Its hypothesis $E^p = 0$ holds by (F1). Its kernel is $B \cap F$, because the kernel of $E$ on $F'$ is $F$ (properties 2 and 4 of the setting of Section 14.10, since $E = E(\alpha)D'$ and $E \ne 0$).

### The three types of the step

**Lemma 14.12.1 (the residue of $a$).** Here we do not assume $a \notin F^p$.

1. The field $k$ lies in $\kappa$, and $\bar a = a$. The element $\alpha$ lies in $\mathcal{O}'$, and $\bar a \in \kappa^p$ if and only if $\bar\alpha \in \kappa$.
2. If each element of $\kappa$ that is algebraic over $k$ is separable over $k$, then $\bar a \notin \kappa^p$. This holds, for example, if $\kappa/k$ is separable. So the step is in the inert case of Proposition 14.10.11.
3. If $\bar a \in \kappa^p$, then $\kappa$ contains a subfield $k(\bar\alpha)$ that is purely inseparable of degree $p$ over $k$.

Status: elementary.

Lean: part 2 is `Singularity.T0InseparableDescent.inert_of_isSeparable`, with the field theory in `Singularity.T0InseparableDescent.pow_ne_of_isSeparable` (tamnd/singularity-lean#1121). Its conclusion is the hypothesis of the inert case of `Singularity.T0GroundRoutes`. The Lean form has the hypothesis of part 2: each element of $\kappa$ that is algebraic over $k$ is separable over $k$. So it also covers a separable extension $\kappa/k$ that is not algebraic. `Singularity.T0InseparableDescent.inert_of_isSeparable'` uses the class `Algebra.IsSeparable` of Mathlib, which is for algebraic extensions. Parts 1 and 3 are not in Lean.

*Proof.* 1. The valuation $\nu$ is trivial on $k$, so $k \subseteq \mathcal{O}$ and $k \cap \mathfrak{m}_\nu = 0$. So the residue map is injective on $k$. The element $\alpha$ is integral over $k \subseteq \mathcal{O}'$, so $\alpha \in \mathcal{O}'$ and $\bar\alpha^p = \bar a$. If $\bar a = c^p$ with $c \in \kappa$, then $(\bar\alpha - c)^p = 0$ in the field $\kappa'$, so $\bar\alpha = c \in \kappa$. The converse is clear.

2. Assume $\bar a = c^p$ with $c \in \kappa$. Then $c \notin k$, because $a \notin k^p$, and $c^p \in k$. So $c$ is algebraic over $k$, purely inseparable over $k$ and not in $k$. So $c$ is not separable over $k$, and the hypothesis fails. A separable extension $\kappa/k$ contains no such element, because it is linearly disjoint from $k^{1/p}$ over $k$.

3. By part 1, $\bar\alpha \in \kappa$. The residue map is injective on the field $k'$, so $k(\bar\alpha) \cong k'$. $\square$

In the reduced type of Corollary 14.10.20, the case "complete with $\kappa/k$ separable" is excluded. Part 2 shows that each valuation of reduced type with $\kappa/k$ separable gives an inert step for each $a$. So the steps that are not inert come only from valuations with $\kappa/k$ inseparable.

**Lemma 14.12.2 (the three types).** Assume $a \notin F^p$.

1. $p\Gamma' \subseteq \Gamma$ and $\kappa'^p \subseteq \kappa$.
2. Exactly one of these holds: $f = p$ and $e = 1$; or $e = p$ and $f = 1$; or $e = f = 1$.
3. If $\bar a \notin \kappa^p$, then $f = p$.

We say that the step is *residual*, *ramified* or *immediate* in these three cases. The step is *inert* if $\bar a \notin \kappa^p$. So an inert step is residual.

Status: elementary, given the fundamental inequality (Volume 3, Theorem 3.1.2).

Lean: this statement is not in Lean.

*Proof.* 1. For $y \in F'^\times$ we have $y^p \in F'^p \subseteq F$, so $p\nu'(y) \in \Gamma$. For $y \in \mathcal{O}'$ we have $y^p \in \mathcal{O}' \cap F = \mathcal{O}$, so $\bar y^p \in \kappa$.

2. By the fundamental inequality, $ef \le [F' : F] = p$. By part 1, $\Gamma'/\Gamma$ is a finite group killed by $p$, so its order $e$ is a power of $p$, and $e \in \{1, p\}$. By part 1, $\kappa'/\kappa$ is purely inseparable, and it is finite because $f \le p$. So $f$ is a power of $p$, and $f \in \{1, p\}$. The case $e = f = p$ is excluded by $ef \le p$.

3. This is Proposition 14.10.11, part 2. $\square$

**Lemma 14.12.3 (a tower meets a step that is not inert).** Let $k = L_0 \subset L_1 \subset \dots \subset L_N$ be fields inside $\bar k$ with $L_i = L_{i-1}(\alpha_i)$, $a_i = \alpha_i^p \in L_{i-1} \setminus L_{i-1}^p$. Put $F_i = F[L_i]$, let $\nu_i$ be the extension of $\nu$ to $F_i$, and let $\kappa_i$ be its residue field. Call the step $i$ inert if the residue of $a_i$ is not in $\kappa_{i-1}^p$. Assume that some $c \in L_N \setminus k$ has $c^p \in k$ and $c^p \in \kappa_0^p$. Then some step of the tower is not inert.

Status: elementary.

Lean: the last step of the proof is `Singularity.T0InseparableDescent.not_pow_eq_of_finrank_eq` (tamnd/singularity-lean#1121). It is stated for a map of $k$-algebras $\phi \colon L \to K$ and fields $k \subseteq K_0 \subseteq K$, with the hypotheses that the $K_0$-span of $\phi(L)$ is $K$ and that $[L : k] = [K : K_0]$. The tower of valuations and the use of Proposition 14.10.11, which give these hypotheses, are not in Lean.

*Proof.* Assume that each step is inert. By Proposition 14.10.11, parts 1 and 2, applied to $F_{i-1}$ over $L_{i-1}$, we have $a_i \notin F_{i-1}^p$, $[F_i : F_{i-1}] = p$, $\kappa_i = \kappa_{i-1}(\bar\alpha_i)$ and $[\kappa_i : \kappa_{i-1}] = p$. So $[L_N : k] = p^N = [\kappa_N : \kappa_0]$. The field $L_N$ lies in $\mathcal{O}_{\nu_N}$, because it is algebraic over $k$, and the residue map is injective on it. Consider the map $\phi \colon L_N \otimes_k \kappa_0 \to \kappa_N$ with $\phi(x \otimes y) = \bar x y$. Its image is a $\kappa_0$-subspace that contains the products of the $\bar\alpha_i$, so it is $\kappa_0[\bar\alpha_1, \dots, \bar\alpha_N] = \kappa_N$. Both sides have dimension $p^N$ over $\kappa_0$, so $\phi$ is bijective. Write $c^p = y^p$ with $y \in \kappa_0$, and put $w = c \otimes 1 - 1 \otimes y$. Since $c \notin k$, the elements $1$ and $c$ are part of a basis of $L_N$ over $k$, so $w \ne 0$. But $\phi(w) = \bar c - y$ and $\phi(w)^p = c^p - y^p = 0$ in the field $\kappa_N$, so $\phi(w) = 0$. This contradicts the injectivity of $\phi$. $\square$

In the proof of Theorem 14.10.3, part 1, the top field of the tower can be any finite extension of a fixed field $k_2$ inside $k^{\mathrm{perf}}$ (Lemma 14.10.1). If $\kappa$ contains an element $y \notin k$ with $y^p \in k$, take the tower through $k(y')$ with $y'^p = y^p$. Then $y' \notin k$, and Lemma 14.12.3 with $c = y'$ shows that one step is not inert. So the inert case alone does not give $\mathrm{D}^{\mathrm{ins}}_4(p)$ for these valuations, and Example 14.12.11 shows that such valuations can be of reduced type.

### The foliation ideal at one model

Let $A'$ be a model over $k'$. The *foliation ideal* of $A'$ at the center is the $R'$-submodule $M = R' \cdot D'(R')$ of $F'$ generated by the image of $D'$.

**Lemma 14.12.4 (the foliation ideal).** Let $A' = k'[g_1, \dots, g_t]$ be a model over $k'$.

1. $M = R' + R'D'(g_1) + \dots + R'D'(g_t)$. So $M$ is a finitely generated $R'$-module, and $R' \subseteq M$.
2. There are $g \in F'^\times$ and $x \in R'$ with $gD'(A') \subseteq R'$ and $gD'(x)$ a unit of $R'$ (the hypothesis of Proposition 14.10.10, part 2) if and only if $M$ is a principal $R'$-module. In that case $M = g^{-1}R'$, and one can take $g \in R'$.
3. Assume that $R'$ is regular. Then $M = hJ$ with $h \in F'^\times$ and an ideal $J$ of $R'$ that lies in no principal prime ideal. The ideal $J$ is unique up to a unit. $M$ is principal if and only if $J = R'$, and otherwise $J$ has height at least 2. If $\dim R' \le 1$, then $M$ is principal.
4. Assume that $D'(\mathcal{O}') \subseteq \mathcal{O}'$. Then $M \subseteq \mathcal{O}'$, and $M$ is principal if and only if $D'(R') \subseteq R'$.

Status: elementary, given that a regular local ring is factorial [Mat, Theorem 20.3].

Lean: part 2 is `Singularity.T0InseparableDescent.exists_iff_isPrincipal_of_frac` (tamnd/singularity-lean#1121), with `Singularity.T0InseparableDescent.foliationIdeal` for $M$. The Lean form is for a local subring $R'$ of $F'$ and a subring $A' \subseteq R'$ such that each element of $R'$ is $a/s$ with $a, s \in A'$ and $s^{-1} \in R'$, and it uses an element $\alpha \in A'$ with $D'(\alpha) = 1$. `Singularity.T0InseparableDescent.exists_iff_isPrincipal` is the form with $gD'(R') \subseteq R'$, `Singularity.T0InseparableDescent.foliationIdeal_eq_span_inv` gives $M = g^{-1}R'$, and `Singularity.T0InseparableDescent.exists_mem_of_isPrincipal` gives $g \in R'$. The last claim of part 1, $R' \subseteq M$, is `Singularity.T0InseparableDescent.mem_foliationIdeal_of_mem`. The other claims of part 1 and parts 3 and 4 are not in Lean.

*Proof.* 1. We have $D'(\alpha) = 1$ and $D'(k') \subseteq k'$ (property 1 of the setting of Section 14.10), so $R' = R'D'(\alpha) \subseteq M$. By the Leibniz rule, $D'(A')$ lies in the $A'$-module generated by $D'(k') \subseteq k'$ and the $D'(g_i)$. For $b \in A'$ and $s \in A' \setminus \mathfrak{q}'$ we have $D'(b/s) = (sD'(b) - bD'(s))/s^2$. So $D'(R')$ lies in $R' + \sum_i R'D'(g_i)$, and this module lies in $M$.

2. Assume the condition. In the proof of Proposition 14.10.10, part 2, $gD'(A') \subseteq R'$ gives $gD'(R') \subseteq R'$. So $gM \subseteq R'$. Let $u = gD'(x)$. Then $g^{-1} = D'(x)u^{-1} \in M$. So $g^{-1}R' \subseteq M \subseteq g^{-1}R'$, and $M = g^{-1}R'$. Conversely, assume $M = hR'$. By part 1, $1 \in M$, so $h^{-1} \in R'$. Put $g = h^{-1}$. Then $gD'(A') \subseteq gM = R'$. Since $h \in M$, there are $r_i \in R'$ and $x_i \in R'$ with $h = \sum_i r_iD'(x_i)$, so $1 = \sum_i r_i \cdot gD'(x_i)$ with $gD'(x_i) \in R'$. The ring $R'$ is local, so some $r_i \cdot gD'(x_i)$ is a unit, and $gD'(x_i)$ is a unit.

3. The ring $R'$ is factorial [Mat, Theorem 20.3]. By part 1, $M = \delta^{-1}N$ for some $\delta \in R' \setminus \{0\}$ and a finitely generated ideal $N \ne 0$ of $R'$. Let $\gamma$ be a greatest common divisor of a finite set of generators of $N$, and put $J = \gamma^{-1}N$ and $h = \gamma/\delta$. The generators of $J$ have no common prime factor, so $J$ lies in no principal prime ideal. If $M$ is principal, then $J = h^{-1}M$ is principal, $J = jR'$, and $j$ divides each generator of $J$, so $j$ is a unit and $J = R'$. If $J \ne R'$, a minimal prime ideal over $J$ is not of height 1, because each prime ideal of height 1 of a factorial ring is principal. The uniqueness of $J$ up to a unit follows from the uniqueness of the factorization. If $\dim R' \le 1$, then $R'$ is a field or a discrete valuation ring, and each finitely generated fractional ideal is principal.

4. By part 1 and $R' \subseteq \mathcal{O}'$, we have $M \subseteq \mathcal{O}'$. If $D'(R') \subseteq R'$, then $M = R'$. Assume $M = hR'$. Then $h \in M \subseteq \mathcal{O}'$, and $h^{-1} \in R' \subseteq \mathcal{O}'$, by the proof of part 2. So $\nu'(h^{-1}) = 0$. The ring $\mathcal{O}'$ dominates $R'$, so $h^{-1} \notin \mathfrak{m}'$, and $h^{-1}$ is a unit of $R'$. So $M = R'$, and $D'(R') \subseteq R'$. $\square$

We call $J$ the *singular ideal* of the foliation at the center. It is the ideal of the points where the saturated vector field $h^{-1}D'$ vanishes. Proposition 14.10.10, part 2, applies at the model exactly when $J = R'$.

**Proposition 14.12.5 (the converse of Proposition 14.10.10, part 2).** Let $A'$ be a uniformizing model over $k'$ for a finite set $Z$, and let $A = A' \cap F$, $\mathfrak{q}$, $R_0$ and $R'$ be as in Lemma 14.10.9. Let $M$ be the foliation ideal of $A'$ at the center and $J$ its singular ideal (Lemma 14.12.4, part 3). The following are equivalent.

1. $A$ is a uniformizing model over $k$ for $Z$, that is, $R_0$ is regular (Proposition 14.10.10, part 1).
2. There is $x \in R'$ such that $R'$ is a free $R_0$-module with the basis $1, x, \dots, x^{p-1}$.
3. $M$ is a principal $R'$-module, that is, $J = R'$.
4. There are $g \in F'^\times$ and $x \in R'$ with $gD'(A') \subseteq R'$ and $gD'(x)$ a unit of $R'$ (the hypothesis of Proposition 14.10.10, part 2).

If these conditions hold, then the fibre $B = R'/\mathfrak{m}_0R'$ is a local ring of dimension $p$ over $\kappa(\mathfrak{q})$, and it is generated by one element as a $\kappa(\mathfrak{q})$-algebra.

So Proposition 14.10.10, part 2, is an equivalence at each uniformizing model $A'$ over $k'$: the ring of constants $A' \cap F$ is a uniformizing model over $k$ if and only if the saturated vector field $h^{-1}D'$ does not vanish at the center.

Status: the implication 1 to 2 is the theorem of Kimura and Niitsuma [KN82, Theorem]. The other implications are elementary, given Lemma 14.12.4 and Proposition 14.10.10 with their status.

Lean: this statement is not in Lean.

We use the theorem of Kimura and Niitsuma in this form. Let $S$ be a ring of characteristic $p$ and $S_1$ a subring of $S$. A subset $\Gamma \subseteq S$ is *$p$-independent* over $S_1$ if the monomials $b_1^{e_1} \cdots b_m^{e_m}$, with distinct $b_1, \dots, b_m \in \Gamma$ and $0 \le e_i \le p - 1$, are linearly independent over the subring $S^p[S_1]$. It is a *$p$-basis* of $S$ over $S_1$ if it is $p$-independent over $S_1$ and $S^p[S_1, \Gamma] = S$. The theorem [KN82, Theorem] says: let $R$ be a regular local ring of characteristic $p > 0$, and let $R_1$ be a regular subring of $R$ such that $R_1$ contains $R^p$ and $R$ is a finite $R_1$-module; then $R$ has a $p$-basis over $R_1$. In [KN82] a local ring is noetherian. Kunz conjectured this statement, and Kimura and Niitsuma proved it.

*Proof.* First we collect the facts that we use. The ring $R'$ is regular, because $A'$ is a uniformizing model. By Lemma 14.10.9, part 4, $R'$ is a finite $R_0$-module and $R_0 \to R'$ is an injective local homomorphism. For $y \in R'$ we have $y^p \in F'^p \subseteq F$, so $y^p \in R' \cap F = R_0$ by Lemma 14.10.9, part 5. So $R'^p \subseteq R_0$.

Next we compute the rank. Let $T = R_0 \setminus \{0\}$. The ring $T^{-1}R' = R' \otimes_{R_0} F$ is a domain, and it is a finite $F$-vector space, so it is a field. It lies in $F'$ and contains $R'$, and $\operatorname{Frac} R' = F'$ because $A' \subseteq R' \subseteq F'$. So $R' \otimes_{R_0} F = F'$, which has dimension $p$ over $F$. So if $R'$ is a free $R_0$-module, then its rank is $p$.

1 implies 2. Assume that $R_0$ is regular. The theorem of Kimura and Niitsuma applies with $R = R'$ and $R_1 = R_0$, so $R'$ has a $p$-basis $\Gamma$ over $R_0$. Since $R'^p \subseteq R_0$, we have $R'^p[R_0] = R_0$. So the monomials in the elements of $\Gamma$ with exponents at most $p - 1$ are linearly independent over $R_0$, and $R_0[\Gamma] = R'$. For $b \in \Gamma$ we have $b^p \in R_0$, so each element of $R_0[\Gamma]$ is an $R_0$-linear combination of these monomials. So the monomials are a basis of the $R_0$-module $R'$, and by the rank count there are exactly $p$ of them. So $\Gamma$ is finite. If $\Gamma$ has $s$ elements, then there are $p^s$ monomials, so $s = 1$. Put $\Gamma = \{x\}$. Then $1, x, \dots, x^{p-1}$ is a basis of $R'$ over $R_0$.

2 implies 4. Let $x$ be as in part 2. If $x \in F$, then $x \in R' \cap F = R_0$, and $1, x$ are linearly dependent over $R_0$. This is false, because $p \ge 2$ and $1, x$ are two elements of a basis. So $x \notin F$, and $D'(x) \ne 0$, because the kernel of $D'$ is $F$ (property 2 of the setting of Section 14.10). Put $g = D'(x)^{-1}$ and $E = gD'$. Then $E$ is $F$-linear and $E(x) = 1$, so $E(x^i) = ix^{i-1} \in R'$ for $0 \le i \le p - 1$. Each element of $R'$ is $\sum_{i < p} c_ix^i$ with $c_i \in R_0 \subseteq F$, so $E(R') \subseteq R'$. So $gD'(A') \subseteq R'$, and $gD'(x) = 1$ is a unit of $R'$.

4 implies 1 and 2. This is Proposition 14.10.10, part 2.

3 is equivalent to 4. This is Lemma 14.12.4, parts 2 and 3.

The fibre. The ring $B$ is local because $R'$ is local. By part 2, the images of $1, x, \dots, x^{p-1}$ are a basis of $B$ over $\kappa(\mathfrak{q})$. So $\dim_{\kappa(\mathfrak{q})} B = p$, and $B = \kappa(\mathfrak{q})[\bar x]$, where $\bar x$ is the image of $x$.

The last claim is the equivalence of parts 1 and 3, because $J$ is the ideal of the points where $h^{-1}D'$ vanishes. $\square$

The theorem of Kimura and Niitsuma is used only in the implication 1 to 2. When $\kappa(\mathfrak{q}') \ne \kappa(\mathfrak{q})$ or $p \le 3$, this implication has an elementary proof. Assume that $R_0$ is regular. By Proposition 14.10.10, part 1, $R'$ is flat over $R_0$. It is a finite module, so it is free [Mat, Section 7], and its rank is $p$ by the rank count above. So $\dim_{\kappa(\mathfrak{q})} B = p$. Assume that $B$ is generated by one element $\bar x$, and let $x \in R'$ be a lift. Then $1, \bar x, \dots, \bar x^{p-1}$ is a basis of $B$. By the lemma of Nakayama, $1, x, \dots, x^{p-1}$ generate the free module $R'$ of rank $p$, so they are a basis. It remains to show that $B$ is generated by one element. The residue field of $B$ is $\kappa(\mathfrak{q}')$, and $\kappa(\mathfrak{q}')^p \subseteq \kappa(\mathfrak{q})$ because $R'^p \subseteq R_0$. If $\kappa(\mathfrak{q}') \ne \kappa(\mathfrak{q})$, then $[\kappa(\mathfrak{q}') : \kappa(\mathfrak{q})]$ is a power of $p$ that is at most $\dim B = p$, so it is $p$, and $B = \kappa(\mathfrak{q}')$. Each element of $\kappa(\mathfrak{q}') \setminus \kappa(\mathfrak{q})$ generates this field, because the degree is prime. Now assume $\kappa(\mathfrak{q}') = \kappa(\mathfrak{q}) = K$. Then $K$ is a coefficient field of $B$. Let $\mathfrak{n}$ be the maximal ideal of $B$ and $\epsilon = \dim_K \mathfrak{n}/\mathfrak{n}^2$. If $\epsilon \le 1$, then $\mathfrak{n} = (\bar x)$ by the lemma of Nakayama, and $B = K[\bar x]$. We show $\epsilon \le 1$ for $p \le 3$. We have $\dim_K \mathfrak{n} = p - 1$. For $p = 2$ this gives $\epsilon \le 1$. Let $p = 3$ and assume $\epsilon = 2$. Then $\mathfrak{n}^2 = 0$. Let $n = \dim R_0 = \dim R'$ (proof of Lemma 14.10.7) and let $y_1, \dots, y_n$ be a regular system of parameters of $R'$ such that $y_3, \dots, y_n$ lie in $\mathfrak{m}_0R'$ and span the image of $\mathfrak{m}_0R'$ in $\mathfrak{m}'/\mathfrak{m}'^2$. The ideal $\mathfrak{m}_0R'$ is generated by $n$ elements, so it is $(y_3, \dots, y_n, x_1, x_2)$ for some $x_1, x_2$, and after we subtract multiples of $y_3, \dots, y_n$ we can assume $x_1, x_2 \in \mathfrak{m}'^2$. Put $R'' = R'/(y_3, \dots, y_n)$. It is a regular local ring of dimension 2 with maximal ideal $\mathfrak{m}''$, and $B = R''/(x_1, x_2)$. Since $\mathfrak{n}^2 = 0$, we get $\mathfrak{m}''^2 \subseteq (x_1, x_2) \subseteq \mathfrak{m}''^2$. So $\mathfrak{m}''^2$ is generated by 2 elements. But $\dim \mathfrak{m}''^2/\mathfrak{m}''^3 = 3$ for a regular local ring of dimension 2, because its graded ring is a polynomial ring in 2 variables [Mat, Section 14]. This is a contradiction.

The proof for $p = 3$ uses only that $B$ has length 3. For $p \ge 5$ a local ring of dimension $p$ over $K$ can need two generators (Exercise 4), so a count of lengths does not give the implication 1 to 2, and we use [KN82]. For smooth varieties over a perfect field, the correspondence of Jacobson and Ekedahl between foliations and purely inseparable quotients of height one shows that the quotient is smooth exactly when the foliation is a subbundle [Eke87]. That is the same equivalence in that setting. Our vector field $D'$ does not vanish on $k'$, and $R'$ need not be smooth over a perfect field, so we do not use it.

### The valuation test

The next result asks the question of Proposition 14.10.10, part 2, for the valuation ring $\mathcal{O}'$ in place of $R'$.

**Proposition 14.12.6 (the valuation test).** Assume $a \notin F^p$ and that $\nu$ has rank one. The following are equivalent.

1. There are $g \in F'^\times$ and $y \in \mathcal{O}'$ with $gD'(\mathcal{O}') \subseteq \mathcal{O}'$ and $gD'(y) \in \mathcal{O}'^\times$.
2. $\mathcal{O}' = \mathcal{O}[\beta]$ for some $\beta \in \mathcal{O}'$.
3. The step is residual, or it is ramified and $\Gamma$ is discrete.

In this case $\beta \notin F$, $1, \beta, \dots, \beta^{p-1}$ is a basis of $\mathcal{O}'$ over $\mathcal{O}$, and the derivation $E_\beta = D'(\beta)^{-1}D'$ satisfies $E_\beta(\mathcal{O}') \subseteq \mathcal{O}'$, $E_\beta(\beta) = 1$ and $E_\beta^p = 0$. If the step is residual, each $\beta \in \mathcal{O}'$ with $\bar\beta \notin \kappa$ has property 2. If the step is ramified and $\Gamma = \mathbb{Z}\delta$ with $\delta > 0$, each $\beta \in F'$ with $\nu'(\beta) = \delta/p$ has property 2.

We call the step *monogenic* if these conditions hold.

Status: elementary.

Lean: the implication 1 ⇒ 2 is `Singularity.T0InseparableDescent.exists_sum_of_nonsingular`, `Singularity.T0InseparableDescent.exists_basis_of_nonsingular` and `Singularity.T0InseparableDescent.free_of_nonsingular` (tamnd/singularity-lean#1121). The last one applies `Singularity.T0GroundRoutes.free_of_slice` to $\mathcal{O}'$. The Lean form is for a valuation subring $\mathcal{O}'$ of $F'$, and it does not use the rank of $\nu$. The hypotheses are that each element of $F'$ is $\sum_{j < p} c_j\alpha^j$ with $c_j \in F$ and that the kernel of $D'$ is $F$. The facts (F1) and (F2) are `Singularity.T0InseparableDescent.iterate_prime_eq_zero`, `Singularity.T0InseparableDescent.exists_sum_of_stable` and `Singularity.T0InseparableDescent.exists_basis_of_stable`. The other implications and the last claims are not in Lean.

*Proof.* 1 implies 2. Put $E = gD'(y)^{-1} \cdot gD'$. Then $E(\mathcal{O}') \subseteq \mathcal{O}'$ and $E(y) = 1$. By (F2), $\mathcal{O}'$ is free over $\mathcal{O}' \cap F = \mathcal{O}$ with the basis $1, y, \dots, y^{p-1}$. So $\mathcal{O}' = \mathcal{O}[y]$.

2 implies 1. Since $\alpha \in \mathcal{O}' \setminus F$, we have $\mathcal{O}' \ne \mathcal{O}$, so $\beta \notin F$ and $F' = F(\beta)$. So $D'(\beta) \ne 0$, and $1, \beta, \dots, \beta^{p-1}$ are linearly independent over $F$. Also $\beta^p \in \mathcal{O}' \cap F = \mathcal{O}$. So $1, \beta, \dots, \beta^{p-1}$ is a basis of $\mathcal{O}[\beta] = \mathcal{O}'$ over $\mathcal{O}$. The derivation $E_\beta$ kills $\mathcal{O}$ and maps $\beta$ to $1$, so it maps $\mathcal{O}[\beta]$ into itself. This gives 1 with $g = D'(\beta)^{-1}$ and $y = \beta$. By (F1), $E_\beta^p = 0$.

2 implies 3. By 2 and the basis above, $\dim_\kappa \mathcal{O}'/\mathfrak{m}_\nu\mathcal{O}' = p$. Assume that the step is immediate, or that it is ramified and $\Gamma$ is not discrete. We show $\mathfrak{m}_\nu\mathcal{O}' = \mathfrak{m}_{\nu'}$. Let $y \in \mathfrak{m}_{\nu'}$. If $\Gamma$ is not discrete, it is dense in $\mathbb{R}$, because it has rank one, and there is $c \in F$ with $0 < \nu(c) \le \nu'(y)$. If the step is immediate and $\Gamma = \mathbb{Z}\delta$, then $\Gamma' = \Gamma$, so $\nu'(y) \ge \delta = \nu(c)$ for some $c \in F$. In both cases $y = c \cdot (y/c) \in \mathfrak{m}_\nu\mathcal{O}'$. So $\mathcal{O}'/\mathfrak{m}_\nu\mathcal{O}' = \kappa'$, and $f = 1$ gives dimension $1 < p$. This is a contradiction.

3 implies 2. Residual case. Let $\beta \in \mathcal{O}'$ with $\bar\beta \notin \kappa$, and put $b = \beta^p \in \mathcal{O}$. If $\bar b = c^p$ with $c \in \kappa$, then $(\bar\beta - c)^p = 0$, so $\bar\beta = c \in \kappa$, which is false. So $\bar b \notin \kappa^p$, and $\beta \notin F$, so $F' = F(\beta)$. The proof of Proposition 14.10.11, parts 1 and 2, uses only $F' = F(\alpha)$, $\alpha^p = a \in \mathcal{O}$ and $\bar a \notin \kappa^p$. With $\beta$ and $b$ in place of $\alpha$ and $a$, it gives $\mathcal{O}' = \mathcal{O}[\beta]$.

Ramified case with $\Gamma = \mathbb{Z}\delta$. By Lemma 14.12.2, part 1, $\Gamma \subseteq \Gamma' \subseteq \frac{1}{p}\Gamma$, and $(\Gamma' : \Gamma) = p$, so $\Gamma' = \mathbb{Z}\frac{\delta}{p}$. Let $\beta \in F'$ with $\nu'(\beta) = \delta/p$. Then $\beta \notin F$, so each element of $F'$ is $\sum_{j < p} c_j\beta^j$ with $c_j \in F$. The values $\nu(c_j) + j\delta/p$ with $c_j \ne 0$ lie in distinct classes modulo $\Gamma$, so they are distinct, and $\nu'(\sum_j c_j\beta^j) = \min_j (\nu(c_j) + j\delta/p)$. If this is $\ge 0$, then $\nu(c_j) \ge -j\delta/p > -\delta$ for each $j$, and $\nu(c_j) \ge 0$, because $\nu(c_j) \in \mathbb{Z}\delta$. So $\mathcal{O}' = \mathcal{O}[\beta]$. $\square$

For the other steps of rank one, the ramified steps with a dense value group, the vector field has a fixed shape on $\mathcal{O}'$.

**Lemma 14.12.7 (the Euler field of a ramified step).** Assume $a \notin F^p$ and that the step is ramified. Let $\beta \in F'$ with $\gamma = \nu'(\beta) \notin \Gamma$, and put $E = \beta D'(\beta)^{-1}D'$.

1. For $c_0, \dots, c_{p-1} \in F$ we have $\nu'\big(\sum_j c_j\beta^j\big) = \min_j(\nu(c_j) + j\gamma)$, and $E\big(\sum_j c_j\beta^j\big) = \sum_j jc_j\beta^j$.
2. $E^p = E$, $E(\mathcal{O}') \subseteq \mathfrak{m}_{\nu'}$, and each derivation $G$ of $F'$ with $G(F) = 0$ is $G = \lambda E$ with $\lambda = G(\beta)/\beta$.
3. Assume that $\nu$ has rank one and that $\Gamma$ is not discrete. If $G(\mathcal{O}') \subseteq \mathcal{O}'$, then $\nu'(\lambda) \ge 0$ and $G(\mathcal{O}') \subseteq \mathfrak{m}_{\nu'}$.

Status: elementary.

Lean: the algebraic claims are `Singularity.T0InseparableDescent.eulerField_apply_sum` (part 1, the formula for $E$), `Singularity.T0InseparableDescent.iterate_eulerField` ($E^p = E$) and `Singularity.T0InseparableDescent.eq_mul_eulerField` ($G = \lambda E$) (tamnd/singularity-lean#1121), with `Singularity.T0InseparableDescent.eulerField` for $E$. They use only $F' = F(\beta)$, $D'(F) = 0$ and $D'(\beta) \ne 0$, and not the valuation. The proof of $E^p = E$ in Lean uses the formula of part 1 and $j^p = j$ in $\mathbb{F}_p$. The claims on $\nu'$, $E(\mathcal{O}') \subseteq \mathfrak{m}_{\nu'}$ and part 3 are not in Lean.

*Proof.* 1. The class of $\gamma$ generates $\Gamma'/\Gamma$, which has order $p$, so $j\gamma \in \Gamma$ only for $p \mid j$. So the values $\nu(c_j) + j\gamma$ with $c_j \ne 0$ and $0 \le j < p$ are distinct, and the value of the sum is the least of them. The formula for $E$ follows from $E(\beta) = \beta$ and $E(F) = 0$.

2. The map $E^p$ is a derivation of $F'$ that kills $F$ (proof of Proposition 14.10.10, part 2), so $E^p = cE$ for some $c \in F'$. Then $c\beta = E^p(\beta) = \beta$, so $c = 1$. Let $y = \sum_j c_j\beta^j \in \mathcal{O}'$. By part 1, $\nu(c_j) + j\gamma \ge 0$ for each $j$, and for $j \ge 1$ this value is not in $\Gamma$, so it is not $0$, and it is positive. By part 1 again, $\nu'(E(y)) = \min_{j \ge 1}(\nu(c_j) + j\gamma) > 0$, or $E(y) = 0$. The last claim is property 4 of the setting of Section 14.10, since $E(\beta) = \beta \ne 0$.

3. The group $\Gamma$ has rank one and is not discrete, so it is dense in $\mathbb{R}$, and so is the class $\gamma + \Gamma$. If $\nu'(\lambda) < 0$, choose $c \in F$ with $0 < \nu(c) + \gamma < -\nu'(\lambda)$. Then $c\beta \in \mathcal{O}'$ and $\nu'(G(c\beta)) = \nu'(\lambda c\beta) < 0$, which is false. So $\nu'(\lambda) \ge 0$, and part 2 gives $G(\mathcal{O}') = \lambda E(\mathcal{O}') \subseteq \mathfrak{m}_{\nu'}$. $\square$

So, for a ramified step with a dense value group, the Euler field $E$ is defined on $\mathcal{O}'$, it is of multiplicative type ($E^p = E$), and it vanishes at the valuation. Each vector field of the step that is defined on $\mathcal{O}'$ vanishes there. For an immediate step of rank one, Proposition 14.12.6 shows that no vector field of the step is both defined on $\mathcal{O}'$ and nonsingular at the valuation. In these two types Proposition 14.10.10, part 2, can still apply at a single model, but the vector field that it uses is not defined on $\mathcal{O}'$, so it is not defined on all models that dominate the given one.

### The monogenic steps

**Theorem 14.12.8 (the monogenic steps).** Assume $a \notin F^p$, that $\nu$ has rank one, and that the step is monogenic (Proposition 14.12.6), with $\beta$ as in Proposition 14.12.6: $\bar\beta \notin \kappa$ in the residual type, and $\nu'(\beta) = \delta/p$ in the ramified type with $\Gamma = \mathbb{Z}\delta$. Put $b = \beta^p \in \mathcal{O}$ and $E = E_\beta = D'(\beta)^{-1}D'$.

1. Let $A'$ be a model over $k'$ with $\beta \in A'$, and assume that $R'$ is regular. Then these are equivalent: (a) $R_0$ is regular; (b) $R' = R_0[\beta]$; (c) $E(R') \subseteq R'$; (d) the foliation ideal $M$ is principal.
2. Each model over $k'$ lies in a model $A'^\sharp$ over $k'$ with $\beta \in A'^\sharp$ and $E(A'^\sharp) \subseteq A'^\sharp$.
3. Let $Z \subseteq \mathcal{O}$ be finite. There is a uniformizing model over $k$ for $Z$ of $\nu$ if and only if there is a uniformizing model $A'$ over $k'$ for $Z$ of $\nu'$ with $\beta \in A'$ and $E(A') \subseteq A'$.

Status: elementary, given [Mat, Theorem 23.7 (i) and (ii)].

Lean: the equivalence of (b) and (c) in part 1 is `Singularity.T0InseparableDescent.stable_iff_exists_sum` (tamnd/singularity-lean#1121). The Lean form is for a subring $R'$ of $F'$ with $\beta \in R'$ and $\beta \notin F$, and it does not use the model, the regularity of $R'$ or the rank of $\nu$. Statement (b) is that each element of $R'$ is $\sum_{j < p} c_j\beta^j$ with $c_j \in R' \cap F$. The rest of the theorem is not in Lean.

*Proof.* We first show: (*) if $R_0$ is regular, $b \in R_0$, and $R_0[\beta]$ is taken inside $F'$, then $R_0[\beta]$ is a regular local ring. The elements $1, \beta, \dots, \beta^{p-1}$ are linearly independent over $F$, so $R_0[\beta] \cong R_0[X]/(X^p - b)$ is free over $R_0$. In the residual type, the image of $b$ in $\kappa(\mathfrak{m}_0) \subseteq \kappa$ is not a $p$-th power even in $\kappa$ (proof of Proposition 14.12.6), so the fibre $\kappa(\mathfrak{m}_0)[X]/(X^p - \bar b)$ is a field. So $R_0[\beta]$ is local with maximal ideal $\mathfrak{m}_0R_0[\beta]$, flat over $R_0$ with a regular closed fibre, and it is regular [Mat, Theorem 23.7 (ii)]. In the ramified type, $\nu(b) = \delta$ is the least positive value, and each element of $\mathfrak{m}_0^2$ has value at least $2\delta$, so $b \in \mathfrak{m}_0 \setminus \mathfrak{m}_0^2$. Choose a regular system of parameters $b, x_2, \dots, x_m$ of $R_0$. The fibre $\kappa(\mathfrak{m}_0)[X]/(X^p)$ is local, so $R_0[\beta]$ is local with maximal ideal $(\mathfrak{m}_0, \beta) = (\beta, x_2, \dots, x_m)$, because $b = \beta^p$. It is finite over $R_0$ and injective, so its dimension is $m$ [Mat, Section 9], and it is regular.

1. If $\beta \in A'$, then $b \in R' \cap F = R_0$. (c) implies (b): by (F2) with $B = R'$ and $x = \beta$, $R'$ is free over $R_0$ with the basis $1, \dots, \beta^{p-1}$. (b) implies (c): $E(R_0) = 0$ and $E(\beta) = 1$. (b) implies (a): $R'$ is then free over $R_0$, so flat, and Proposition 14.10.10, part 1, applies. (a) implies (b): by (*), $R_0[\beta]$ is a regular local ring, so it is a normal domain. Its fraction field is $F(\beta) = F'$. The ring $R'$ is integral over $R_0$, so over $R_0[\beta]$, and it lies in $F'$. So $R' \subseteq R_0[\beta] \subseteq R'$. (c) and (d): let $M_E = R'E(R') = D'(\beta)^{-1}M$. Then $R' \subseteq M_E$ because $E(\beta) = 1$, and $M_E \subseteq \mathcal{O}'$ because $E(\mathcal{O}') \subseteq \mathcal{O}'$. So the proof of Lemma 14.12.4, part 4, with $E$ in place of $D'$, shows that $M_E$ is principal if and only if $E(R') \subseteq R'$. And $M_E$ is principal if and only if $M$ is.

2. Let $A' = k'[g_1, \dots, g_t]$. Put $A'^\sharp = k'[\beta, E^j(\alpha), E^j(g_i) : 1 \le i \le t,\ 0 \le j \le p - 1]$. It is a finitely generated $k'$-algebra that contains $A'$, and it lies in $\mathcal{O}'$ because $E(\mathcal{O}') \subseteq \mathcal{O}'$. By (F1), $E^p = 0$. So $E$ maps each generator to a generator or to $0$ or to $1$. For $c = \sum_j c_j\alpha^j \in k'$ with $c_j \in k$ we have $E(c) = \sum_j jc_j\alpha^{j-1}E(\alpha) \in A'^\sharp$. By the Leibniz rule, $E(A'^\sharp) \subseteq A'^\sharp$.

3. Assume that $A'$ is as in the statement. Then Proposition 14.10.10, part 2, with $g = D'(\beta)^{-1}$ and $x = \beta$, shows that $A' \cap F$ is a uniformizing model over $k$ for $Z$. Conversely, let $\alpha = \sum_j e_j\beta^j$ with $e_j \in \mathcal{O}$ (Proposition 14.12.6). Let $A$ be a uniformizing model over $k$ for $Z \cup \{b, e_0, \dots, e_{p-1}\}$, with center $\mathfrak{q}$ and $R_0 = A_{\mathfrak{q}}$. Put $A' = A[\beta]$. It contains $\alpha$, so it is a finitely generated $k'$-algebra, with $\operatorname{Frac} A' = F'$ and $Z \subseteq A' \subseteq \mathcal{O}'$. The ring $A' \otimes_A R_0 = R_0[\beta]$ is local by (*), so as in the proof of Lemma 14.10.9, part 4, it is the local ring of $A'$ at its center, and it is regular by (*). Finally $E(A) = 0$ and $E(\beta) = 1$, so $E(A') \subseteq A'$. $\square$

**Corollary 14.12.9 (the inert case).** Assume that $\bar a \notin \kappa^p$. Then the step is residual, and Theorem 14.12.8 holds with $\beta = \alpha$, $b = a$ and $E = D'$, for $\nu$ of any rank. In this case:

1. For each finitely generated $k$-algebra $A$ with $\operatorname{Frac} A = F$ and $A \subseteq \mathcal{O}$, the ring $A$ is regular at its center if and only if $A \otimes_k k'$ is regular at its center.
2. For each model $A'$ over $k'$ with $R'$ regular, $R_0$ is regular if and only if $R' = R_0 \otimes_k k'$, if and only if $D'(R') \subseteq R'$, if and only if $M$ is principal.
3. For a finite set $Z \subseteq \mathcal{O}$, there is a uniformizing model over $k$ for $Z$ of $\nu$ if and only if there is a uniformizing model over $k'$ for $Z$ of $\nu'$ that is stable under $D'$. So the conclusion of the instance of $\mathrm{D}^{\mathrm{ins}}_n(p)$ for $\nu$ and $Z$ holds if and only if such a stable model exists. This is the converse of Proposition 14.10.11, part 4.

Status: elementary, given [Mat, Theorem 23.7 (i) and (ii)].

Lean: this statement is not in Lean.

*Proof.* We have $\bar\alpha \notin \kappa$ by Lemma 14.12.1, part 1, and $\alpha \in k' \subseteq A'$ for each model $A'$ over $k'$. The rank-one hypothesis in Theorem 14.12.8 is used only to choose $\beta$ through Proposition 14.12.6. With $\beta = \alpha$, the facts used are $\mathcal{O}' = \mathcal{O}[\alpha]$ and $D'(\mathcal{O}') \subseteq \mathcal{O}'$, which hold for any rank by Proposition 14.10.11, part 2. Also $R_0[\alpha] = R_0 \otimes_k k'$, because $k' = k[X]/(X^p - a)$ and $1, \dots, \alpha^{p-1}$ are linearly independent over $F$. So part 2 is Theorem 14.12.8, part 1, and part 3 is Theorem 14.12.8, part 3; in its proof one can take $e_1 = 1$ and the other $e_j = 0$, and then $A' = A \otimes_k k'$. For part 1, the map $A \to A \otimes_k k' = A[\alpha]$ is free, the ring $A_{\mathfrak{q}}[\alpha]$ is local with the field $\kappa(\mathfrak{q})[X]/(X^p - \bar a)$ as closed fibre, and it is the local ring of $A[\alpha]$ at its center. [Mat, Theorem 23.7 (i) and (ii)] give both directions. $\square$

So, in the inert case, Proposition 14.10.10, part 2, adds nothing to Proposition 14.10.8: at a model over $k'$, a scaled vector field is nonsingular at the center if and only if $D'$ itself maps the model into itself. The next example shows that a uniformizing model over $k'$ in the inert case need not be stable, so the open step is real. When $\kappa/k$ is separable, each step is inert, and Theorem 14.12.14 gives part 3 with a model over $k$ that is smooth at its center.

**Example 14.12.10 (an unstable uniformizing model in the inert case).** Let $k = \mathbb{F}_p(t)$, $a = t$, $\alpha = t^{1/p}$, $F = k(X, Y)$ with $X, Y$ algebraically independent, and let $\nu$ be the monomial valuation with $\nu(X) = 1$ and $\nu(Y) = \sqrt 2$. Then $\kappa = k$, so the step is inert (Lemma 14.12.1, part 2), and $\nu'$ is the monomial valuation of $F' = k'(X, Y)$ with the same weights. Put $f = XY/(X + \alpha Y) \in F'$.

1. $Y = fX/(X - \alpha f)$, so $F' = k'(X, f)$, and $X, f$ are algebraically independent over $k'$. The ring $A' = k'[X, f]$ is a polynomial ring, so it is regular. We have $\nu'(X + \alpha Y) = 1$ and $\nu'(f) = \sqrt 2$, so $A' \subseteq \mathcal{O}'$, with center $(X, f)$. So $A'$ is a uniformizing model over $k'$ for $Z = \{X\}$.
2. $D'(X) = 0$ and $D'(f) = -XY^2/(X + \alpha Y)^2 = -f^2/X$. So $M = R'(1, f^2/X) = X^{-1}(X, f^2)$, and the singular ideal is $J = (X, f^2)$, of height 2. By Corollary 14.12.9, part 2, $R_0 = R' \cap F$ is not regular. So $A' \cap F$ is not a uniformizing model, although $A'$ is one.
3. The ring $S' = k'[X, Y/X]$ is the base change of the polynomial ring $S = k[X, Y/X]$, and $S' \subseteq \mathcal{O}'$ because $\nu'(Y/X) = \sqrt 2 - 1 > 0$. We have $f = X \cdot (Y/X)/(1 + \alpha Y/X)$, and $1 + \alpha Y/X$ is not in the center $(X, Y/X)$ of $S'$. So the local ring of $S'$ at its center contains $R'$ and dominates it. The model $S'$ is stable under $D'$, and $S$ is a uniformizing model over $k$ for $Z$.

Status: elementary.

Lean: this statement is not in Lean.

So, even in the inert case, the hypothesis of $\mathrm{D}^{\mathrm{ins}}_n(p)$ gives models over $k'$ that do not descend, and one must move to another model. The example has $n = 2$, where $\mathrm{LU}(p, 2)$ holds. It shows the mechanism, not a new case.

### Examples of reduced type

**Example 14.12.11 (immediate and ramified steps of reduced type over $\mathbb{F}_p(t)$).** Let $k = \mathbb{F}_p(t)$, $a = t$, $\alpha = t^{1/p}$ and $k' = k(\alpha)$. The field $k$ is countable, and $k[[s]]$ is not, so the algebraic closure of $k(s)$ in $k((s))$ is countable, and $k[[s]]$ has elements that are algebraically independent over $k(s)$. The same holds for $k[[v^p]]$ inside $k'((v))$.

1. (Immediate.) Choose $\varphi, \psi_1, \psi_2 \in s\,k[[s]]$ algebraically independent over $k(s)$. Let $F = k(x, y, z_1, z_2)$ be the subfield of $k'((s))$ with $x = s$, $y = \alpha + \varphi$, $z_i = \psi_i$, and let $\nu$ be the restriction of the order in $s$. The elements $s, \varphi, \psi_1, \psi_2$ are algebraically independent over $k'$, because $k'(s)$ is algebraic over $k(s)$. So $x, y, z_1, z_2$ are algebraically independent over $k$, $F$ is purely transcendental of transcendence degree 4, $k$ is algebraically closed in $F$, and $t \notin F^p$. We have $\Gamma = \mathbb{Z}$, and $\kappa = k'$, because $\kappa \subseteq k'$ and $\bar y = \alpha$. So $\nu$ has rank one, $d = 0$, $r = 1$, and $\kappa/k$ is inseparable, so $\nu$ is of reduced type (Corollary 14.10.20). Since $\alpha \in \kappa$, the step is not inert. The field $F' = k'(x, \varphi, z_1, z_2)$ lies in $k'((s))$, so $\Gamma' = \mathbb{Z}$ and $\kappa' = k'$: the step is immediate. Over $k'$, $\nu'$ has $r = 1$, $\Gamma' = \mathbb{Z}$ and $\kappa' = k'$, so $(F', \nu')$ is in the complete case (Proposition 13.8.3, part 3), with a residue field that is separable over $k'$. By Proposition 13.11.8, part 3, $\nu'$ has local uniformization over $k'$. So the hypothesis of each instance of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ for $\nu$ holds. Proposition 13.11.8 does not apply to $\nu$ over $k$, because $\kappa/k$ is inseparable. Part 3 shows the conclusion directly. Since $\alpha = y - \varphi$ is a limit of the elements $y - \sum_{i \le m} \varphi_i x^i$ of $F$, where $\varphi = \sum_i \varphi_i s^i$, the element $\alpha$ lies in the completion of $F$. So $F'$ lies in the completion of $F$.
2. (Ramified.) Let $u = v^p$ in $k'((v))$, and choose $\psi_1, \psi_2, \psi_3 \in u\,k[[u]]$ algebraically independent over $k(u)$. Let $F = k(y, z_1, z_2, z_3) \subseteq k'((v))$ with $y = \alpha + v$ and $z_i = \psi_i$, and let $\nu$ be the restriction of the order in $v$. Then $y^p = t + u$. As in part 1, $y, z_1, z_2, z_3$ are algebraically independent over $k$ and $t \notin F^p$. The field $F$ lies in $L = k((u))(y)$, and each element of $L$ is $\sum_{j<p} c_jy^j$ with $c_j \in k((u))$. Let $\mu = \min_j \nu(c_j)$, attained at $j = m$. Then $\mu \in p\mathbb{Z}$, and the residue of $u^{-\mu/p}\sum_j c_jy^j$ is $\sum_j \bar c_j' \alpha^j$, where $c_j' = u^{-\mu/p}c_j \in k[[u]]$ and $\bar c_m' \ne 0$. The elements $1, \alpha, \dots, \alpha^{p-1}$ are linearly independent over $k$, so this residue is not $0$, and $\nu(\sum_j c_jy^j) = \mu \in p\mathbb{Z}$. So $\Gamma \subseteq p\mathbb{Z}$, and $\Gamma = p\mathbb{Z}$ because $\nu(y^p - t) = \nu(u) = p$. Also $\kappa \subseteq k'$, and $\kappa = k'$ because $\bar y = \alpha$. Then $F' = k'(v, z_1, z_2, z_3)$ has $\Gamma' = \mathbb{Z}$: the step is ramified, with $\Gamma$ discrete. Again $\nu$ is of reduced type, and $\nu'$ has local uniformization over $k'$ by Propositions 13.8.3, part 3, and 13.11.8, part 3. Here $\beta = v = y - \alpha$ has $\nu'(\beta) = 1 = \delta/p$ with $\delta = p$, and $D'(v) = -1$. So $E_\beta = -D'$, $\mathcal{O}' = \mathcal{O}[v]$, and $D'(\mathcal{O}') \subseteq \mathcal{O}'$, although the step is not inert. By Theorem 14.12.8, part 3, the instance for $Z$ holds if and only if some uniformizing model over $k'$ for $Z$ that contains $v$ is stable under $D'$. The model $k'[v, z_1, z_2, z_3] = k[y, z_1, z_2, z_3] \otimes_k k'$ is one for $Z \subseteq k[y, z_1, z_2, z_3]$.
3. (The conclusion holds in both parts.) In both parts, $\nu$ has local uniformization over $k$. We give the proof for part 1. For $N \ge 1$ let $\varphi_{\le N}$ and $\psi_{j, \le N}$ be the truncations of $\varphi$ and $\psi_j$ in degree at most $N$, which are polynomials over $k$. Put $y_N = y - \varphi_{\le N}(x)$, $v_N = (y_N^p - t)/x^{pN}$ and $z_j' = (z_j - \psi_{j, \le N}(x))/x^N$. Then $y_N - \alpha = \varphi - \varphi_{\le N}$, so $\nu(v_N) \ge p$, $\nu(z_j') \ge 1$, and $\bar y_N = \alpha$. Let $B_N = k[x, y_N, v_N, z_1', z_2'] \subseteq \mathcal{O}$. It contains $x, y, z_1, z_2$. The element $h = Y^p - t - X^{pN}V$ of $P = k[X, Y, V, Z_1, Z_2]$ is irreducible, because it has degree 1 in $V$ and its coefficients $-X^{pN}$ and $Y^p - t$ have no common factor. The kernel of $P \to B_N$ is a prime ideal of height 1 that contains $h$, so it is $hP$. The center of $B_N$ is the image of $\mathfrak{p} = (X, V, Z_1, Z_2, Y^p - t)$, a maximal ideal with residue field $k'$. These five elements are a regular system of parameters of $P_{\mathfrak{p}}$, and $h \equiv Y^p - t$ modulo $\mathfrak{p}^2$, so $h \notin \mathfrak{p}^2$ and $B_N$ is regular at its center. Now let $G \in k[x, y, z_1, z_2]$ with $G \ne 0$ and $\nu(G) = m$, and let $N > m$. Put $G_0 = G(x, y_N + \varphi_{\le N}(x), \psi_{1, \le N}(x), \psi_{2, \le N}(x)) \in k[x, y_N]$. Then $G - G_0 \in x^NB_N$, so $\nu(G_0) = m$. Write $G_0 = \sum_i r_i(y_N)x^i + x^{pN}v_NQ$ with $Q \in B_N$ and polynomials $r_i \in k[Y]$ of degree less than $p$; this is possible because $y_N^p - t = x^{pN}v_N$. If $r_i \ne 0$, then $r_i(\alpha) \ne 0$, so $\nu(r_i(y_N)x^i) = i$. Since $\nu(G_0) = m < pN$, we get $r_m \ne 0$ and $r_i = 0$ for $i < m$. So $G = x^m w$ with $w \in r_m(y_N) + xB_N$, and $w$ is a unit at the center. So for a finite $Z \subseteq \mathcal{O}$, written with numerators and denominators in $k[x, y, z_1, z_2]$, and $N$ larger than all their values, $Z$ lies in a localization $B_N[1/w_1 \cdots w_l]$ of $B_N$ at one element outside the center. This is a uniformizing model over $k$ for $Z$. In part 2 the same proof works with $A_N = k[y, w_1, w_2, w_3]$, $w_j = (z_j - \psi_{j, \le N}(u))/u^N$, which is a polynomial ring, and with $u = y^p - t$ in place of $x$.

Status: elementary, given Propositions 13.8.3 and 13.11.8 with their status. Part 3 is proved here in full.

Lean: this statement is not in Lean.

In part 2, $k(y)$ is dense in $F$, because $u = y^p - t$ and the $z_i$ are power series in $u$. So $(F, \nu)$ is in the complete case over $k$, but with $\kappa/k$ inseparable, which Corollary 14.10.20 keeps in the reduced type. We do not decide if $(F, \nu)$ in part 1 is in the complete case. Part 3 shows that these examples are not counterexamples, and that they do not test the hard part of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$. Their role is to show that each type of step occurs for a valuation of reduced type.

**Example 14.12.12 (one valuation, an inert step and an immediate step).** Let $k = \mathbb{F}_p(s, t)$, so $[k : k^p] = p^2$, and let $\sigma = s^{1/p}$ and $\tau = t^{1/p}$. As in Example 14.12.11, part 1, with $k(\tau)$ in place of $k'$, let $F = k(x, y, z_1, z_2) \subseteq k(\tau)((u))$ with $x = u$, $y = \tau + \varphi$ and $z_i = \psi_i$, where $\varphi, \psi_1, \psi_2 \in u\,k[[u]]$ are algebraically independent over $k(u)$, and let $\nu$ be the order in $u$. Then $\Gamma = \mathbb{Z}$, $\kappa = k(\tau)$, and $\nu$ is of reduced type.

1. The step $a = s$ is inert. Indeed $\kappa^p = \mathbb{F}_p(s^p, t^p)(t) = \mathbb{F}_p(s^p, t)$ does not contain $s$. Corollary 14.12.9 applies with $D_\sigma$, the vector field with $D_\sigma(\sigma) = 1$. The model $k(\sigma)[x, y, z_1, z_2]$ is stable under $D_\sigma$.
2. The step $a = t$ is immediate, as in Example 14.12.11, part 1.
3. After the inert step, over $k_1 = k(\sigma)$, the step $a = t$ is still not inert: the residue field of $F[k_1]$ contains $\tau$. This is Lemma 14.12.3 for the tower $k \subset k(\sigma) \subset k(\sigma, \tau)$ with $c = \tau$.

Status: elementary.

Lean: this statement is not in Lean.

So the order of the steps in the tower of Theorem 14.10.3 does not remove the immediate step.

### What is left of the inseparable descent

**Theorem 14.12.13 (the parts of the reduced inseparable descent).** Let $p$ be a prime. Split the instances of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ with $a \notin F^p$ by the type of the step. Let $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$ be the statement for the monogenic steps (residual, or ramified with $\Gamma$ discrete), and $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ the statement for the other steps (immediate, or ramified with $\Gamma$ not discrete).

1. $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ holds if and only if $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$ and $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ both hold.
2. The conclusion of an instance of $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$ for $Z$ holds if and only if $\nu'$ has a uniformizing model over $k'$ for $Z$ that contains $\beta$ and is stable under $E_\beta$ (Theorem 14.12.8). For an inert step, this is a uniformizing model stable under $D'$.
3. An instance of $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ for $Z$ holds if $\nu'$ has a uniformizing model over $k'$ for $Z$ whose foliation ideal at the center is principal (Lemma 14.12.4 and Proposition 14.10.10). At each uniformizing model $A'$ over $k'$ for $Z$, the ring $A' \cap F$ is a uniformizing model over $k$ for $Z$ if and only if the foliation ideal of $A'$ at the center is principal (Proposition 14.12.5). No vector field of the step is defined and nonsingular on $\mathcal{O}'$ (Proposition 14.12.6).
4. Both statements contain instances of reduced type in which $\nu'$ has local uniformization over $k'$ (Example 14.12.11). So neither statement is empty.

So Corollary 14.10.20, part 3, reads: $\mathrm{G}(p)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$ and $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$.

Status: part 1 is the trichotomy of Lemma 14.12.2 with Proposition 14.12.6. Parts 2 and 3 are Theorem 14.12.8, Lemma 14.12.4 and Propositions 14.10.10, 14.12.5 and 14.12.6. The equivalence at each model in part 3 uses the theorem of Kimura and Niitsuma [KN82] through Proposition 14.12.5. Part 4 is Example 14.12.11, with the status of Propositions 13.8.3 and 13.11.8. Both statements are open for each prime $p$. In the instances of Example 14.12.11 the conclusion holds too (Example 14.12.11, part 3), so part 4 gives no evidence against them.

Lean: this statement is not in Lean.

*Proof.* 1. By Lemma 14.12.2, each step is residual, ramified or immediate, and a valuation of reduced type has rank one. So each instance with $a \notin F^p$ is in exactly one of the two statements. The instances with $a \in F^p$ hold by the remark after Definition 14.10.2.

2. Theorem 14.12.8, part 3, and Corollary 14.12.9, part 3.

3. A uniformizing model with a principal foliation ideal satisfies the hypothesis of Proposition 14.10.10, part 2, by Lemma 14.12.4, part 2. The equivalence at each model is Proposition 14.12.5, parts 1 and 3. The last claim is Proposition 14.12.6, because the step is not monogenic.

4. Example 14.12.11, part 2, is an instance of the monogenic statement, and part 1 is an instance of the other one. $\square$

The smallest open forms that this section reaches are these. (Mono) For each instance of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ with a monogenic step and each finite $Z$, if $\nu'$ has a uniformizing model over $k'$ for $Z$, then some uniformizing model over $k'$ for $Z$ contains $\beta$ and is stable under $E_\beta$. (Sing) For each instance with a step that is not monogenic and each finite $Z$, if $\nu'$ has a uniformizing model over $k'$ for $Z$, then some uniformizing model over $k'$ for $Z$ has a principal foliation ideal at the center. (Mono) is equivalent to $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$, by Theorem 14.12.8, part 3. (Sing) implies $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$. By Proposition 14.12.5, (Sing) is equivalent to this statement: for each such instance and each finite $Z$, if $\nu'$ has a uniformizing model over $k'$ for $Z$, then some uniformizing model $A'$ over $k'$ for $Z$ has a ring of constants $A' \cap F$ that is a uniformizing model over $k$. We do not know if $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ implies (Sing). The conclusion of an instance gives a uniformizing model $A$ over $k$ for $Z$, and we do not know how to find a uniformizing model over $k'$ for $Z$ whose ring of constants is regular at its center. The ring $A \otimes_k k'$ need not be regular (Example 14.10.12).

Section 14.20 tests the form of (Mono) with $D'$ in place of $E_\beta$. By Proposition 14.20.13, a uniformizing model over $k'$ that is stable under $D'$ exists exactly when some uniformizing model over $k$ stays regular after the base change to $k'$. Example 14.20.14 gives a valuation of reduced type with a residual step and $\bar a \in \kappa^p$ for which no such model exists for a set $Z$ of two elements, while (Mono) holds. So (Mono) needs $E_\beta$, and (Mono) and (Sing) stay open.

### Separable residue fields and smooth centers

When $\kappa/k$ is separable, every step is inert (Lemma 14.10.22), so Corollary 14.12.9 applies to every step of every tower. Two more facts hold on this class. Regular centers are the same as smooth centers, and the descent can be read off from local coordinates. This subsection proves note 32, Theorem 4.6 (b) and (c), and Proposition 4.8. Volume 10, Theorem 7.3.8 and Proposition 7.3.10, give the same results in the language of the saturated derivation.

Let $A$ be a finitely generated $k$-algebra and $\mathfrak{q}$ a prime ideal of $A$. We say that $A$ is *smooth over $k$ at $\mathfrak{q}$* if $A_g$ is a smooth $k$-algebra for some $g \in A \setminus \mathfrak{q}$. A smooth $k$-algebra stays smooth after each base change of the field $k$, and the local rings of a smooth algebra over a field are regular. If $\kappa(\mathfrak{q})$ is separable over $k$, then $A$ is smooth over $k$ at $\mathfrak{q}$ if and only if $A_{\mathfrak{q}}$ is regular [Stacks, Tag 00TV] [U for the tag].

**Theorem 14.12.14 (separable residue fields).** Assume that $\kappa/k$ is separable. Here we do not assume $a \notin F^p$.

1. $a \notin F^p$, the step is inert, $\kappa' = \kappa \otimes_k k'$, and $\kappa'$ is separable over $k'$. Each step of each tower as in Lemma 14.12.3 is inert, so the hypothesis of Lemma 14.12.3 never holds for $\nu$.
2. Let $A$ be a finitely generated $k$-algebra with $\operatorname{Frac} A = F$ and $A \subseteq \mathcal{O}$, with center $\mathfrak{q} = \mathfrak{m}_\nu \cap A$. Then $A_{\mathfrak{q}}$ is regular if and only if $A$ is smooth over $k$ at $\mathfrak{q}$. The same holds for models over $k'$ of $\nu'$. So, for this class of valuations, local uniformization with regular centers and local uniformization with smooth centers are the same statement.
3. Let $Z \subseteq \mathcal{O}$ be finite. The following are equivalent. (a) There is a uniformizing model over $k$ for $Z$ of $\nu$. (b) There is a uniformizing model over $k$ for $Z$ of $\nu$ that is smooth over $k$ at its center. For each such model $A$, the ring $A \otimes_k k'$ is a uniformizing model over $k'$ for $Z$ of $\nu'$ that is stable under $D'$. (c) There is a uniformizing model over $k'$ for $Z$ of $\nu'$ that is stable under $D'$. (d) There is a uniformizing model over $k'$ for $Z$ of $\nu'$ whose foliation ideal at the center is principal, that is, whose singular ideal is $J = R'$.

So, for this class, the conclusion of an instance of $\mathrm{D}^{\mathrm{ins}}_n(p)$ holds if and only if $\nu'$ has a uniformizing model over $k'$ for $Z$ that is stable under the vector field $D'$. In the language of Section 14.10, this is local uniformization that is equivariant for the infinitesimal group scheme of the step.

Status: part 1 is Lemma 14.10.22 and Lemma 14.12.1, part 2. Part 2 is a consequence of [Stacks, Tag 00TV] [U for the tag]. Part 3 is elementary, given part 2, Proposition 14.10.10 and Lemma 14.12.4. It is also a case of Corollary 14.12.9, part 3. This is note 32, Theorem 4.6.

Lean: the inert claim of part 1 is `Singularity.T0InseparableDescent.inert_of_isSeparable` (Lemma 14.12.1, part 2). The rest of part 1 is planned in tamnd/singularity-lean#1291. Parts 2 and 3 are not in Lean.

*Proof.* 1. Lemma 14.10.22, parts 2 and 4. In a tower as in Lemma 14.12.3, each field $\kappa_i$ is separable over $L_i$, by Lemma 14.10.22, part 2, and induction. So each step is inert. By Lemma 14.12.3, the hypothesis of that lemma fails.

2. The field $\kappa(\mathfrak{q})$ is a subfield of $\kappa$ that contains $k$. A subfield of a separable extension is separable, so $\kappa(\mathfrak{q})$ is separable over $k$, and the criterion before the statement applies. For a model over $k'$, the residue field of its center is a subfield of $\kappa'$, which is separable over $k'$ by part 1.

3. (a) implies (b). By part 2, a uniformizing model over $k$ is smooth over $k$ at its center. Let $A$ be such a model and put $A' = A \otimes_k k' = A[\alpha]$. It is a finitely generated $k'$-algebra with $\operatorname{Frac} A' = F'$ and $Z \subseteq A \subseteq A' \subseteq \mathcal{O}'$, because $\alpha$ is integral over $k \subseteq \mathcal{O}'$. Let $g \in A \setminus \mathfrak{q}$ with $A_g$ smooth over $k$. Then $A'_g = A_g \otimes_k k'$ is smooth over $k'$, and $g$ does not lie in the center $\mathfrak{q}'$ of $\nu'$ on $A'$, because $\mathfrak{q}' \cap A = \mathfrak{q}$. So $A'_{\mathfrak{q}'}$ is a local ring of a smooth $k'$-algebra, and it is regular. So $A'$ is a uniformizing model over $k'$ for $Z$. It is stable under $D'$, because $D'(A) = 0$, $D'(\alpha) = 1$ and the Leibniz rule.

(b) implies (c). This is the second sentence of (b).

(c) implies (d). If $D'(A') \subseteq A'$, then $D'(R') \subseteq R'$ by the quotient rule, so $M = R' + R'D'(R') = R'$ is principal.

(d) implies (a). By Lemma 14.12.4, part 2, there are $g$ and $x$ as in Proposition 14.10.10, part 2. That proposition shows that $R_0$ is regular, and by Lemma 14.10.9, $A' \cap F$ is a uniformizing model over $k$ for $Z$. $\square$

The implication from (d) to (a) does not use the theorem of Kimura and Niitsuma. Corollary 14.12.9, part 1, gives (a) implies (c) for every inert step, by another argument: $A$ is regular at its center if and only if $A \otimes_k k'$ is. The new content of part 3 is the smooth model in (b), which part 2 provides.

**Proposition 14.12.15 (a coordinate criterion).** Let $A'$ be a uniformizing model over $k'$ for $Z$ of $\nu'$, with center $\mathfrak{q}'$, and assume that $A'$ is smooth over $k'$ at $\mathfrak{q}'$. This holds when $\kappa/k$ is separable, by Theorem 14.12.14, part 2.

1. Assume that there are $t_1, \dots, t_n \in A' \cap F$ such that $dt_1, \dots, dt_n$ is a basis of the $\kappa(\mathfrak{q}')$-vector space $\Omega_{A'/k'} \otimes_{A'} \kappa(\mathfrak{q}')$. Then $D'(R') \subseteq R'$, and $A' \cap F$ is a uniformizing model over $k$ for $Z$ of $\nu$.
2. Assume that $\kappa/k$ is separable. Then $\nu$ has a uniformizing model over $k$ for $Z$ if and only if there are $A'$ and $t_1, \dots, t_n$ as in part 1.
3. If $\kappa(\mathfrak{q}') = k'$, then the hypothesis of part 1 holds if and only if $R'$ has a regular system of parameters $t_1 - c_1, \dots, t_n - c_n$ with $t_i \in A' \cap F$ and $c_i \in k'$.

Status: elementary, given Proposition 14.10.10, Theorem 14.12.14 and two standard facts on étale maps [Stacks] [U for the tags]. This is note 32, Proposition 4.8.

Lean: this statement is not in Lean.

*Proof.* 1. Let $P = k'[T_1, \dots, T_n]$ be a polynomial ring, and let $P \to A'$ map $T_i$ to $t_i$. The algebra $A'$ is smooth over $k'$ at $\mathfrak{q}'$ of relative dimension $n = \operatorname{trdeg}_{k'} F'$, so $\Omega_{A'/k'}$ is free of rank $n$ near $\mathfrak{q}'$. The map $\Omega_{P/k'} \otimes_P A' \to \Omega_{A'/k'}$ sends $dT_i$ to $dt_i$. It is an isomorphism after $\otimes \kappa(\mathfrak{q}')$, so, by Nakayama's lemma, it is an isomorphism near $\mathfrak{q}'$. A map of smooth $k'$-algebras that induces an isomorphism of differentials at a point is étale at that point [Stacks]. So $R'$ is a localization of an étale $P$-algebra. In particular $t_1, \dots, t_n$ are algebraically independent over $k'$, and $F'$ is a finite separable extension of $k'(t_1, \dots, t_n)$.

Let $\delta_P$ be the derivation of $P$ that is the derivation $d/d\alpha$ of $k' = k[X]/(X^p - a)$ on the coefficients and kills each $T_i$. It is a $k$-derivation with $\delta_P(\alpha) = 1$. A $k$-derivation of $P$ into $R'$ extends to a $k$-derivation of each localization of an étale $P$-algebra, because such an algebra is formally étale over $P$ [Stacks]. Let $\delta$ be the extension of $\delta_P$ to $R'$, and extend it to $F' = \operatorname{Frac} R'$ by the quotient rule. The derivations $\delta$ and $D'$ of $F'$ agree on $k' = k(\alpha)$, since both are $k$-derivations with value $1$ at $\alpha$, and on each $t_i$, since $\delta(t_i) = 0$ and $D'(t_i) = 0$ because $t_i \in F$. So they agree on $k'(t_1, \dots, t_n)$. A derivation of a field extends in at most one way to a separable algebraic extension, so $\delta = D'$ on $F'$. So $D'(R') = \delta(R') \subseteq R'$. Then $D'(A') \subseteq R'$ and $D'(\alpha) = 1$, so Proposition 14.10.10, part 2, with $g = 1$ and $x = \alpha$, shows that $R_0$ is regular. By Lemma 14.10.9, $A' \cap F$ is a uniformizing model over $k$ for $Z$.

2. If $A'$ and the $t_i$ exist, part 1 gives the model over $k$. Conversely, let $A$ be a uniformizing model over $k$ for $Z$, with center $\mathfrak{q}$. By Theorem 14.12.14, part 2, $A$ is smooth over $k$ at $\mathfrak{q}$. So $\Omega_{A/k} \otimes_A \kappa(\mathfrak{q})$ has dimension $n$, and it is spanned by the elements $db$ with $b \in A$. Choose $t_1, \dots, t_n \in A$ such that $dt_1, \dots, dt_n$ is a basis. Put $A' = A \otimes_k k'$. By Theorem 14.12.14, part 3, $A'$ is a uniformizing model over $k'$ for $Z$, and it is smooth over $k'$ at its center $\mathfrak{q}'$. We have $\Omega_{A'/k'} = \Omega_{A/k} \otimes_A A'$, so $\Omega_{A'/k'} \otimes_{A'} \kappa(\mathfrak{q}') = (\Omega_{A/k} \otimes_A \kappa(\mathfrak{q})) \otimes_{\kappa(\mathfrak{q})} \kappa(\mathfrak{q}')$, and $dt_1, \dots, dt_n$ is a basis of it. Also $t_i \in A \subseteq A' \cap F$.

3. Let $\kappa(\mathfrak{q}') = k'$. Then $\mathfrak{q}'$ is a maximal ideal, $R'$ has dimension $n$, and the map $\mathfrak{q}'/\mathfrak{q}'^2 \to \Omega_{A'/k'} \otimes_{A'} k'$, $b \mapsto db$, is an isomorphism, because the center is a $k'$-rational point. For $t_i \in A'$ let $c_i \in k'$ be the residue of $t_i$. Then $t_i - c_i \in \mathfrak{q}'$ and $d(t_i - c_i) = dt_i$. So $dt_1, \dots, dt_n$ is a basis if and only if the classes of $t_1 - c_1, \dots, t_n - c_n$ form a basis of $\mathfrak{q}'/\mathfrak{q}'^2$, that is, if and only if they form a regular system of parameters of $R'$. $\square$

So, for separable residue fields, the inseparable descent asks for a uniformizing model over $k'$ whose local coordinates at the center can be chosen in $F$. The next example shows a uniformizing model over $k'$ without such coordinates and one with them.

**Example 14.12.16 (coordinates in Example 14.12.10).** In Example 14.12.10, $\kappa = k$, so $\kappa/k$ is separable.

1. The model $A' = k'[X, f]$ is smooth over $k'$, and its center $(X, f)$ is $k'$-rational. There are no $t_1, t_2 \in A' \cap F$ such that $t_1 - c_1, t_2 - c_2$ is a regular system of parameters of $R'$ for some $c_1, c_2 \in k'$. The coordinates $X, f$ of $A'$ at the center are not both in $F$.
2. The model $S' = k'[X, Y/X]$ has the coordinates $t_1 = X$ and $t_2 = Y/X$ in $S' \cap F$ at its $k'$-rational center $(X, Y/X)$. Proposition 14.12.15, part 1, applies to it, and it gives the uniformizing model $S' \cap F = k[X, Y/X]$ over $k$.

Status: elementary.

Lean: this statement is not in Lean.

*Proof.* 1. A polynomial ring over $k'$ is smooth, and $A'/(X, f) = k'$. If such $t_1, t_2$ existed, then Proposition 14.12.15, parts 3 and 1, would show that $A' \cap F$ is a uniformizing model over $k$. This contradicts Example 14.12.10, part 2. Since $f \notin F$, the coordinates $X, f$ are not both in $F$.

2. The ring $S'$ is a polynomial ring over $k'$ in $X$ and $Y/X$, and $S'/(X, Y/X) = k'$. The elements $X$ and $Y/X$ lie in $F$, and they form a regular system of parameters at the center. So Proposition 14.12.15, parts 3 and 1, applies. The ring $S' \cap F$ is $k[X, Y/X]$, because $S' = k[X, Y/X] \otimes_k k'$ is free over $k[X, Y/X]$ with the basis $1, \alpha, \dots, \alpha^{p-1}$, and these elements are linearly independent over $F$. $\square$

### Exercises

1. Prove the inequality $ef \le p$ of Lemma 14.12.2 without the fundamental inequality. Hint: if $y_1, \dots, y_f \in \mathcal{O}'$ have residues that are linearly independent over $\kappa$, and $\gamma_1, \dots, \gamma_e \in F'^\times$ have values in distinct classes modulo $\Gamma$, show that the $ef$ elements $y_i\gamma_j$ are linearly independent over $F$.
2. In Example 14.12.10, let $p = 2$. Show that the model of Proposition 14.10.11, part 3, built from $A' = k'[X, f]$ is $A'^\sharp = k'[X, f, f^2/X]$, that $A'^\sharp \cong k'[U, V, W]/(V^2 - UW)$, and that $A'^\sharp$ is not regular at its center. So the stable hull of a uniformizing model need not be uniformizing. Hint: $D'(f^2/X) = 2fD'(f)/X = 0$; the three generators have positive values.
3. In Lemma 14.12.7, show that the kernel of $E$ on $\mathcal{O}'$ is $\mathcal{O}$, and that $E$ acts on $\sum_j c_j\beta^j$ with the eigenvalue $j$ on the $j$-th term. Deduce that $\mathcal{O}'$ is the direct sum of the $\mathcal{O}$-modules $\mathcal{O}' \cap F\beta^j$. Hint: the eigenvalues $0, 1, \dots, p - 1$ are distinct in $\mathbb{F}_p$.
4. Let $K$ be a field of characteristic $p \ge 5$. Show that $B = K[Y, W]/(YW, Y^{p-2} - W^2)$ is a local ring of dimension $p$ over $K$ with $\dim \mathfrak{n}/\mathfrak{n}^2 = 2$, so that it is not generated by one element. Show that $b^p \in K$ for each $b \in B$. So the elementary proof in the remark after Proposition 14.12.5 does not extend to $p \ge 5$. By Proposition 14.12.5, such a ring is not the fibre $B$ at a uniformizing model $A'$ over $k'$ with $R_0$ regular. Hint: a basis is $1, Y, \dots, Y^{p-2}, W$.
5. Show directly that, for an immediate step of rank one, $\mathcal{O}' \ne \mathcal{O}[y]$ for each $y \in \mathcal{O}'$. Hint: $\mathfrak{m}_\nu\mathcal{O}' = \mathfrak{m}_{\nu'}$.
6. In Example 14.12.11, part 2, show that $k[y, z_1, z_2, z_3] \otimes_k k'$ is regular, although $k'$ is purely inseparable over $k$, and compare with Example 14.10.12. Hint: $k'[y] = k'[v]$.
7. Let $\kappa/k$ be separable and $\nu$ of any rank. Show that each step of each tower as in Lemma 14.12.3 is inert. Hint: by induction and the proof of Lemma 14.12.3, $\kappa_{i-1} \cong \kappa \otimes_k L_{i-1}$, which is separable over $L_{i-1}$; then use Lemma 14.12.1, part 2, over $L_{i-1}$. This is a case of Lemma 14.10.22, part 4.

### What this section does not prove

- It does not prove $\mathrm{D}^{\mathrm{ins}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, or either part of Theorem 14.12.13, for any prime $p$. It does not prove the inert case: Corollary 14.12.9 is an equivalence with the existence of a stable uniformizing model, and we know no way to produce one from the hypothesis.
- It does not prove a converse of Proposition 14.10.10, part 2, for an instance. Proposition 14.12.5 proves the converse at each uniformizing model over $k'$, with the theorem of Kimura and Niitsuma. But the hypothesis of an instance gives a uniformizing model over $k'$, the conclusion asks for one over $k$, and we do not know how to choose a model over $k'$ whose ring of constants is regular. Theorem 14.12.8 gives the converse for an instance when the step is monogenic, with $E_\beta$ in place of a scaled $D'$.
- It does not decide if a residual step with $\bar a \in \kappa^p$ occurs for a valuation of reduced type. Example 14.20.14 shows that one occurs. It does not decide if an immediate step of reduced type with $\alpha$ outside the completion of $F$ occurs. It does not use the finer classification of immediate extensions of degree $p$ into dependent and independent defect.
- It does not decide if the valuation of Example 14.12.11, part 1, is in the complete case over $k$. It does not give an instance of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ whose conclusion is unknown and whose hypothesis is known: in the examples of this section the conclusion can be checked directly.
- It gives no method to make a model stable under $E_\beta$, or to make its foliation ideal principal, by blowups.

### Status

- Lemmas 14.12.1, 14.12.2, 14.12.3, 14.12.4 and 14.12.7, Propositions 14.12.5 and 14.12.6, Theorem 14.12.8 and Corollary 14.12.9 are elementary, given the results of Section 14.10 and the classical results they cite. They are proved here in full. Proposition 14.12.5 uses the theorem of Kimura and Niitsuma [KN82, Theorem] in the implication 1 to 2, and its other implications are elementary. Parts of them are close to the classical theory of purely inseparable descent and of $p$-closed foliations. We claim only the form given here.
- Examples 14.12.10, 14.12.11 and 14.12.12 are elementary, given Propositions 13.8.3 and 13.11.8 with their status.
- Theorem 14.12.13 is a reformulation. Its two statements are open for each prime $p$.
- Theorem 14.12.14 and Proposition 14.12.15 are proved here, given Lemma 14.10.22, Proposition 14.10.10, Lemma 14.12.4 and the facts on smooth and étale algebras that they cite from [Stacks] [U for the tags]. They are note 32, Theorem 4.6 (b) and (c), and Proposition 4.8, of the research notes. Volume 10, Theorem 7.3.8 and Proposition 7.3.10, give shorter forms. Example 14.12.16 is elementary.
- Lemma 14.12.1, part 2, and Lemma 14.12.4, part 2, are in Lean (tamnd/singularity-lean#1121), with the names in their Lean lines. The inert claim of Theorem 14.12.14, part 1, is Lemma 14.12.1, part 2; the rest of part 1 is planned in tamnd/singularity-lean#1291. The other statements of this section are not in Lean. Good targets are Proposition 14.12.6, the implication 1 to 2, which is `Singularity.T0GroundRoutes.free_of_slice` applied to the valuation ring, Lemma 14.12.7, part 2, and Theorem 14.12.8, part 1, the implications between (b) and (c).

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, through Proposition 13.11.8, part 3, in Example 14.12.11.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Section 7, a finite flat module over a local ring is free, in the remark after Proposition 14.12.5; Section 9, the theorems of Cohen-Seidenberg, in Theorem 14.12.8; Section 14, the graded ring of a regular local ring, in the remark after Proposition 14.12.5; Theorem 20.3, a regular local ring is factorial, in Lemma 14.12.4; Theorem 23.7 (i) and (ii), the descent and the ascent of regularity along a flat local homomorphism, in Theorem 14.12.8 and Corollary 14.12.9.
- [KN82] T. Kimura and H. Niitsuma, On Kunz's conjecture, J. Math. Soc. Japan 34 (1982), 371-378. Used: the Theorem of Section 3 (a regular local ring of characteristic $p$ that is a finite module over a regular subring that contains its $p$-th powers has a $p$-basis over that subring), in Proposition 14.12.5, the implication 1 to 2. The definition of a $p$-basis is the one of Section 1 of [KN82], and a local ring there is noetherian.
- [Stacks] The Stacks project. Used: for a finitely generated $k$-algebra and a prime ideal whose residue field is separable over $k$, smooth at the prime is the same as regular at the prime, which we cite as Tag 00TV, in Theorem 14.12.14, part 2; a map of smooth algebras that is an isomorphism on differentials at a point is étale there, and an étale algebra is formally étale, in Proposition 14.12.15. We could not check the tags for this edition, so they are marked [U].
- [Eke87] T. Ekedahl, Foliations and inseparable morphisms, in Algebraic Geometry, Bowdoin 1985, Proc. Sympos. Pure Math. 46, Part 2, Amer. Math. Soc. (1987). Cited in the remark after Proposition 14.12.5, and not used in a proof.
- The fundamental inequality is Volume 3, Theorem 3.1.2. The trichotomy of Lemma 14.12.2 is the classical one for an extension of prime degree. Here the residue field $\kappa$ is not perfect, and that is why the residual type occurs.
