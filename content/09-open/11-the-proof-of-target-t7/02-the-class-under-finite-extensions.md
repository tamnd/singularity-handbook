---
title: The class under finite extensions
nodes: []
sources: [Mat, AM69, Kuh-book, KK05]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The class under finite extensions

The reduction of Section 11.1 moves along a tower of fields. It goes down from $F$ to a subfield $K_0$ of finite index, and then up again by steps of degree $p$. Each field of the tower must lie in the class $\mathcal{C}(n, k)$, and in the same cell as $F$. Otherwise the hypothesis on one cell would not apply to the steps. This section proves that the class and each cell are closed under finite extensions and under subfields of finite index. The proofs are elementary. They use the transcendence degree, the inequality $ef \le [L : K]$, a few facts on groups of finite index and the dimension formula. We prove each of these facts, except the dimension formula and the structure of finitely generated abelian groups. At the end we use the closure to prove Target T7 in the cell 3 from Target T1.

### The setting

We keep the setting of Section 11.1. So $k$ is algebraically closed of characteristic $p$. For an extension of valued fields $(L, w)/(K, v)$, that is, a field extension $L/K$ with a valuation $w$ of $L$ whose restriction to $K$ is $v$, the *ramification index* is $e(L/K) = (\Gamma_L : \Gamma_K)$, and the *residue degree* is $f(L/K) = [Lw : Kv]$ (Volume 3, Definition 2.1.1). Each of them can be infinite a priori.

### Transcendence bases and the inequality $ef \le [L : K]$

**Lemma 11.2.1 (transcendence bases and finite generation).** Let $F/k$ be a function field of transcendence degree $n$.

1. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Then $M/k$ is a function field of transcendence degree $n$.
2. Let $L/F$ be a finite extension. Then $L/k$ is a function field of transcendence degree $n$.

Lean: `Singularity.T7ClassClosure.isFunctionField_of_finiteDimensional` and `Singularity.trdeg_eq_of_finiteDimensional` (part 2), with no open Prop. `Singularity.trdeg_eq_of_finiteDimensional` also gives the transcendence degree $n$ in part 1. The finite generation of $M/k$ in part 1 is not in Lean.

Status: elementary. We give the proof.

*Proof.* Part 1. Let $t_1, \dots, t_m \in M$ be a transcendence basis of $M/k$. The field $F$ is finite over $M$, so it is algebraic over $M$, and $M$ is algebraic over $k(t)$. So $F$ is algebraic over $k(t)$. The elements $t_1, \dots, t_m$ are algebraically independent over $k$, so they form a transcendence basis of $F/k$, and $m = n$. Write $F = k(c_1, \dots, c_l)$. Each $c_j$ is algebraic over $k(t)$, so $F = k(t)(c_1, \dots, c_l)$ is finite over $k(t)$. The field $M$ is a $k(t)$-subspace of $F$, so it has a finite basis $e_1, \dots, e_d$ over $k(t)$. Then $M = k(t_1, \dots, t_n, e_1, \dots, e_d)$, and $M/k$ is finitely generated.

Part 2. Let $d_1, \dots, d_h$ be a basis of $L$ over $F$. Then $L = k(c_1, \dots, c_l, d_1, \dots, d_h)$ is finitely generated over $k$. The field $L$ is algebraic over $F$, so a transcendence basis of $F/k$ is a transcendence basis of $L/k$. $\square$

**Lemma 11.2.2 (the inequality $ef \le [L : K]$).** Let $(L, w)/(K, v)$ be an extension of valued fields with $[L : K] = d$ finite. Then $e(L/K)$ and $f(L/K)$ are finite, and $e(L/K)f(L/K) \le d$.

Lean: `Singularity.card_quotient_mul_finrank_residueField_le_finrank`

Status: classical. It is Volume 3, Corollary 2.1.3. We give the proof, because it is short.

*Proof.* Let $x_1, \dots, x_m \in L^\times$ have values in $m$ distinct cosets of $\Gamma_K$ in $\Gamma_L$. Let $y_1, \dots, y_{m'} \in \mathcal{O}_w$ have residues $\bar{y}_1, \dots, \bar{y}_{m'}$ that are linearly independent over $Kv$. We show that the $mm'$ elements $x_iy_j$ are linearly independent over $K$. Then $mm' \le d$. Since $m$ can be any number up to $e(L/K)$ and $m'$ any number up to $f(L/K)$, both are finite and $e(L/K)f(L/K) \le d$.

Let $c_{ij} \in K$, not all zero, and let $z = \sum_{i,j}c_{ij}x_iy_j$. For each $i$ let $s_i = \sum_jc_{ij}y_j$. Assume that some $c_{ij}$ with this $i$ is not zero. Choose $j_0$ such that $v(c_{ij_0})$ is least among the $v(c_{ij})$, and let $c = c_{ij_0}$. Then $s_i/c = \sum_j(c_{ij}/c)y_j$, and each $c_{ij}/c$ lies in $\mathcal{O}_v$. The residue of $s_i/c$ is $\sum_j\overline{c_{ij}/c}\,\bar{y}_j$. The coefficient of $\bar{y}_{j_0}$ is $1$, and the $\bar{y}_j$ are linearly independent, so this residue is not zero. So $w(s_i/c) = 0$, and $w(s_i) = v(c) \in \Gamma_K$. Thus $w(x_is_i) = w(x_i) + v(c)$ lies in the coset $w(x_i) + \Gamma_K$. These cosets are distinct for distinct $i$. So the nonzero terms of $z = \sum_ix_is_i$ have pairwise distinct values. The value of a sum of terms with pairwise distinct values is the least of them. So $w(z)$ is finite, and $z \ne 0$. $\square$

### Groups of finite index

**Lemma 11.2.3 (groups of finite index).** Let $G$ be a torsion-free abelian group, and let $H \subseteq G$ be a subgroup of finite index $e$.

1. $eG \subseteq H$, and $\operatorname{rr}H = \operatorname{rr}G$.
2. $G$ is finitely generated if and only if $H$ is finitely generated. If $G$ is finitely generated of rational rank $r$, then $G \cong \mathbb{Z}^r$ and $H \cong \mathbb{Z}^r$.
3. If $\operatorname{rr}G$ is finite, then $\dim_{\mathbb{F}_p}G/pG \le \operatorname{rr}G$.
4. If $\operatorname{rr}G$ is finite, then $\dim_{\mathbb{F}_p}H/pH = \dim_{\mathbb{F}_p}G/pG$.
5. Let $G$ be ordered. Then $G$ is archimedean if and only if $H$ is archimedean, and $G \ne 0$ if and only if $H \ne 0$. So a valuation with the value group $G$ has rank one if and only if its restriction with the value group $H$ has rank one.

This statement is not in Lean.

Status: elementary. Parts 1, 2 and 5 are in Lemma 2.8.2 with short proofs. Parts 3 and 4 are new in this handbook. We give all the proofs.

*Proof.* Part 1. The group $G/H$ has order $e$, so $e(x + H) = 0$ for each $x \in G$, that is, $ex \in H$. A family of elements of $H$ that is linearly independent over $\mathbb{Z}$ is a family of elements of $G$ with the same property. So $\operatorname{rr}H \le \operatorname{rr}G$. Let $x_1, \dots, x_m \in G$ be linearly independent over $\mathbb{Z}$. Then $ex_1, \dots, ex_m$ lie in $H$, and they are linearly independent: a relation $\sum_in_iex_i = 0$ is the relation $\sum_i(n_ie)x_i = 0$, so each $n_ie = 0$ and each $n_i = 0$. So $\operatorname{rr}G \le \operatorname{rr}H$.

Part 2. A subgroup of a finitely generated abelian group is finitely generated, because $\mathbb{Z}$ is a Noetherian ring [AM69, Proposition 6.5]. If $H$ is finitely generated, then $G$ is generated by the generators of $H$ and by one element of each of the $e$ cosets of $H$. A finitely generated torsion-free abelian group is free, and its rank is its rational rank. This is the structure theorem for finitely generated abelian groups. Part 1 gives the same rational rank for $H$.

Part 3. Let $x_1, \dots, x_m \in G$ have classes in $G/pG$ that are linearly independent over $\mathbb{F}_p$. We show that $x_1, \dots, x_m$ are linearly independent over $\mathbb{Z}$. Then $m \le \operatorname{rr}G$. Assume that $\sum_in_ix_i = 0$ with integers $n_i$, not all zero. Let $g$ be the greatest common divisor of the $n_i$, and let $n_i = gn_i'$. Then $g\sum_in_i'x_i = 0$, and $G$ is torsion-free, so $\sum_in_i'x_i = 0$. The greatest common divisor of the $n_i'$ is $1$, so $p$ does not divide some $n_i'$. The classes modulo $p$ give a relation $\sum_i\bar{n}_i'\bar{x}_i = 0$ in $G/pG$ with a coefficient that is not zero. This is false.

Part 4. By part 3 the index $(G : pG)$ is finite. The map $x \mapsto px$ is an injective homomorphism $G \to G$, because $G$ is torsion-free. It maps $G$ onto $pG$ and $H$ onto $pH$. So it induces an isomorphism $G/H \to pG/pH$, and $(pG : pH) = (G : H) = e$. We compute the index $(G : pH)$ in two ways:
$$(G : pH) = (G : H)(H : pH) = (G : pG)(pG : pH).$$
The right side is finite, so $(H : pH)$ is finite, and $(H : pH) = (G : pG)$. The two groups $G/pG$ and $H/pH$ are vector spaces over $\mathbb{F}_p$ of the same finite order, so they have the same dimension.

Part 5. Assume that $G$ is archimedean. A subgroup of an archimedean group is archimedean. Assume that $H$ is archimedean, and let $0 < x$ and $y$ be elements of $G$. Then $ex$ and $ey$ lie in $H$, and $ex > 0$. There is an integer $N$ with $Nex > ey$. Then $N(ex) > ey$ gives $(Ne)x > y$, because $e > 0$ and the order is compatible with the group law. So $G$ is archimedean. If $G \ne 0$, take $x \ne 0$ in $G$. Then $ex \ne 0$, because $G$ is torsion-free, and $ex \in H$. The last claim is the definition of rank one in Section 11.1. $\square$

Part 4 fails without the finite index. The group $G = \mathbb{Z}[1/p]$ has $G = pG$, so $\dim_{\mathbb{F}_p}G/pG = 0$. Its subgroup $H = \mathbb{Z}$ has $\dim_{\mathbb{F}_p}H/pH = 1$, and $G/H$ is infinite.

### The residue field

**Lemma 11.2.4 (the residue field).** Let $(F, \nu)$ be a valued field with $k \subseteq F$, $\nu$ trivial on $k$, and $F\nu = k$.

1. Let $M$ be a field with $k \subseteq M \subseteq F$. Then $M\nu = k$.
2. Let $(L, w)/(F, \nu)$ be an extension of valued fields with $[L : F]$ finite. Then $Lw = k$.

Lean: `Singularity.T7ClassClosure.surjective_algebraMap_residueField_of_pow_mem` (part 2, when $L^{p^e} \subseteq F$ for some $e$), with no open Prop. Part 1, and part 2 for a general finite extension, are not in Lean.

Status: elementary. We give the proof.

*Proof.* Part 1. The valuation is trivial on $k$, so $k \subseteq \mathcal{O}_\nu$ and $k \cap \mathfrak{m}_\nu = 0$. So the residue map embeds $k$ in $M\nu$. The inclusion $\mathcal{O}_\nu \cap M \subseteq \mathcal{O}_\nu$ embeds $M\nu$ in $F\nu$. So $k \subseteq M\nu \subseteq F\nu = k$.

Part 2. By Lemma 11.2.2, $[Lw : k] = f(L/F)$ is finite. So $Lw$ is algebraic over $k$. The field $k$ is algebraically closed, so $Lw = k$. $\square$

Part 2 needs that $k$ is algebraically closed. If $k$ is only perfect, part 2 holds for a purely inseparable extension $L/F$. Indeed, let $y \in \mathcal{O}_w$ and $y^q \in F$. The residue of $y^q$ is $\bar{y}^q \in k$, and $k$ is perfect, so $\bar{y}^q = c^q$ with $c \in k$ and $\bar{y} = c$. Exercise 5 shows that part 2 can fail for a separable extension when $k$ is not algebraically closed.

### Subfields of finite index and finite extensions

The next proposition is Lemma 2.8.2, with the $p$-rank added and with full proofs.

**Proposition 11.2.5 (subfields of finite index).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Give $M$ the restriction of $\nu$.

1. $(M, \nu) \in \mathcal{C}(n, k)$, and $(\Gamma_F : \Gamma_M) \le [F : M]$. The groups $\Gamma_M$ and $\Gamma_F$ have the same rational rank, so $(M, \nu)$ and $(F, \nu)$ have the same transcendence defect $s$.
2. $\Gamma_M$ is finitely generated if and only if $\Gamma_F$ is finitely generated. If $\Gamma_F \cong \mathbb{Z}^r$, then $\Gamma_M \cong \mathbb{Z}^r$.
3. $\dim_{\mathbb{F}_p}\Gamma_M/p\Gamma_M = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$.
4. Let $R \subseteq M$ be a local domain that is essentially of finite type over $k$, with fraction field $M$, dominated by $\nu$. Then the residue field of $R$ is $k$, and $\dim R = n$.

Lean: in part, with no open Prop. Let $F^{p^e} \subseteq M$ for some $e$. Then `Singularity.T7ClassClosure.ringKrullDim_eq_of_pow_mem` gives that $\nu$ has rank one on $M$, and `Singularity.T7ClassClosure.rationalRank_eq_of_pow_mem` gives the equal rational ranks (part 1). For part 2, `Singularity.T7ClassClosure.module_finite_valueGroup_comap` gives that $\Gamma_M$ is finitely generated if $\Gamma_F$ is finitely generated, for each subfield $M$, and `Singularity.T7ClassClosure.module_finite_valueGroup_of_pow_mem` gives the converse when $F^{p^e} \subseteq M$. The transcendence degree $n$ of $M$ is `Singularity.trdeg_eq_of_finiteDimensional`. The rest is not in Lean: part 1 for a general subfield of finite index, the claim that $M/k$ is a function field, the residue field of $M$, the bound $(\Gamma_F : \Gamma_M) \le [F : M]$, the isomorphism $\Gamma_M \cong \mathbb{Z}^r$, part 3 and part 4.

Status: a result of this project. Parts 1, 2 and 4 are Lemma 2.8.2. Part 3 is new in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. By Lemma 11.2.1, part 1, $M/k$ is a function field of transcendence degree $n$. By Lemma 11.2.2, $(\Gamma_F : \Gamma_M) \le e(F/M)f(F/M) \le [F : M]$. The group $\Gamma_F$ is torsion-free, because it is ordered: if $x > 0$, then $mx > 0$ for each $m \ge 1$. By Lemma 11.2.3, parts 1 and 5, the groups have the same rational rank, and the restriction to $M$ has rank one. By Lemma 11.2.4, part 1, $M\nu = k$.

Parts 2 and 3 are Lemma 11.2.3, parts 2 and 4, with $G = \Gamma_F$ and $H = \Gamma_M$. The rational rank is finite by the Abhyankar inequality.

Part 4. The ring $R$ is dominated by $\nu$: we have $R \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_R = \mathfrak{m}_\nu \cap R$. So the residue map of $\nu$ embeds the residue field $\kappa$ of $R$ in $M\nu$. Also $k \subseteq R$, and $k$ embeds in $\kappa$. So $k \subseteq \kappa \subseteq M\nu = k$. The dimension formula (Lemma 3.43.2, (D1), or [Mat, Section 15]) gives $\operatorname{trdeg}_kM = \dim R + \operatorname{trdeg}_k\kappa$. So $\dim R = n$. $\square$

Part 4 says that a regular local ring of a model of $M$ at the center of $\nu$ has a regular system of parameters of $n$ elements and the residue field $k$.

**Proposition 11.2.6 (finite extensions).** Let $(K, \nu) \in \mathcal{C}(n, k)$, let $K'/K$ be a finite extension, and let $w$ be a valuation of $K'$ that extends $\nu$.

1. $(K', w) \in \mathcal{C}(n, k)$, and $(\Gamma_{K'} : \Gamma_K) \le [K' : K]$. The groups $\Gamma_K$ and $\Gamma_{K'}$ have the same rational rank, so the two pairs have the same transcendence defect.
2. $\Gamma_K$ is finitely generated if and only if $\Gamma_{K'}$ is finitely generated.
3. $\dim_{\mathbb{F}_p}\Gamma_{K'}/p\Gamma_{K'} = \dim_{\mathbb{F}_p}\Gamma_K/p\Gamma_K$.

Lean: in part, with no open Prop. Let $K'^{p^e} \subseteq K$ for some $e$. Then `Singularity.T7ClassClosure.isFunctionField_of_finiteDimensional`, `Singularity.trdeg_eq_of_finiteDimensional`, `Singularity.T7ClassClosure.ringKrullDim_eq_of_pow_mem`, `Singularity.T7ClassClosure.surjective_algebraMap_residueField_of_pow_mem` and `Singularity.T7ClassClosure.rationalRank_eq_of_pow_mem` give $(K', w) \in \mathcal{C}(n, k)$ with the rational rank of $\Gamma_K$ (part 1). For part 2, `Singularity.T7ClassClosure.module_finite_valueGroup_of_pow_mem` goes up from $\Gamma_K$ to $\Gamma_{K'}$, and `Singularity.T7ClassClosure.module_finite_valueGroup_comap` goes down for each extension. The first two names hold for each finite extension. The step $K' = K(a^{1/p})$ has $K'^p \subseteq K$ (`Singularity.T7ClassClosure.pow_mem_fieldRange_of_adjoin_eq_top`), and it is finite (`Singularity.T7ClassClosure.finiteDimensional_of_adjoin_eq_top`). The proposition for a general finite extension, the bound $(\Gamma_{K'} : \Gamma_K) \le [K' : K]$ and part 3 are not in Lean.

Status: elementary. We give the proof.

*Proof.* By Lemma 11.2.1, part 2, $K'/k$ is a function field of transcendence degree $n$. The valuation $w$ is trivial on $k$, because $\nu$ is. By Lemma 11.2.2, $(\Gamma_{K'} : \Gamma_K) \le [K' : K]$ is finite. The group $\Gamma_{K'}$ is ordered, so it is torsion-free. Lemma 11.2.3 with $G = \Gamma_{K'}$ and $H = \Gamma_K$ gives the rational rank, the rank one, part 2 and part 3. Lemma 11.2.4, part 2, gives $K'w = k$. $\square$

The rank one of $w$ needs the finite index: Lemma 11.2.3, part 5, goes up from $H$ to $G$ only because $eG \subseteq H$.

**Corollary 11.2.7 (the cells are closed).** Let $(K, \nu) \in \mathcal{C}(n, k)$.

1. Let $K'/K$ be a finite extension, and let $w$ extend $\nu$ to $K'$. Then $(K', w)$ lies in the same cell as $(K, \nu)$. If the cell is the cell 4, it lies in the same tame or wild part.
2. Let $M$ be a field with $k \subseteq M \subseteq K$ and $[K : M]$ finite. Then $(M, \nu)$ lies in the same cell as $(K, \nu)$, and in the same tame or wild part.
3. In particular, let $a \in K \setminus K^p$, and let $K' = K(a^{1/p})$ with the extension $w$ of $\nu$. Then $(K', w)$ lies in the same cell as $(K, \nu)$. Each cell, and each part of the cell 4, is closed under the step $K \to K(a^{1/p})$.

This statement is not in Lean. For the step of part 3, the names of Proposition 11.2.6 give that $(K', w)$ lies in $\mathcal{C}(n, k)$ with the rational rank of $\Gamma_K$, and that $\Gamma_{K'}$ is finitely generated if and only if $\Gamma_K$ is finitely generated.

Status: elementary. It follows from Propositions 11.2.5 and 11.2.6.

*Proof.* The cell of a pair is fixed by four numbers or properties: the transcendence degree $n$, the transcendence defect $s$, whether the value group is finitely generated, and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$. Proposition 11.2.6 shows that the four agree for $(K, \nu)$ and $(K', w)$. Proposition 11.2.5 shows the same for $(K, \nu)$ and $(M, \nu)$. Part 3 is part 1 with $[K' : K] = p$ (Lemma 11.3.1, part 1). $\square$

**Example 11.2.8 (a ramified step in the cell 2).** Let $K = k(x_1, x_2, x_3, x_4)$, and let $\nu$ be the monomial valuation with the values $1, \sqrt{2}, \sqrt{3}, \sqrt{5}$. These four numbers are linearly independent over $\mathbb{Q}$, so distinct monomials have distinct values. The value of a nonzero polynomial is the least value of its monomials, as in Example 11.1.10. So $\Gamma_K = \mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3} + \mathbb{Z}\sqrt{5} \cong \mathbb{Z}^4$, $K\nu = k$, and $(K, \nu)$ lies in the cell 2. Let $a = x_1$. It is not a $p$-th power, because $\nu(x_1) = 1 \notin p\Gamma_K$. Let $K' = K(\theta)$ with $\theta^p = x_1$. Then $K' = k(\theta, x_2, x_3, x_4)$ is a rational function field, and $w$ is the monomial valuation with the values $1/p, \sqrt{2}, \sqrt{3}, \sqrt{5}$. So $\Gamma_{K'} = \frac{1}{p}\mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3} + \mathbb{Z}\sqrt{5}$, and $e(K'/K) = p$. The pair $(K', w)$ lies in the cell 2, as Corollary 11.2.7 says. The value group stays $\cong \mathbb{Z}^4$, and the $p$-rank stays $4$.

We check that $w$ is the monomial valuation. Each nonzero element of $K'$ is $\sum_jc_j\theta^j$ with $c_j \in K$ and $0 \le j < p$, and its $p$-th power is $\sum_jc_j^px_1^j$. Lemma 11.3.1 gives $w(y) = \nu(y^p)/p$. The map $y \mapsto y^p$ is additive, and it maps distinct monomials in $\theta, x_2, x_3, x_4$ to distinct monomials in $x_1, \dots, x_4$. For a monomial $y = \theta^{i_1}x_2^{i_2}x_3^{i_3}x_4^{i_4}$ the value $w(y)$ is $i_1/p + i_2\sqrt{2} + i_3\sqrt{3} + i_4\sqrt{5}$. These values are distinct for distinct monomials. So the value of a polynomial in $\theta, x_2, x_3, x_4$ is the least value of its monomials.

### The tower stays in the class

The next proposition is Proposition 2.8.4, with the cells added and with full proofs.

**Proposition 11.2.9 (the tower stays in the class).** Let $(F, \nu) \in \mathcal{C}(n, k)$, let $S \subseteq \mathcal{O}_\nu$ be finite, and let $L$, $w$, $q$, $\varphi$, $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ be as in Proposition 11.1.6.

1. Each $(M_i, \nu)$ lies in $\mathcal{C}(n, k)$, in the same cell as $(F, \nu)$ and in the same part of the cell 4.
2. $(L, w)$ lies in $\mathcal{C}(n, k)$, in the same cell as $(F, \nu)$. We have $\Gamma_L = \frac{1}{q}\Gamma_{K_0}$, that is, $\Gamma_{K_0} = q\Gamma_L$.
3. For each $i$, the ramification index $e_i = (\Gamma_{M_i} : \Gamma_{M_{i-1}})$ is $1$ or $p$, and the residue degree is $1$. The number of the indices $i$ with $e_i = p$ is $\log_p(\Gamma_F : \Gamma_{K_0})$, and the number of the indices with $e_i = 1$ is $\log_p[F : K_0] - \log_p(\Gamma_F : \Gamma_{K_0})$. These numbers depend only on $K_0$, not on the choice of the tower.

Lean: in part, with no open Prop, by the names of Proposition 2.8.4. Lean treats an extension $E_2/E_1$ with $E_2^{p^e} \subseteq E_1$, and this covers $L/F$, $L/K_0$ and $F/M_i$. The map $\varphi$ is `Singularity.T7ClassClosure.descent`. For $M_i$, Lean gives the rank one, the rational rank of $\Gamma_F$, and a finitely generated value group when $\Gamma_F$ is finitely generated (`Singularity.T7ClassClosure.ringKrullDim_eq_of_pow_mem`, `Singularity.T7ClassClosure.rationalRank_eq_of_pow_mem` and `Singularity.T7ClassClosure.module_finite_valueGroup_comap`). For $L$, Lean gives the function field, the transcendence degree $n$, the rank one and the residue field $k$ (`Singularity.T7ClassClosure.isFunctionField_of_finiteDimensional`, `Singularity.trdeg_eq_of_finiteDimensional`, `Singularity.T7ClassClosure.ringKrullDim_eq_of_pow_mem` and `Singularity.T7ClassClosure.surjective_algebraMap_residueField_of_pow_mem`). The tower, the function field and the residue field of $M_i$, the parts of the cell 4, the equation $\Gamma_{K_0} = q\Gamma_L$ and part 3 are not in Lean.

Status: a result of this project. It is Proposition 2.8.4 with the cells added. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Each $M_i$ satisfies $k \subseteq K_0 \subseteq M_i \subseteq F$, and $[F : M_i]$ divides $[F : K_0]$, which is finite. Proposition 11.2.5 and Corollary 11.2.7, part 2, give part 1.

Part 2. The field $L$ is finite over $F$, and $w$ extends $\nu$. Corollary 11.2.7, part 1, gives the cell. By Proposition 11.1.6, part 1, $\nu(\varphi(y)) = q\,w(y)$ for $y \in L$, and $\varphi$ maps $L$ onto $K_0$. So $\Gamma_{K_0} = \{\nu(\varphi(y)) : y \in L^\times\} = q\Gamma_L$.

Part 3. Let $y \in M_i$. Write $y = \sum_{j < p}c_jb_i^j$ with $c_j \in M_{i-1}$. Then $y^p = \sum_jc_j^pa_i^j \in M_{i-1}$, because $y \mapsto y^p$ is additive. So $p\,\nu(y) = \nu(y^p) \in \Gamma_{M_{i-1}}$ for $y \ne 0$, and $p\Gamma_{M_i} \subseteq \Gamma_{M_{i-1}}$. Thus the finite group $\Gamma_{M_i}/\Gamma_{M_{i-1}}$ is killed by $p$. It is a vector space over $\mathbb{F}_p$, and its order $e_i$ is a power of $p$. By Lemma 11.2.2, $e_i \le [M_i : M_{i-1}] = p$. So $e_i$ is $1$ or $p$. Both residue fields are $k$ by part 1, so the residue degree is $1$. The indices multiply in a tower of groups, so $\prod_ie_i = (\Gamma_F : \Gamma_{K_0})$. This is finite by Proposition 11.2.5, part 1. The degrees multiply too, so $p^r = [F : K_0]$. If $u$ is the number of the indices with $e_i = p$, then $p^u = (\Gamma_F : \Gamma_{K_0})$, and the number of the other indices is $r - u$. $\square$

### Target T7 in the cell 3

In the cell 3 local uniformization is known from Target T1. Corollary 11.2.7 then gives Target T7 at once. The proof does not use the hypothesis of T7 that $\nu$ has local uniformization.

**Theorem 11.2.10 (Target T7 in the cell $s = 1$ with a finitely generated value group).** Let $n \ge 2$, and let $(K, \nu) \in \mathcal{C}(n, k)$ with the transcendence defect $s = 1$ and a finitely generated value group. Let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$. Then $w$ has local uniformization. In particular, T7 and T7$^{\mathrm{rc}}$ hold in the cell 3 for each $n \ge 4$.

Lean: `Singularity.T7ClassClosure.localUniformizationPthRootStepFinitelyGenerated_holds` and `Singularity.T7ClassClosure.localUniformizationPthRootStep_finitelyGeneratedCorankOne`, with no open Prop (tamnd/singularity-lean#783). They prove the Prop `Singularity.LocalUniformizationPthRootStepFinitelyGenerated p r`: $k$ is algebraically closed, the transcendence degree is $r + 1$, the valuation has rank one and residue field $k$, and the value group is finitely generated of rational rank $r$. The Prop keeps the hypothesis of T7 that $\nu$ has local uniformization, and the proof does not use it. The last sentence of the theorem and T7$^{\mathrm{rc}}$ are not in Lean.

Status: proved in this handbook from Theorem 4.1.3 (Target T1). The status of the result is the status of Theorem 4.1.3: a result of this project with a written proof, read inside the project, that no outside expert has read. The step from Theorem 4.1.3 to Theorem 11.2.10 is elementary.

Target T1 is proved in Lean: the statement `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r` has the proof `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#667). The Lean proof of Theorem 11.2.10 applies it to $(K', w)$, with the names of Proposition 11.2.6 for the step.

*Proof.* By Proposition 11.2.6, $(K', w) \in \mathcal{C}(n, k)$, with the transcendence defect $1$ and a finitely generated value group. So $\Gamma_{K'}$ has the rational rank $m = n - 1 \ge 1$. Theorem 4.1.3 with this $m$ applies to $(K', w)$: the field $K'$ is a function field over $k$ of transcendence degree $m + 1$, the valuation has rank one, the value group is finitely generated of rational rank $m$, and the residue field is $k$. It gives local uniformization of $w$. The last sentence follows by Theorem 11.1.8, part 2, because each pair of the cell 3 has local uniformization by the same theorem. $\square$

### A tower with one step of each kind

**Example 11.2.11 (a tower with one ramified and one immediate step).** Let $t$ be a variable, and let $\nu$ be the $t$-adic valuation of the field $k((t))$ of Laurent series. Let $u = \sum_{i \ge 0}c_it^{pi} \in k[[t^p]]$ with $c_i \in k$, and assume that $u$ is transcendental over $k(t)$. This is the setting of the example of F. K. Schmidt, Volume 5, Example 4.6.8. Such series exist, because $k((t))$ has infinite transcendence degree over $k(t)$ and is finite over its subfield $k((t^p))$. We quote this fact, and we do not prove it. Let $F = k(t, u) \subseteq k((t))$ with the restriction of $\nu$. Then $\Gamma_F = \mathbb{Z}$, because $\nu(t) = 1$ and each value is an integer, and $F\nu = k$. So $(F, \nu) \in \mathcal{C}(2, k)$ with $r = 1$ and $s = 1$. It lies in the cell 1, because $n = 2$.

Take $L = F$ and $q = p$ in Proposition 11.1.6. Then $K_0 = F^p = k(t^p, u^p)$, and $\Gamma_{K_0} = p\mathbb{Z}$. One tower is $K_0 \subsetneq M_1 = k(t, u^p) \subsetneq M_2 = F$, with $b_1 = t$ and $b_2 = u$. The group $\Gamma_{M_1}$ contains $\nu(t) = 1$, so $\Gamma_{M_1} = \mathbb{Z}$ and $e_1 = p$. Then $\Gamma_F = \mathbb{Z} = \Gamma_{M_1}$, and $e_2 = 1$. Proposition 11.2.9, part 3, predicts this count: $(\Gamma_F : \Gamma_{K_0}) = p$ and $[F : K_0] = p^2$, so one step has $e_i = p$ and one step has $e_i = 1$.

The other tower $K_0 \subsetneq M_1' = k(t^p, u) \subsetneq F$ has the steps in the other order. The field $M_1'$ lies in $k((t^p))$, because $u \in k[[t^p]]$. So $\Gamma_{M_1'} = p\mathbb{Z}$, the first step has $e = 1$, and the second step has $e = p$. The count is the same, as Proposition 11.2.9 says. By Corollary 11.3.8, the step with $e = 1$ is in case D, and the step with $e = p$ is in case R.

### Exercises

1. Let $G = \mathbb{Z} + \mathbb{Z}\sqrt{2}$ and $H = \mathbb{Z} + p\mathbb{Z}\sqrt{2}$. Compute $(G : H)$, $\dim_{\mathbb{F}_p}G/pG$ and $\dim_{\mathbb{F}_p}H/pH$, and check Lemma 11.2.3, part 4. Then let $G' = \mathbb{Z}[1/p] + \mathbb{Z}\sqrt{2}$. Compute $\dim_{\mathbb{F}_p}G'/pG'$ and compare it with $\operatorname{rr}G'$.
2. Show that a nonzero subgroup of $\mathbb{R}$ of finite rational rank $r$ with $\dim_{\mathbb{F}_p}G/pG = r$ need not be finitely generated. Hint: take $G = \mathbb{Z}[1/\ell]$ for a prime $\ell \ne p$, and compute $G/pG$.
3. Let $F = k(x, y)$ with the weights $(1, \sqrt{2})$ of Example 11.1.10, and take $q = p^2$ in Proposition 11.1.6. Show that $[F : K_0] = p^4$ and $(\Gamma_F : \Gamma_{K_0}) = p^4$. Conclude that each of the four steps of each tower has $e_i = p$.
4. Let $F/k$ be a function field of transcendence degree $n$, and let $E$ be any field with $k \subseteq E \subseteq F$. Show that $E/k$ is finitely generated, also when $[F : E]$ is infinite. Hint: choose a transcendence basis $t$ of $E/k$, and extend it by $u$ to one of $F/k$. Show that $[E(u) : k(t, u)]$ is finite and equal to $[E : k(t)]$. Compare with Lemma 10.2.2.
5. Let $k_0 = \mathbb{F}_p$, which is perfect and not algebraically closed. Let $F = k_0(t)$ with the $t$-adic valuation, and let $L = \mathbb{F}_{p^2}(t)$ with the $t$-adic valuation. Show that $L/F$ is finite and separable, that $F\nu = \mathbb{F}_p$, and that $Lw = \mathbb{F}_{p^2}$. Which part of Lemma 11.2.4 fails, and why does it not fail over an algebraically closed field?

### What this section does not prove

- It does not prove the dimension formula or the structure theorem for finitely generated abelian groups. We quote them.
- It does not prove Theorem 4.1.3, which Theorem 11.2.10 uses. That is the subject of Chapter 4.
- It does not prove Target T7 in the cells 4 and 5.

### Status

- Lemmas 11.2.1, 11.2.2, 11.2.3 and 11.2.4, Propositions 11.2.5 and 11.2.6 and Corollary 11.2.7 are elementary, and we prove them in full. Lemma 11.2.2 is Volume 3, Corollary 2.1.3, and it is in Lean. Lemma 11.2.1, part 2, is in Lean. Lemma 11.2.4, part 2, and Propositions 11.2.5 and 11.2.6 are in Lean in part, for the extensions $E_2/E_1$ with $E_2^{p^e} \subseteq E_1$ (tamnd/singularity-lean#783). Lemma 11.2.3 and Corollary 11.2.7 are not in Lean.
- Proposition 11.2.9 is Proposition 2.8.4 with the cells added. It is proved in full. It is in Lean in part (#783).
- Theorem 11.2.10 is proved from Theorem 4.1.3. Its input, Target T1, is proved in Lean. Theorem 11.2.10 is in Lean with no open Prop (`Singularity.T7ClassClosure.localUniformizationPthRootStepFinitelyGenerated_holds`, #783). T7$^{\mathrm{rc}}$ is not in Lean.
- Examples 11.2.8 and 11.2.11 are elementary.

### Notes and references

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Proposition 6.5, submodules of finitely generated modules over a Noetherian ring are finitely generated.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 15, the dimension formula, through Lemma 3.43.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the theorem of Hölder, through Section 11.1, and the transcendence degree of $k((t))$ over $k(t)$ in Example 11.2.11.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned for the cell 2.
