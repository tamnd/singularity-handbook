---
title: One step along a valuation
nodes: []
sources: [Tem13, Mat, Kuh-book, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## One step along a valuation

Section 2.7 gives two decompositions of local uniformization in dimension 4. The second one is by purely inseparable steps $z^p = a$ (Theorems 2.7.15 and 2.7.16), and Remark 2.7.17 relates it to the first one only in a sketch. This section makes the second decomposition exact along one fixed valuation. Chapter 11 writes this chain again as a text for students, with full proofs. We state the chain of statements from the theorem of Temkin to local uniformization of the valuation, and we give each arrow of the chain a mark. The marks are: a theorem of the literature, with the citation; proved in this handbook, with the number; proved in this section; a sketch; open. The new statements of this section are small. They are a normal form for an element whose log Jacobian ideal is a monomial (Proposition 2.8.9 and Proposition 2.8.10), the passage of the defect to the henselization (Lemma 2.8.7), and the bookkeeping that puts the cited results together. The section proves no new case of local uniformization. Local uniformization and resolution of singularities in characteristic $p$ and dimension 4 or more stay open. The last parts say what this section does not prove.

### The setting

In this section $p$ is a prime number and $k$ is a perfect field of characteristic $p$. We say where we need that $k$ is algebraically closed: in Corollary 2.8.15, in Proposition 2.8.17, in Proposition 2.8.18 and in Problem 2.8.19, because there we use Theorem 2.7.5 or the Setting of Section 3.50. We use the notation of Section 2.7. For a valued field $(E, \nu)$ we write $\Gamma_E$ for the value group, $E\nu$ for the residue field, $E^p$ for the subfield of $p$-th powers and $E^h$ for a henselization. An *affine model* of a function field $E/k$ is a finitely generated $k$-algebra with fraction field $E$, and the *center* of $\nu$ on an affine model $A \subseteq \mathcal{O}_\nu$ is the prime $\mathfrak{m}_\nu \cap A$ (Volume 3, Definition 1.4.1).

**Definition 2.8.1 (the class $\mathcal{C}(n, k)$).** Let $n \ge 1$. The class $\mathcal{C}(n, k)$ is the class of the pairs $(E, \nu)$, where $E/k$ is a function field of transcendence degree $n$ and $\nu$ is a valuation of $E/k$ of rank one with $E\nu = k$.

Lean: `Singularity.IsInT7Class k n V` (tamnd/singularity-lean#827). It is a structure with four fields: $E/k$ is a function field, its transcendence degree is $n$, the valuation ring has Krull dimension one, and the residue field is $k$. The Lean class does not ask that $k$ is algebraically closed. Each theorem that needs this assumes it separately. The Props `Singularity.LocalUniformizationPthRootStep` and `Singularity.MonomialJacobianInDim` write out the same conditions.

If $k$ is algebraically closed and $\operatorname{trdeg}_k F = 4$, the valuations of $F/k$ that Theorem 2.7.5 does not treat are the valuations of rank one with $d = 0$, and these are the pairs $(F, \nu)$ of $\mathcal{C}(4, k)$ (see the Mark of Theorem 2.7.5). For a perfect field $k$ that is not algebraically closed, the class $\mathcal{C}(n, k)$ is only a part of the open case.

**Lemma 2.8.2 (subfields of finite index).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Give $M$ the restriction of $\nu$.

1. $(M, \nu) \in \mathcal{C}(n, k)$, and $(\Gamma_F : \Gamma_M) \le [F : M]$. The rational ranks of $\Gamma_M$ and $\Gamma_F$ are equal.
2. If $\Gamma_F \cong \mathbb{Z}^r$, then $\Gamma_M \cong \mathbb{Z}^r$. If $\Gamma_F$ is not finitely generated, then $\Gamma_M$ is not finitely generated.
3. Let $R \subseteq M$ be a local domain that is essentially of finite type over $k$, with fraction field $M$, dominated by $\nu$. Then the residue field of $R$ is $k$, and $\dim R = n$.

Lean: `Singularity.IsInT7Class.comap_of_finiteDimensional` (the first claim of part 1), `Singularity.IsInT7Class.rationalRank_eq_and_index_le` (the bound $(\Gamma_F : \Gamma_M) \le [F : M]$, the equal rational ranks, and $\Gamma_M$ is finitely generated if and only if $\Gamma_F$ is finitely generated) and `Singularity.IsInT7Class.localDomain` (part 3), in the module `Singularity.Valuation.T7ClassGeneral` (tamnd/singularity-lean#827). They have no open Prop. The bound alone is `Singularity.T7ClassGeneral.card_quotient_valueSubgroup_le_finrank`, and finite generation in both directions is `Singularity.T7ClassGeneral.module_finite_valueGroup_comap_iff`. In part 3 Lean does not ask that $\nu$ dominates $R$. It asks only that $R$ maps into $\mathcal{O}_\nu$. The isomorphism $\Gamma_M \cong \mathbb{Z}^r$ is not stated in Lean. It follows from finite generation, because a finitely generated torsion-free abelian group of rational rank $r$ is $\mathbb{Z}^r$.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. The field $F$ is algebraic over $M$, so $\operatorname{trdeg}_k M = n$. Let $t_1, \dots, t_n \in M$ be a transcendence basis of $M/k$. It is also a transcendence basis of $F/k$. The extension $F/k(t)$ is algebraic and finitely generated, so it is finite. The field $M$ is a $k(t)$-subspace of $F$, so $[M : k(t)]$ is finite, and $M/k$ is finitely generated. By Volume 3, Corollary 2.1.3, $e(F/M) f(F/M) \le [F : M]$, so $(\Gamma_F : \Gamma_M) \le [F : M]$, and $\Gamma_F/\Gamma_M$ is finite. Since $\Gamma_F \ne 0$ and $\Gamma_F/\Gamma_M$ is a torsion group, $\Gamma_M \ne 0$. The group $\Gamma_M$ is a subgroup of $\Gamma_F \subseteq \mathbb{R}$, so $\nu$ has rank one on $M$. The residue field satisfies $k \subseteq M\nu \subseteq F\nu = k$. A subgroup of finite index has the same rational rank.

Part 2. A subgroup of finite index of $\mathbb{Z}^r$ is free of rank $r$. If $\Gamma_M$ is finitely generated, then $\Gamma_F$ is generated by $\Gamma_M$ and finitely many representatives of $\Gamma_F/\Gamma_M$, so it is finitely generated.

Part 3. The ring $R$ is dominated by $\nu$, so its residue field $\kappa$ satisfies $k \subseteq \kappa \subseteq M\nu = k$. The dimension formula (Lemma 3.43.2, or [Mat, Section 15]) gives $\operatorname{trdeg}_k M = \dim R + \operatorname{trdeg}_k \kappa = \dim R$. $\square$

In the notation of Volume 5, Section 4.4, part 3 says $\tau = 0$ and $d = n$. So each family of coordinates of $R$ (Volume 5, Lemma 4.4.1) is a regular system of parameters, and there are no coordinates that are units.

### The tower

The next theorem collects what Volume 5, Theorem 4.3.2 and its proof give along one valuation. We add only the last part, which is one line.

**Theorem 2.8.3 (the tower along $\nu$).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $S \subseteq \mathcal{O}_\nu$ be finite. There are a finite purely inseparable extension $L$ of $F$ with the extension $w$ of $\nu$, a power $q = p^N$, the field $K_0 = L^q = \{y^q : y \in L\}$, and fields $K_0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_r = F$, with these properties.

1. $F^q \subseteq K_0 \subseteq F$, and $\varphi(y) = y^q$ is a ring isomorphism $L \to K_0$ with $\varphi(k) = k$, $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$ and $\nu(\varphi(y)) = q\,w(y)$ for $y \in L$.
2. There is an affine model $B_0$ of $K_0/k$ with $S^q = \{s^q : s \in S\} \subseteq B_0 \subseteq \mathcal{O}_\nu$ whose local ring at the center of $\nu$ is regular.
3. For $1 \le i \le r$ there is $b_i \in M_i$ with $M_i = M_{i-1}(b_i)$ and $a_i = b_i^p \in M_{i-1} \setminus M_{i-1}^p$. So $[M_i : M_{i-1}] = p$.
4. Assume that for each $i$ the following holds: if $\nu$ has a regular center on an affine model of $M_{i-1}/k$ that contains $S^q$, then $\nu$ has a regular center on an affine model of $M_i/k$ that contains $S^q$. Then $\nu$ has a regular center on an affine model of $F/k$ that contains $S$.

Lean: `Singularity.IsInT7Class.exists_pthRoot_tower` (tamnd/singularity-lean#838), for the pairs of the class, with the theorem of Temkin as the hypothesis `Singularity.localUniformization_inseparable`. It gives $N$ and the field $K_0$ with $y^q \in K_0$ for each $y \in F$ and $F/K_0$ finite and purely inseparable. It gives a regular center of $\nu$ on an affine model of $K_0/k$ that contains $S^q$ (part 2), and a tower of steps of degree $p$ from $K_0$ to $F$ (part 3, with `Singularity.IsInseparableStep`). The field $K_0$ is the image of the field $L$ of Temkin under $y \mapsto y^q$. For part 1 the map $\varphi$ is `Singularity.T7ClassClosure.descent`, and `Singularity.T7ClassClosure.eq_comap_descent` gives $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$. Part 4 is in Lean when Target T7$^{\mathrm{rc}}$ of Definition 11.1.3 (`Singularity.RegularCenterPthRootStep`) gives each step: `Singularity.IsInT7Class.hasRegularCenter_of_regularCenterPthRootStep` moves the center from $K_0$ to $F$, and `Singularity.HasRegularCenter.union_of_pow_mem` takes in $S$. The hypothesis of part 4 for one given tower is not stated in Lean. Volume 5, Theorem 4.3.2, is `Singularity.hasLocalUniformization_of_regularCenterInseparableStep`.

Mark: proved in this handbook, from a theorem of the literature. The field $L$ and a regular center of $w$ on an affine model that contains $S$ come from the theorem of Temkin [Tem13, Theorem 1.3.2] (Theorem 2.7.15, Volume 5, Theorem 4.1.1 in the form of Proposition 4.1.2). Parts 1 to 4 are the parts "The Frobenius descent", "The tower" and "The roots" of the proof of Volume 5, Theorem 4.3.2, with $K = F$. The proof there applies the step of degree $p$ only to the triples $(M_{i-1}, M_i, \nu)$, so part 4 is what the proof gives. The formula $\nu(\varphi(y)) = q\,w(y)$ holds because $w$ extends $\nu$ and $w(y^q) = q\,w(y)$. The inclusion $F^q \subseteq K_0$ holds because $F \subseteq L$.

Theorem 2.8.3 says exactly at which field the tower starts: it is $K_0 = L^q$, and its regular center contains $S^q$, not $S$. The field $K_0$ depends on $S$ through $L$.

**Proposition 2.8.4 (the tower stays in the class).** In Theorem 2.8.3:

1. Each $(M_i, \nu)$ lies in $\mathcal{C}(n, k)$, with the rational rank of $\Gamma_F$. If $\Gamma_F \cong \mathbb{Z}^r$, then each $\Gamma_{M_i} \cong \mathbb{Z}^r$.
2. $(L, w)$ lies in $\mathcal{C}(n, k)$, and $\varphi$ maps $\Gamma_L$ onto $q\Gamma_L = \Gamma_{K_0}$.
3. For each $i$, $e_i = (\Gamma_{M_i} : \Gamma_{M_{i-1}})$ is $1$ or $p$, and the residue degree is $1$. The number of the indices $i$ with $e_i = p$ is $\log_p(\Gamma_F : \Gamma_{K_0})$, and the number of the indices with $e_i = 1$ is $\log_p [F : K_0] - \log_p(\Gamma_F : \Gamma_{K_0})$. Both numbers depend only on $K_0$, not on the choice of the tower.

Lean: part 1 is the last claim of `Singularity.IsInT7Class.exists_pthRoot_tower`: each field between $K_0$ and $F$ is in the class (tamnd/singularity-lean#838). This claim comes from `Singularity.IsInT7Class.comap_of_finiteDimensional`, and `Singularity.IsInT7Class.rationalRank_eq_and_index_le` gives the rational rank of $\Gamma_F$ and the finite generation on each $M_i$ (#827). For part 2, `Singularity.IsInT7Class.of_finiteDimensional` puts $(L, w)$ in the class, because $L/F$ is finite and $k$ is algebraically closed. `Singularity.IsInT7Class.frobenius` puts $L^q$ with the restriction of $w$ in the class, for a perfect field $k$. `Singularity.T7ClassGeneral.valueSubgroup_frobeniusField` gives $\Gamma_{L^q} = q\Gamma_L$ inside the value group of $w$ (#827). The map $\varphi$ is `Singularity.T7ClassClosure.descent`, and `Singularity.T7ClassClosure.eq_comap_descent` gives $\mathcal{O}_w = \varphi^{-1}(\mathcal{O}_\nu \cap K_0)$ (#783). These names have no open Prop. The isomorphism $\Gamma_{M_i} \cong \mathbb{Z}^r$ is not stated in Lean, and part 3 is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1 is Lemma 2.8.2, since $K_0 \subseteq M_i \subseteq F$ and $[F : K_0]$ is finite. Part 2. The field $L$ is finite over $F$, so it is a function field of transcendence degree $n$. The extension $w$ is unique and has the values $w(y) = \nu(y^q)/q$, so $\Gamma_L = \frac{1}{q}\Gamma_{K_0}$ and $w$ has rank one. For the residue field, let $y \in \mathcal{O}_w$ with the residue $\bar{y} \in Lw$. Then $y^q \in \mathcal{O}_\nu \cap K_0$, and its residue $\bar{y}^q$ lies in $K_0\nu \subseteq F\nu = k$. So each element of $Lw$ is purely inseparable over $k$. The field $k$ is perfect, so $Lw = k$. Part 3. By part 1 the pair $(M_{i-1}, \nu)$ has rank one and the perfect residue field $k$, and $M_i = M_{i-1}(b_i)$ with $b_i^p \notin M_{i-1}^p$. Volume 5, Lemma 4.6.4, gives $f = 1$ and $e_i \in \{1, p\}$. The indices are multiplicative in a tower, so $\prod_i e_i = (\Gamma_F : \Gamma_{K_0})$, and $p^r = [F : K_0]$. $\square$

### The two cases of one step

We fix one step. Let $(E, \nu)$ be a valued field of characteristic $p$ of rank one with a perfect residue field, let $a \in E \setminus E^p$, let $\theta$ be the root of $X^p - a$, and let $E' = E(\theta)$. As in Volume 5, Definition 4.6.2, let $A(a) = \{\nu(a - g^p) : g \in E\}$ and $\delta(a) = \sup A(a)$.

**Definition 2.8.5 (case R and case D).** The step $E'/E$ is in *case R* if $\delta(a)$ is a maximum, that is, $\delta(a) \in A(a)$. It is in *case D* if $\delta(a)$ is not a maximum.

Lean: `Singularity.HasBestPthPowerApproximation` (case R; the Lean definition asks for a least element in the multiplicative notation, which is a largest element of $A(a)$). Case D is its negation.

**Theorem 2.8.6 (the two cases, Volume 5, Theorem 4.6.6 and Corollary 4.6.7).** In this situation:

1. In case R, let $\nu(a - g^p) = \delta(a)$. Then $\nu(a - g^p) \notin p\Gamma_E$, and $e(E'/E) = p$.
2. In case D, the extension $E'/E$ is immediate.
3. The step is in case R if and only if $E'/E$ is not immediate. So the case depends only on the extension $E'/E$, not on the choice of $a$.
4. If $(E, \nu)$ is henselian and the step is in case D, then the defect of $E'/E$ is $p$.

Lean: `Singularity.valuation_sub_pow_ne_of_isLeast`, `Singularity.relIndex_valueGroup_eq_of_isLeast` and `Singularity.ramificationIndex_adjoin_eq_of_hasBestPthPowerApproximation` (part 1), `Singularity.isImmediate_adjoin_of_not_hasBestPthPowerApproximation` and `Singularity.valueGroup_adjoin_eq_of_not_hasBestPthPowerApproximation` (part 2), `Singularity.hasBestPthPowerApproximation_iff_not_immediate`, `Singularity.hasBestPthPowerApproximation_iff_ramificationIndex_adjoin_eq` and `Singularity.hasBestPthPowerApproximation_iff_of_adjoin_eq` (part 3), and `Singularity.defect_adjoin_eq_of_not_hasBestPthPowerApproximation` (part 4), in the module `Singularity.Valuation.T7TwoCases` (tamnd/singularity-lean#748). They are proved with no open Prop, for subfields of a field $\Omega$ whose valuation has an archimedean value group. Part 4 is in Lean with no hypothesis that $E$ is henselian.

Mark: proved in this handbook. Parts 1 and 2 are Volume 5, Theorem 4.6.6, parts 1 and 2. Part 3 is Volume 5, Corollary 4.6.7, part 1. Part 4 is Volume 5, Corollary 4.6.7, part 2, and it needs that $(E, \nu)$ is henselian.

Corollary 4.6.7 states the defect only for a henselian field, and the fields $M_i$ of the tower are not henselian. The next lemma gives the defect over the henselization.

**Lemma 2.8.7 (case D over the henselization).** In the situation above, assume that the step is in case D. Then $a \notin (E^h)^p$, the number $\sup\{\nu(a - g^p) : g \in E^h\}$ is not a maximum, the extension $E^h(\theta)/E^h$ is immediate of degree $p$, and its defect is $p$.

Lean: `Singularity.mem_of_mem_henselization_of_pow_mem` ($a \notin (E^h)^p$), `Singularity.not_hasBestPthPowerApproximation_henselization` (the supremum is not a maximum) and `Singularity.defect_henselization_adjoin_eq` (the lemma), in the module `Singularity.Valuation.T7TwoCases` (tamnd/singularity-lean#748). They are proved with no open Prop, for a field inside an algebraically closed field $\Omega$ whose valuation has an archimedean value group, with the henselization `Singularity.henselization` built inside $\Omega$.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* The extension $E^h/E$ is immediate, separable and algebraic (Section 3.45, fact (a)). Let $g \in E^h$ with $g^p = a$. Then $g$ is separable over $E$ and purely inseparable over $E$, so $g \in E$, and $a \in E^p$. This is false. So $a \notin (E^h)^p$.

Let $A' = \{\nu(a - g^p) : g \in E^h\}$. It contains $A(a)$. Assume that $A'$ has a largest element $\gamma = \nu(a - g^p)$ with $g \in E^h$. The number $\gamma$ is finite, because $a \notin (E^h)^p$. In rank one $E^h$ lies in the completion of $E$ [Kuh-book] (Volume 5, the remark after Theorem 4.6.6), so $E$ is dense in $E^h$. Choose $h \in E$ with $p\,\nu(g - h) > \gamma$. Then $\nu(g^p - h^p) = p\,\nu(g - h) > \gamma$, and
$$\nu(a - h^p) = \nu\big((a - g^p) + (g^p - h^p)\big) = \gamma.$$
So $\gamma \in A(a)$, and $\gamma$ is the largest element of $A(a)$, because $A(a) \subseteq A'$. This contradicts case D. So the supremum over $E^h$ is not a maximum.

The field $(E^h, \nu)$ has rank one and the residue field $E\nu$, which is perfect. Theorem 2.8.6, part 2, over $E^h$ shows that $E^h(\theta)/E^h$ is immediate. Its degree is $p$, because $a \notin (E^h)^p$ (Volume 5, Lemma 4.6.1). Theorem 2.8.6, part 4, over the henselian field $E^h$ gives the defect $p$. $\square$

For a step $M_i/M_{i-1}$ of Theorem 2.8.3, Proposition 2.8.4 gives: case R holds if and only if $e_i = p$.

### The normal form

Now we work on a regular model. In this part $R$ is a regular local ring that is essentially of finite type over $k$, with maximal ideal $\mathfrak{m}$, residue field $\kappa$ and fraction field $E$, as in Volume 5, Section 4.4. Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$ with an adapted family of coordinates $(x_1, \dots, x_r, y_1, \dots, y_s)$ (Volume 5, Definition 4.4.2). By Volume 5, Lemma 4.4.3, the log Jacobian ideal $J_D(f)$ of $f \in R$ is the ideal generated by $x_i\partial_{x_i}(f)$ for $1 \le i \le r$ and $\partial_{y_j}(f)$ for $1 \le j \le s$. We write $z = (z_1, \dots, z_n)$ for all the coordinates, $z^c = z_1^{c_1} \cdots z_n^{c_n}$, and $Q = \{0, \dots, p-1\}^n$. For $c \in Q$ we write $c_{x_i}$ for the exponent of $x_i$ in $z^c$. For $\alpha \in \mathbb{N}^r$ we write $x^\alpha = x_1^{\alpha_1} \cdots x_r^{\alpha_r}$, and we let
$$\beta(c)_i = \Big\lceil \frac{\alpha_i - c_{x_i}}{p} \Big\rceil \quad (1 \le i \le r).$$
Since $0 \le c_{x_i} \le p - 1$ and $\alpha_i \ge 0$, we have $\beta(c)_i \ge 0$. The idea of this part is simple. The ring $R$ is free over $R^p$ with the basis $z^c$, $c \in Q$. The log derivations act on this basis by multiplication with the exponents. So the condition $J_D(f) \subseteq x^\alpha R$ is a condition on the coefficients of $f$, and it says that $f$ is $x^\alpha R$ modulo a $p$-th power.

**Lemma 2.8.8 (the Taylor decomposition).**

1. $R$ is a free module over the subring $R^p = \{g^p : g \in R\}$ with the basis $z^c$, $c \in Q$. So each $f \in R$ is $f = \sum_{c \in Q} g_c^p z^c$ with unique $g_c \in R$.
2. Let $\alpha \in \mathbb{N}^r$, and let $f = \sum_c g_c^p z^c$. Then $f \in x^\alpha R$ if and only if $g_c \in x^{\beta(c)}R$ for each $c \in Q$.

Lean: `Singularity.IsCoordinateFamily.existsUnique_eq_sum_pow_mul` (part 1) and `Singularity.IsCoordinateFamily.mem_span_prod_pow_iff` (part 2), for a reduced ring with a family of coordinates in the form of the structure `Singularity.IsCoordinateFamily`. When $\kappa = k$, part 1 is in Lean with no open Prop: `Singularity.Algebra.isRingPBasis_of_isRegularLocalRing` and `Singularity.regularParametersArePBasis` say that a regular system of parameters is a $p$-basis of $R$ (`Singularity.IsRingPBasis`). The proof uses the theorem of Kunz, in the module `Singularity.Algebra.KunzRegular`. Then `Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters` gives derivations with which the regular system of parameters is a family of coordinates, so part 2 also holds for $R$. The case $\kappa \ne k$ is not in Lean. Volume 5, Lemma 4.4.13, is `Singularity.taylorBasis`.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. By Volume 5, Lemma 4.4.1, the derivations $\partial_{z_1}, \dots, \partial_{z_n}$ of $R$ commute, their $p$-th powers are $0$, and $\partial_{z_j}(z_l)$ is $1$ for $j = l$ and $0$ otherwise. Volume 5, Lemma 4.4.13, shows that $R$ is free with the basis $z^c$, $c \in Q$, over $R' = \bigcap_j \ker \partial_{z_j}$. We show $R' = R^p$. Each derivation kills $p$-th powers, so $R^p \subseteq R'$. Let $f \in R'$. Then $df = \sum_j \partial_{z_j}(f)\,dz_j = 0$ in $\Omega_{E/k}$ (Volume 5, Lemma 4.4.1, parts 1 and 4), so $f = g^p$ with $g \in E$ by the fact (F1) of Volume 5, Section 4.4. The element $g$ is a root of $X^p - f \in R[X]$, so it is integral over $R$. A regular local ring is integrally closed (Volume 1, Corollary 1.3.13), so $g \in R$. The coefficients $g_c^p$ are unique, and $g_c$ is unique because $g \mapsto g^p$ is injective on the domain $R$.

Part 2. Assume first that $g_c = x^{\beta(c)}h_c$ for each $c$. Then $g_c^p z^c = h_c^p\, x^{p\beta(c)} z^c$, and the exponent of $x_i$ in $x^{p\beta(c)}z^c$ is $p\beta(c)_i + c_{x_i} \ge \alpha_i$. So $f \in x^\alpha R$. Conversely, let $f = x^\alpha h$ with $h = \sum_c h_c^p z^c$. For $c \in Q$ and $1 \le i \le r$ write $\alpha_i + c_{x_i} = p\,q_i + c'_i$ with $0 \le c'_i < p$, and let $c' \in Q$ be $c$ with the exponent of $x_i$ replaced by $c'_i$. Then $x^\alpha z^c = (x^{q})^p z^{c'}$ with $q = (q_1, \dots, q_r)$, and
$$f = \sum_c (x^{q}h_c)^p z^{c'}.$$
The map $c \mapsto c'$ is a bijection of $Q$, because $c_{x_i} \mapsto (\alpha_i + c_{x_i}) \bmod p$ is a bijection of $\{0, \dots, p-1\}$. By the uniqueness in part 1, $g_{c'} = x^{q}h_c$. We have $\alpha_i - c'_i = p q_i - c_{x_i}$ with $0 \le c_{x_i} \le p - 1$, so $\lceil(\alpha_i - c'_i)/p\rceil = q_i$, that is, $q = \beta(c')$. So $g_{c'} \in x^{\beta(c')}R$ for each $c' \in Q$. $\square$

For $v \in R$ and $\alpha \in \mathbb{N}^r$ let
$$I_\alpha(v) = \big(\alpha_1 v + x_1\partial_{x_1}v, \dots, \alpha_r v + x_r\partial_{x_r}v, \partial_{y_1}v, \dots, \partial_{y_s}v\big) \subseteq R.$$

**Proposition 2.8.9 (monomial log Jacobian ideals).** Let $f \in R$, and let $\alpha \in \mathbb{N}^r$.

1. $J_D(f) \subseteq x^\alpha R$ if and only if $f \in R^p + x^\alpha R$.
2. If $f = B^p + x^\alpha v$ with $B, v \in R$, then $J_D(f) = x^\alpha I_\alpha(v)$.
3. $J_D(f) = x^\alpha R$ if and only if $f = B^p + x^\alpha v$ with $B, v \in R$ and $I_\alpha(v) = R$. In this case $I_\alpha(v) = R$ holds for each such decomposition of $f$.
4. $I_\alpha(v) = R$ if and only if (i) $v$ is a unit and $p \nmid \alpha_i$ for some $i$, or (ii) $\partial_{y_j}v$ is a unit for some $j$.

Lean: `Singularity.IsCoordinateFamily.derivLogJacobian_le_span_iff` (part 1, for a reduced ring), `Singularity.derivLogJacobian_pow_add_prod_mul` (part 2), `Singularity.IsCoordinateFamily.derivLogJacobian_eq_span_iff` (part 3, for a domain) and `Singularity.residualDerivLogJacobian_eq_top_iff` (part 4, for a local ring), with $J_D(f)$ as `Singularity.derivLogJacobian`. They assume a family of coordinates. When $\kappa = k$, each regular system of parameters is a family of coordinates for some derivations (`Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters`, with no open Prop). The case $\kappa \ne k$ is not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal.

*Proof.* Part 2. By Volume 5, Lemma 4.4.4, part 1, $J_D(f) = J_D(x^\alpha v)$. We have $x_i\partial_{x_i}(x^\alpha v) = x^\alpha(\alpha_i v + x_i\partial_{x_i}v)$ and $\partial_{y_j}(x^\alpha v) = x^\alpha\partial_{y_j}v$, because $\partial_{y_j}(x_i) = 0$. These are the generators of $J_D(x^\alpha v)$.

Part 1. If $f \in R^p + x^\alpha R$, part 2 gives $J_D(f) \subseteq x^\alpha R$. Conversely, assume $J_D(f) \subseteq x^\alpha R$, and write $f = \sum_c g_c^p z^c$ as in Lemma 2.8.8. We show that $g_c \in x^{\beta(c)}R$ for each $c \ne 0$. Since $\partial(g^p) = 0$ for each derivation $\partial$,
$$x_i\partial_{x_i}f = \sum_c (c_{x_i}g_c)^p z^c, \qquad \partial_{y_j}f = \sum_{c : c_{y_j} \ge 1} (c_{y_j}g_c)^p z^{c - e_{y_j}},$$
where $c_{y_j}$ is the exponent of $y_j$, $e_{y_j}$ is its unit vector, and we use $m^p = m$ for $m \in \mathbb{F}_p$. Both sums are decompositions as in Lemma 2.8.8, part 1, because $c \mapsto c - e_{y_j}$ is injective. Let $c \ne 0$. If $c_{x_i} \ne 0$ for some $i$, then $x_i\partial_{x_i}f \in x^\alpha R$ and Lemma 2.8.8, part 2, give $c_{x_i}g_c \in x^{\beta(c)}R$, and $c_{x_i}$ is a unit of $\mathbb{F}_p$. If all $c_{x_i} = 0$, then $c_{y_j} \ge 1$ for some $j$, and $\partial_{y_j}f \in x^\alpha R$ gives $c_{y_j}g_c \in x^{\beta(c - e_{y_j})}R$. The vectors $c$ and $c - e_{y_j}$ have the same exponents of the $x_i$, so $\beta(c - e_{y_j}) = \beta(c)$. Now Lemma 2.8.8, part 2, applied to $f - g_0^p = \sum_{c \ne 0} g_c^p z^c$, gives $f - g_0^p \in x^\alpha R$.

Part 3. If $J_D(f) = x^\alpha R$, part 1 gives $f = B^p + x^\alpha v$. For each such decomposition, part 2 gives $x^\alpha I_\alpha(v) = x^\alpha R$, and $I_\alpha(v) = R$ because $R$ is a domain. The converse is part 2.

Part 4. The ring $R$ is local, so a finitely generated ideal is $R$ if and only if one of its generators is a unit. The generator $\alpha_i v + x_i\partial_{x_i}v$ is $\alpha_i v$ modulo $\mathfrak{m}$, since $x_i \in \mathfrak{m}$. It is a unit if and only if $\alpha_i \ne 0$ in $k$ and $v$ is a unit. $\square$

Part 1 with $\alpha = 0$ is empty, and part 3 with $\alpha = 0$ says: $J_D(f) = R$ if and only if some $\partial_{y_j}(f)$ is a unit. The next proposition uses that the residue field is $k$, so that each $y_j$ is a regular parameter (Lemma 2.8.2, part 3).

**Proposition 2.8.10 (the monomial form).** Assume that $\kappa = k$. Let $f \in R$ with $J_D(f) = x^\alpha R$ for some $\alpha \in \mathbb{N}^r$. Then one of these holds.

- (A) $f = B^p + u\,x^\alpha$ with $B \in R$, a unit $u$, and $p \nmid \alpha_i$ for some $i$.
- (B) $f = B^p + (x^{\alpha'})^p\, x^\rho\, t$ with $B \in R$, $\alpha = p\alpha' + \rho$, $0 \le \rho_i < p$, and an element $t$ such that $(x_1, \dots, x_r, t)$ together with $s - 1$ of the $y_j$ is a regular system of parameters of $R$.

In both cases $f$ is monomial modulo $p$-th powers in $R$, of the ramified type (Volume 5, Definition 4.3.4).

Lean: `Singularity.IsCoordinateFamily.normalForm` (the forms (A) and (B), for a local domain with a family of coordinates in the maximal ideal, when each residue class is a $p$-th power) and `Singularity.isMonomialModPow_of_isRegularSystemOfParameters` (the last claim). The second one has no open Prop: for each regular system of parameters of $R$ there are derivations with which it is a family of coordinates, and each $f$ whose log Jacobian ideal for them is a monomial is monomial modulo $p$-th powers.

Status: a result of this project. The proof is new, and it is not yet in a journal.

*Proof.* By Proposition 2.8.9, part 3, $f = B^p + x^\alpha v$ with $I_\alpha(v) = R$. If (i) of Proposition 2.8.9, part 4, holds, we have (A) with $u = v$. Assume that (i) does not hold. Then (ii) holds: $\partial_{y_j}v$ is a unit for some $j$.

If $v$ is a unit, then $p \mid \alpha_i$ for all $i$, since (i) does not hold. The class of $v$ in $\kappa = k$ is a $p$-th power, because $k$ is perfect: $v \equiv e^p$ modulo $\mathfrak{m}$ with $e \in k$. Let $v_1 = v - e^p \in \mathfrak{m}$. Then $\partial_{y_j}v_1 = \partial_{y_j}v$ is a unit, and $f = (B + x^{\alpha/p}e)^p + x^\alpha v_1$. So we may assume that $v \in \mathfrak{m}$.

Let $v \in \mathfrak{m}$ with $\partial_{y_j}v$ a unit. Write $v = \sum_l a_l z_l$ with $a_l \in R$. Then $\partial_{y_j}v = a_{y_j} + \sum_l z_l\,\partial_{y_j}(a_l) \equiv a_{y_j}$ modulo $\mathfrak{m}$, where $a_{y_j}$ is the coefficient of $y_j$. So $a_{y_j}$ is a unit. In the $k$-vector space $\mathfrak{m}/\mathfrak{m}^2$ the classes of the $z_l$ are a basis, and the class of $v$ has the nonzero coefficient $\bar{a}_{y_j}$ at $y_j$. So we can replace the class of $y_j$ by the class of $v$ and get a basis. By Volume 1, Lemma 1.1.1, the lifts generate $\mathfrak{m}$, so they are a regular system of parameters (as in the proof of Volume 5, Proposition 4.3.11). Let $t = v$ and write $\alpha = p\alpha' + \rho$ with $0 \le \rho_i < p$. Then $f = B^p + (x^{\alpha'})^p x^\rho t$. This is (B).

In case (A), take $h = B$, $g = 1$, the regular system of parameters $(x, y)$ and the exponents $\alpha$ on the $x_i$ and $0$ on the $y_j$. Some $\alpha_i$ is prime to $p$. In case (B), take $h = B$, $g = x^{\alpha'} \ne 0$, $u = 1$, the new regular system of parameters, and the exponents $\rho$ on the $x_i$, $1$ on $t$ and $0$ on the other parameters. The exponent $1$ is prime to $p$. $\square$

**Corollary 2.8.11 (the step from a monomial log Jacobian ideal).** In the setting of Volume 5, Section 4.3, with $k$ perfect, let $E'/E$ be purely inseparable of degree $p$, let $w$ be a valuation of $E'$ with restriction $v$ to $E$, let $A \subseteq \mathcal{O}_v$ be an affine model of $E/k$ whose local ring $R$ at the center of $v$ is regular with residue field $k$, and let $\theta \in E' \setminus E$ with $f = \theta^p \in R$. Assume that $J_D(f) = x^\alpha R$ for a normal crossings divisor $D$ of $R$. Then $w$ has a regular center on an affine model of $E'/k$ that contains $A$.

Lean: `Singularity.hasRegularCenter_of_derivLogJacobian_eq_span_of_isRegularSystemOfParameters`, with no open Prop. It takes $[E' : E] = p$, the residue field $k$ of $R$ and a regular system of parameters $z$ of $R$. It gives derivations with which $z$ is a family of coordinates. Then for each $\theta \notin E$ with $\theta^p = f \in R$ and $J_D(f) = z^\alpha R$, computed with these derivations for a set $D$ of the $z_i$, it gives a regular center of $w$ on an affine model of $E'/k$ that contains $A$. Lean derives that $E'/E$ is purely inseparable (`Singularity.isPurelyInseparable_of_finrank_eq_prime`). The form for a given family of coordinates is `Singularity.hasRegularCenter_of_derivLogJacobian_eq_span`, and the form for the model $k[x]$ and a valuation centered at the origin is `Singularity.hasRegularCenter_of_derivLogJacobian_eq_span_mvPolynomial`. The monomial step of Volume 5 is `Singularity.monomialInseparableStep_of_prime` in Lean, and the case (B) with $\rho = 0$ is `Singularity.hasRegularCenter_of_eq_add_parameter`.

Status: a result of this project. The proof is new, and it is not yet in a journal. It puts Proposition 2.8.10 together with Volume 5, Theorem 4.3.14.

*Proof.* The ring $R$ is a localization of $A$, so it is essentially of finite type over $k$. By Proposition 2.8.10, $f$ is monomial modulo $p$-th powers in $R$. Volume 5, Theorem 4.3.14, gives the claim. $\square$

In case (B) with $\rho = 0$, the element $z = (\theta - B)/x^{\alpha'}$ has $z^p = t$, a regular parameter, and $R[z]$ is a regular local ring (Volume 5, Proposition 4.3.11, case 2). In the other cases the proof of Theorem 4.3.14 uses the toric chart $A[U_1, \dots, U_d]$ of Volume 5, Lemma 4.3.12. This chart is not the normalization of $R$ in $E'$. We do not prove a statement on the normalization of $R[z]/(z^p - a)$. The normalization is not regular in general: for $p = 2$ and $z^2 = x_1x_2$ the ring $R[z]$ is the normalization and it is not regular (Exercise 4).

Comparison with Volume 5. Section 4.4 proves that $J_D(f)$ is principal for some $D$ if and only if $f$ is foliated monomial (Corollary 4.4.17), and that a foliated monomial element gives the step (Theorem 4.4.11). It does not prove Proposition 2.8.10. A principal ideal that is not a monomial in $D$ does not give the monomial form: Example 4.4.20 of Volume 5 is foliated monomial and not monomial modulo $p$-th powers. Section 4.5 treats the case D for special equations $z^p = g(x^p) + Gx + b$ (Theorem 4.5.16), and it does not use log Jacobian ideals. So Proposition 2.8.10 is the new piece of this part. It gives the monomial form of Definition 4.3.4 directly, with no first integral.

### The monomial Jacobian statement

**Definition 2.8.12 (the monomial Jacobian statement).** Let $(F, \nu) \in \mathcal{C}(n, k)$. The statement $\mathrm{MJ}(F, \nu)$ is the following. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular, and let $f \in A \setminus M^p$. Then there are an affine model $A'$ of $M/k$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$ whose local ring $R'$ at the center of $\nu$ is regular, a normal crossings divisor $D = \{x_1, \dots, x_r\}$ of $R'$ and $\alpha \in \mathbb{N}^r$ with $J_D(f) = x^\alpha R'$. The statement $\mathrm{MJ}(n, k)$ is: $\mathrm{MJ}(F, \nu)$ holds for each $(F, \nu) \in \mathcal{C}(n, k)$.

Lean: `Singularity.MonomialJacobian` ($\mathrm{MJ}(F, \nu)$, for each valuation ring of $F$) and `Singularity.MonomialJacobianInDim` ($\mathrm{MJ}(n, k)$). These are Props, not theorems. In the Lean form the divisor $D$ is a part of a family of coordinates of $R'$ that generates the maximal ideal and has $\dim R'$ elements (`Singularity.HasMonomialLogJacobian`).

A stronger form of the statement asks for a sequence of blow-ups along $\nu$ in regular centers. A blow-up of $\operatorname{Spec} A$ in a center with the ideal $(g_1, \dots, g_c)$ has the affine charts $A[g_a/g_b : a \ne b]$, and the chart that contains the center of $\nu$ lies in $\mathcal{O}_\nu$. So the form with blow-ups implies Definition 2.8.12. We use only the weaker form. By Lemma 2.8.2, the residue field of $R'$ is $k$, so Proposition 2.8.10 applies to $R'$.

**Proposition 2.8.13 (the kernel gives local uniformization along $\nu$).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and assume $\mathrm{MJ}(F, \nu)$. Then $\nu$ has local uniformization.

Lean: `Singularity.hasLocalUniformization_of_monomialJacobian`, for a perfect field $k$ and each valuation of a function field $F/k$, not only the pairs of $\mathcal{C}(n, k)$. It takes the theorem of Temkin as the hypothesis `Singularity.localUniformization_inseparable`, a Prop that the library does not prove. It has no other open Prop.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is bookkeeping of the cited results.

*Proof.* By Volume 3, Proposition 4.1.6, it is enough to find, for each finite $S \subseteq \mathcal{O}_\nu$, a regular center of $\nu$ on an affine model of $F/k$ that contains $S$. Let $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ be the tower of Theorem 2.8.3 for $S$. We check the hypothesis of part 4 of Theorem 2.8.3. Let $1 \le i \le r$, and let $A_0 \subseteq \mathcal{O}_\nu$ be an affine model of $M_{i-1}/k$ that contains $S^q$ and has a regular local ring at the center of $\nu$. By Volume 5, Lemma 4.3.3, there is $\theta \in M_i \setminus M_{i-1}$ with $f = \theta^p \in A_0$ and $f \notin M_{i-1}^p$. The field $M_{i-1}$ satisfies $k \subseteq M_{i-1} \subseteq F$ and $[F : M_{i-1}] < \infty$. So $\mathrm{MJ}(F, \nu)$ gives $A'$ with $A_0 \subseteq A' \subseteq \mathcal{O}_\nu$, a regular local ring $R'$ at the center and $J_D(f) = x^\alpha R'$. The residue field of $R'$ is $k$ (Lemma 2.8.2). Corollary 2.8.11, with $E = M_{i-1}$, $E' = M_i$ and $w$ the restriction of $\nu$ to $M_i$, gives a regular center of $\nu$ on an affine model of $M_i/k$ that contains $A' \supseteq S^q$. Part 4 of Theorem 2.8.3 gives the claim. $\square$

The same proof with Volume 5, Corollary 4.4.17 and Theorem 4.4.11 in place of Corollary 2.8.11 needs only that $J_D(f)$ is principal. So the hypothesis "principal" is enough for Proposition 2.8.13. The monomial form is stronger, and Proposition 2.8.10 shows what it gives on the model: the equation of Definition 4.3.4 itself.

**Proposition 2.8.14 (dimension one).** $\mathrm{MJ}(1, k)$ holds. More exactly, in Definition 2.8.12 with $n = 1$ we can take $A' = A$ and $D = \{x\}$, where $x$ is a regular parameter of $R = R'$.

Lean: `Singularity.monomialJacobianInDim_one` (tamnd/singularity-lean#851), with no open Prop, for a perfect field $k$ of characteristic $p$. The form for one pair of the class is `Singularity.IsInT7Class.monomialJacobian_one`, with $A' = A$. The form for an algebraically closed field is `Singularity.monomialJacobianInDim_one_of_isAlgClosed`. The proof applies `Singularity.monomialJacobian_of_forall_ringKrullDim_eq_one` with Lemma 2.8.2, part 3 (`Singularity.IsInT7Class.localDomain`). The hypothesis of that theorem, and of `Singularity.monomialJacobian_of_forall_exists_coordinate`, now asks only for the fields $M$ with $[F : M] < \infty$, as Definition 2.8.12 does (#851). The step in one ring is `Singularity.IsCoordinateFamily.monomialJacobian_dim_one`. It gives $J_{\{x\}}(f) = x^mR$ and $f = B^p + u\,x^m$ with a unit $u$ and $p \nmid m$, in a noetherian local domain with one coordinate $x$ that generates the maximal ideal.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* By Lemma 2.8.2, $R$ is a regular local ring of dimension 1 with residue field $k$. So it is a discrete valuation ring with a parameter $x$, and $(x)$ is a family of coordinates. Since $f \notin M^p$, Volume 5, Lemma 4.4.4, part 2, gives $J_\emptyset(f) = (\partial_x f) \ne 0$. Then $J_{\{x\}}(f) = (x\,\partial_x f)$ is a nonzero ideal of the discrete valuation ring $R$, so it is $x^mR$ for some $m \ge 1$. $\square$

Proposition 2.8.14 with Proposition 2.8.13 gives local uniformization for the pairs of $\mathcal{C}(1, k)$. This is known for all valuations of curves (Volume 3, Proposition 4.1.7). The point is a check of the chain in the smallest case. Volume 5, Section 4.4, part "What stays open", says that $\mathrm{WLM}(1, k)$ has only a sketch of proof. Propositions 2.8.14 and 2.8.10 give the monomial form with a complete proof, but only for the pairs of $\mathcal{C}(1, k)$, not for all valuations as $\mathrm{WLM}(1, k)$ asks.

**Corollary 2.8.15 (the kernel and the open cases of dimension 4).** Let $k$ be algebraically closed.

1. If $\mathrm{MJ}(4, k)$ holds, then $\mathrm{LU}_4$ holds (Definition 2.7.1).
2. If $\mathrm{MJ}(F, \nu)$ holds for each $(F, \nu)$ of the cell of the kernel K1, then Conjecture 2.7.10 holds.

This statement is not in Lean in this form. Part 1 for the pairs of $\mathcal{C}(4, k)$ is `Singularity.hasLocalUniformization_of_monomialJacobianInDim` with $n = 4$ (tamnd/singularity-lean#838). It takes the theorem of Temkin and $\mathrm{MJ}(n, k)$ as hypotheses, and it gives local uniformization of each pair of $\mathcal{C}(n, k)$. The step from these pairs to all valuations (Theorem 2.7.5) and part 2 are not in Lean.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is bookkeeping of the cited results.

*Proof.* Part 1. Let $F/k$ have transcendence degree 4, and let $\nu$ be a valuation of $F/k$. If $\nu$ has rank at least 2 or $d \ge 1$, Theorem 2.7.5 gives local uniformization. This covers the trivial valuation, which has $d = 4$. Otherwise $\nu$ has rank one and $d = 0$, so $F\nu = k$ because $k$ is algebraically closed, and $(F, \nu) \in \mathcal{C}(4, k)$. Proposition 2.8.13 applies. Part 2 is Proposition 2.8.13 for the pairs of the cell. $\square$

**Problem 2.8.16 (the monomial Jacobian statement in dimension $n$).** Prove $\mathrm{MJ}(n, k)$.

Status: open for $n \ge 4$. Proposition 2.8.14 proves it for $n = 1$. Theorem 11.11.9 proves it for $n = 2$. That theorem is a result of this project, and no outside referee has read its proof. Theorem 11.13.8 proves $\mathrm{MJ}(F, \nu)$ for each pair with $s = 0$, in each dimension. It is also a result of this project, and no outside referee has read its proof. Theorem 11.14.12 proves $\mathrm{MJ}(F, \nu)$ for each pair with $\Gamma \cong \mathbb{Z}$, in each dimension. It is also a result of this project, and no outside referee has read its proof. For $n = 3$ the text does not prove this for the pairs with $s = 1$, or for the pairs with $s = 2$ whose value group is not finitely generated. Theorem 11.15.7 shows that the method of Section 11.14 does not reach all pairs with $s = 1$: for each $n \ge 3$ there is a pair with $s = 1$ and $\Gamma \cong \mathbb{Z}^{n-1}$ that has no arc chart. It is a result of this project, and no outside referee has read its proof. Theorem 11.16.10 shows that this also happens in the complete case: for each $n \ge 3$ there is a pair with $s = 1$ and $\Gamma \cong \mathbb{Z}^{n-1}$ in the complete case that has no arc chart. Corollary 11.16.8 proves $\mathrm{MJ}$ on each subfield of finite index with the same value group of a rational arc pair. Both are results of this project, and no outside referee has read their proofs. Theorem 11.17.5 proves the conclusion of $\mathrm{MJ}$ for one subfield, one model and one element along a curve of high contact, for each pair: the contact must be larger than $\min(\lceil\beta_0/2\rceil, \beta_1)$, where $\beta_0$ and $\beta_1$ are two orders of the Jacobian of the element along the curve. Proposition 11.17.6 shows that for the pairs of rational rank one with a value group that is not finitely generated, a translation of the parameters by polynomials keeps the contact below a finite bound. So $\mathrm{MJ}$ for these pairs stays open (Problem 11.17.8). Both are results of this project, and no outside referee has read their proofs. The Prop `Singularity.MonomialJacobianInDim` states $\mathrm{MJ}(n, k)$ in Lean. Lean proves it for $n = 1$ (`Singularity.monomialJacobianInDim_one`) and for no $n \ge 2$.

Local uniformization is known for $n \le 3$ (Theorem 2.1.4 and Volume 3), but local uniformization does not give $\mathrm{MJ}(n, k)$ in a direct way. One obstacle is the transformation law: Volume 5, Corollary 4.4.19, keeps $J_D(f)$ only for blow-ups of strata of $D$, and a blow-up of a center that is not a stratum can make a principal ideal not principal (Volume 5, Example 4.4.22). Volume 5, Section 4.4, says that the existence of a principal $J_D(f)$ is open for $n \ge 4$, and that it is not known if $J_D(f)$ becomes principal on some model along a valuation with a defect. These two statements apply to $\mathrm{MJ}(n, k)$ also, because a monomial ideal is principal.

### The relation to the property M

In this part $k$ is algebraically closed, $m \ge 1$, and $(F, \nu)$ is in the Setting of Section 3.50: $\operatorname{trdeg}_k F = m + 1$, $\nu$ has rank one, $\Gamma_F$ has rational rank $m$, and $F\nu = k$. For $m = 3$ this is the row $(r, s) = (3, 1)$ of Section 2.7, so it contains the cells of K1 and K2. By Proposition 3.50.7, the property M of Proposition 2.7.8 holds for $F$ if and only if $F$ has a good ring (Definition 3.50.1), and then $\nu$ has local uniformization.

**Proposition 2.8.17 (case R keeps a good ring).** Let $(F, \nu)$ be in the Setting of Section 3.50, and let $L$, $K_0$ and $M_0 \subsetneq \dots \subsetneq M_r$ be as in Theorem 2.8.3.

1. Each $M_i$ and $L$ are in the Setting of Section 3.50.
2. $L$ has a good ring if and only if $K_0$ has a good ring. So M($L$) holds if and only if M($K_0$) holds.
3. If $M_{i-1}$ has a good ring and the step $M_i/M_{i-1}$ is in case R, then $M_i$ has a good ring.
4. If $M_j$ has a good ring and all the steps $M_i/M_{i-1}$ with $i > j$ are in case R, then $F$ has a good ring, M($F$) holds, and $\nu$ has local uniformization.

This statement is not in Lean. Good rings are defined in Lean as `Singularity.IsGoodRing` (tamnd/singularity-lean#830), but the claims of the statement on good rings are not proved there. Part 1 is in Lean in the form of the class: each $M_i$ is in the class by `Singularity.IsInT7Class.exists_pthRoot_tower`, $L$ is in the class by `Singularity.IsInT7Class.of_finiteDimensional`, and `Singularity.IsInT7Class.rationalRank_eq_and_index_le` keeps the rational rank. Part 3 for the property M in place of a good ring is `Singularity.T7PropertyMStep.propertyM_pthRootStep_ramified`. It proves the Prop `Singularity.PropertyMPthRootStepRamified` from the Prop `Singularity.PropertyMRamifiedRadicalStep`, which is Lemma 3.50.10 with $\ell = p$ together with Proposition 3.50.7. `Singularity.T7GoodRing.propertyMRamifiedRadicalStep` (#861) proves this Prop from one open Prop, `Singularity.T3Assembly.RationalM` (Theorem 3.47.2, case (a)). Lemma 3.50.6 for $A = k$ (`Singularity.T7GoodRing.goodRingMonomialOfPropertyM`) and Proposition 3.50.5 (`Singularity.T7GoodRing.goodRingLeHenselization`) are proved in Lean with no hypothesis. The chart of Lemma 3.50.10 is proved in Lean with no open Prop (`Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`).

Status: a result of this project. The proof is new, and it is not yet in a journal. Parts 3 and 4 rest on Lemma 3.50.10 and Proposition 3.50.7, which are results of this project with cited input.

*Proof.* Part 1. By Proposition 2.8.4, each $M_i$ and $L$ have transcendence degree $m + 1$, rank one, residue field $k$ and the rational rank of $\Gamma_F$, which is $m$.

Part 2. Let $S$ be a good ring of $L$ with parameters $(x_1, \dots, x_m, t)$. The map $\varphi$ is a ring isomorphism with $\varphi(k) = k$. If $S$ is a localization of $k[c_1, \dots, c_l]$, then $\varphi(S)$ is a localization of $k[\varphi(c_1), \dots, \varphi(c_l)]$, so it is essentially of finite type over $k$. It is a regular local ring with fraction field $K_0$ and the regular system of parameters $(\varphi(x), \varphi(t))$. Since $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$, the ring $\varphi(S)$ is dominated by $\nu$. The values $\nu(\varphi(x_i)) = q\,w(x_i)$ are linearly independent over $\mathbb{Q}$. So $\varphi(S)$ is a good ring of $K_0$. The converse is the same argument with $\varphi^{-1}$. The last claim is Proposition 3.50.7.

Part 3. Let $E = M_{i-1}$ and $a = a_i$. In case R there is $g \in E$ with $\nu(a - g^p) = \delta(a)$, and $\nu(a - g^p) \notin p\Gamma_E$ by Theorem 2.8.6, part 1. Let $\theta' = b_i - g$. Then $\theta'^p = a - g^p$ and $M_i = E(\theta')$. Lemma 3.50.10 with $\ell = p$ and the element $a - g^p$ gives a good ring of $M_i$. Corollary 3.50.11, part 2, gives the same, since $e_i = p$ in case R.

Part 4 follows from part 3 by induction on $i$, and from Proposition 3.50.7. $\square$

Part 4 with $j = 0$ needs a good ring of $K_0$. Theorem 2.8.3 gives only a regular center of $\nu$ on $K_0$ whose model contains $S^q$. It does not give parameters with values that are linearly independent over $\mathbb{Q}$. The text does not prove that $K_0$ has a good ring, and Section 3.50 says that Proposition 3.50.7 does not show that local uniformization gives a good ring. So this arrow is open.

**Proposition 2.8.18 (one step in case D over a rational base, Volume 5, Theorem 4.8.6).** Let $u_1, \dots, u_m, x \in F$ be algebraically independent over $k$, let $K_0' = k(u_1, \dots, u_m)$, and assume that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$ and $\Gamma_F = \bigoplus_i \mathbb{Z}\nu(u_i)$. Let $E = K_0'(x)$, and assume that $F = E(\theta)$ with $\theta^p \in E \setminus E^p$. Then the step $F/E$ is in case D, and $F$ has a good ring.

This statement is not in Lean in this form. `Singularity.T7PropertyMStep.propertyM_pthRootStep_rationalBase` proves a form for the property M, with no open Prop. Its hypotheses are: $k$ is algebraically closed, $\operatorname{trdeg}_k F = m + 1$, $\nu$ has rank one, $F\nu = k$, the rational rank is $m$, the values of nonzero elements $u_1, \dots, u_m$ generate $\Gamma_F$, and $\theta^p \in k(u, x)$ is not a $p$-th power in $k(u, x)$. It gives case D for the step $E(\theta)/E$, the property M of $F$ and local uniformization of $\nu$. It does not ask that $u, x$ are algebraically independent, that the values $\nu(u_i)$ are linearly independent, or that $F = E(\theta)$. Its proof uses Target T1 in place of Volume 5, Theorem 4.8.6. The good ring of the statement is not in Lean, although good rings are defined there (`Singularity.IsGoodRing`).

Mark: a consequence of results of this handbook. The step is in case D because $\Gamma_E = \Gamma_F$ and $E\nu = F\nu = k$, so $F/E$ is immediate (Theorem 2.8.6, part 3). The extension $F/K_0'$ is immediate, because $\Gamma_{K_0'} \supseteq \bigoplus_i\mathbb{Z}\nu(u_i) = \Gamma_F$. Volume 5, Theorem 4.8.6, gives $y \in F$ with $F \subseteq K_0'(y)^h$. Then part 3 of Proposition 3.50.7 holds with the parameters $(u, y)$, so $F$ has a good ring. The hypothesis on $\Gamma_F$ is strong: it asks that the value group is generated by the values of $m$ elements of a transcendence basis.

Volume 5, Theorem 4.10.20, treats one more case of one step, over a field between $K_0'$ and $K_0'(y)^h$ with a finite distance $\Lambda(y)$. It gives a generator $z'$ of the henselization of the field above, and $z'$ is not necessarily in that field. Sections 4.8 and 4.10 of Volume 5 do not treat a tower of steps. The general case D is the next problem.

**Problem 2.8.19 (the immediate purely inseparable step).** Let $E$ be in the Setting of Section 3.50 with a good ring, let $a \in E \setminus E^p$, and let $F = E(a^{1/p})$ with $F/E$ immediate. Show that $F$ has a good ring.

Status: solved in the form M by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields. The field $F$ is in the Setting with the same $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$ as $E$ (Lemma 11.8.1, part 4). If $E$ is wild, Theorem 7.14.1, part 1, gives M($F$), and if $E$ is tame, Theorem 5.1.1 gives M($F$). Proposition 3.50.7, a result of this project with cited input, turns M($F$) into a good ring of $F$. The hypotheses that $E$ has a good ring and that $F/E$ is immediate are not needed. Theorem 7.14.1 is a result of this project with a complete written proof, and Theorem 5.1.1 is a claim of this project with a written proof. The proofs are new, they are not yet in a journal, and no outside expert has read them. The problem was open when this section was written, and we keep its statement as it was. This statement is not in Lean. Good rings are defined in Lean (`Singularity.IsGoodRing`, tamnd/singularity-lean#830), but the problem is not stated there. Its form for the property M is the Prop `Singularity.PropertyMPthRootStepDefect`, which asks for case D. By Theorem 2.8.6, part 3, case D is the immediate step. Lean proves this form for a finitely generated value group with no open Prop (`Singularity.T7PropertyMStep.propertyM_pthRootStepDefect_finitelyGenerated`), and for each $p$ and each $m$ with no named hypothesis (`Singularity.T7OpenProblems.propertyMPthRootStepDefect_holds`), from the Lean forms of Theorem 7.14.1, part 1, and Theorem 5.1.1 (`Singularity.T3Main.propertyMWildCorankOne_holds`, `Singularity.T2Proof.propertyMTameCorankOne_holds`).

This is the case $e = 1$ of Corollary 3.50.11, part 2, which Section 3.50 does not treat. By Lemma 2.8.7 the step has the defect $p$ over the henselization, and $a^{1/p} \notin E^h$. So Lemma 3.50.8, which treats steps inside the henselization, does not apply.

Section 3.54 does not solve this problem. It treats the Artin-Schreier defect step $\wp(\theta) = g$ over the henselization $N$ of $K(t)$, the step of Problem 3.50.20. It proves that a defect step $\wp(\theta) = A + Ct + Bt^p$ with $A, B, C$ in the henselization of $K = k(x_1, \dots, x_m)$ has a representative with $J = 1$ (Theorems 3.54.13 and 3.54.15 and Corollary 3.54.17, part 1). Under the hypotheses $\Gamma_E = \bigoplus_i\mathbb{Z}\nu(x_i)$ and $\lambda_E < \infty$ of Proposition 3.54.3, and with $A, B, C \in E \cap K_E^h$, it gives a good ring of the field above the step (Corollary 3.54.17, part 2). It leaves Questions 3.54.23 to 3.54.26 and Problem 3.50.20 open. It does not treat purely inseparable steps. In the tower of Theorem 2.8.3 all steps are purely inseparable, so Artin-Schreier steps do not occur there. They occur in the first decomposition of Section 2.7.

### The chain with its marks

The table lists the arrows from the theorem of Temkin to local uniformization of one valuation $(F, \nu) \in \mathcal{C}(n, k)$. It replaces the sketch of Remark 2.7.17 by exact statements. We do not change Section 2.7.

| Arrow | Statement | Mark |
|---|---|---|
| a finite purely inseparable $L/F$ with a regular center | [Tem13, Theorem 1.3.2], Theorem 2.7.15 | a theorem of the literature |
| $K_0 = L^q$ with a regular center that contains $S^q$, and the tower $M_i$ | Theorem 2.8.3 (Volume 5, Theorem 4.3.2) | proved in this handbook |
| each $M_i$ in $\mathcal{C}(n, k)$, the cells kept, the count of the cases | Lemma 2.8.2, Proposition 2.8.4 | proved in this section |
| each step is in case R or case D, R if and only if $e = p$ | Theorem 2.8.6 (Volume 5, Theorem 4.6.6, Corollary 4.6.7) | proved in this handbook |
| case D has the defect $p$ over $E^h$ | Lemma 2.8.7 | proved in this section |
| a monomial $J_D(a)$ gives the monomial form and the step | Propositions 2.8.9, 2.8.10, Corollary 2.8.11 | proved in this section, with Volume 5, Theorem 4.3.14 |
| $\mathrm{MJ}(F, \nu)$ gives local uniformization of $\nu$ | Proposition 2.8.13 | proved in this section |
| $\mathrm{MJ}(1, k)$ | Proposition 2.8.14 | proved in this section |
| $\mathrm{MJ}(2, k)$ | Theorem 11.11.9 | a result of this project; no outside referee has read the proof |
| $\mathrm{MJ}(F, \nu)$ for $s = 0$, each $n$ (the cell 2, and $n = 3$ with $s = 0$) | Theorem 11.13.8 | a result of this project; no outside referee has read the proof |
| $\mathrm{MJ}(F, \nu)$ for $\Gamma \cong \mathbb{Z}$, each $n$ (with $n = 3$ and $s = 2$) | Theorem 11.14.12 | a result of this project; no outside referee has read the proof |
| $\mathrm{MJ}(3, k)$ for $s = 1$, and for $s = 2$ with $\Gamma$ not finitely generated | Problem 2.8.16, Problem 11.13.13, Problem 11.15.11, Problem 11.16.11, Problem 11.17.8 | the text does not prove this |
| $\mathrm{MJ}(n, k)$ for $n \ge 4$ and $s \ge 1$ | Problem 2.8.16 | open |
| $\mathrm{MJ}(4, k)$ gives $\mathrm{LU}_4$ ($k$ algebraically closed) | Corollary 2.8.15 | proved in this section |
| a good ring of $K_0$ | Proposition 2.8.17, part 2 | open |
| case R keeps a good ring | Proposition 2.8.17, part 3 (Lemma 3.50.10) | proved in this handbook |
| case D keeps a good ring | Problem 2.8.19; one case in Proposition 2.8.18 | solved in the form M by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields; no outside referee has read the proofs |
| local solutions give a resolution in dimension 4 | Conjecture 2.7.13 | open |

### A worked example

**Example 2.8.20 (one step in characteristic 2).** Let $p = 2$, let $k$ be algebraically closed of characteristic 2, let $A = k[x, y]$, $E = k(x, y)$, $R = A_{(x, y)}$, and $f = x^3 + y^3$. In characteristic 2 we have $3 = 1$.

Step 1 (the ideals on $R$). We have $\partial_x f = x^2$ and $\partial_y f = y^2$. So $J_\emptyset(f) = (x^2, y^2) \ne 0$, and $f \notin E^2$ by Volume 5, Lemma 4.4.4, part 2. For the divisors of coordinates we get $J_{\{x\}}(f) = (x^3, y^2)$, $J_{\{y\}}(f) = (x^2, y^3)$ and $J_{\{x, y\}}(f) = (x^3, y^3)$.

Step 2 ($J_D(f)$ is not a monomial on $R$). Let $D = \{x_1, \dots, x_r\}$ be any normal crossings divisor of $R$, so $r \le 2$, and assume $J_D(f) = x^\alpha R$. By Volume 5, Lemma 4.4.4, part 3, $J_D(f) \subseteq J_\emptyset(f) = (x^2, y^2) \subseteq \mathfrak{m}^2$. So $x^\alpha \in \mathfrak{m}^2$, and $\alpha_1 + \dots + \alpha_r \ge 2$. For each derivation $\partial$ of $R$ the derivation $x_1 \cdots x_r\,\partial$ lies in $T_D$, so $x_1 \cdots x_r\, J_\emptyset(f) \subseteq J_D(f)$. If $r = 0$, then $J_\emptyset(f) = (x^2, y^2)$ is principal; but it is $\mathfrak{m}$-primary, and a principal ideal of $R$ has height at most 1. If $r = 1$, then $\alpha_1 \ge 2$ and $x_1(x^2, y^2) \subseteq x_1^{\alpha_1}R$, so $(x^2, y^2) \subseteq x_1R$; this is false, because $x_1R$ is a prime of height 1 and $(x^2, y^2)$ is $\mathfrak{m}$-primary. If $r = 2$ and $\alpha_1 \ge 2$, then $x_1x_2(x^2, y^2) \subseteq x_1^2R$; since $x_1$ is prime and $x_2 \notin x_1R$, we get $(x^2, y^2) \subseteq x_1R$, which is false. In the same way $\alpha_2 \le 1$. So $\alpha = (1, 1)$, and $J_D(f) = (x_1\partial_{x_1}f, x_2\partial_{x_2}f) = x_1x_2R$. Then $\partial_{x_1}f = x_2 a$ and $\partial_{x_2}f = x_1 b$ with $(a, b) = R$, so $a$ or $b$ is a unit, and $J_\emptyset(f) = (x_2a, x_1b)$ contains $x_2$ or $x_1$. This is false, because $J_\emptyset(f) \subseteq \mathfrak{m}^2$. So for no $D$ is $J_D(f)$ a monomial in $D$.

Step 3 (the valuation). Let $y_1 = y/x$ and $s = y_1 - 1$. Then $E = k(x, s)$. Let $\nu$ be the monomial valuation of $k(x, s)$ with $\nu(x) = 1$ and $\nu(s) = \sqrt{2}$ (Volume 3, Lemma 1.6.1). Then $\Gamma_E = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, $E\nu = k$, and $\nu(y) = \nu(x) + \nu(1 + s) = 1$. So $R \subseteq \mathcal{O}_\nu$, the center of $\nu$ on $A$ is $(x, y)$, and $(E, \nu) \in \mathcal{C}(2, k)$. This valuation is an Abhyankar valuation, so case D cannot occur for it; the example shows the computation of the normal form, not the defect.

Step 4 (one blow-up). Blow up the closed point of $\operatorname{Spec} R$. Its ideal $(x, y)$ is a stratum of $D = \{x, y\}$, so Volume 5, Corollary 4.4.19, part 2, gives $J_{D'}(f) = (x^3, y^3)R_1$ at each point of the blow-up. In the chart $C_x = R[y_1]$ we have $y = xy_1$, $D'_x = \{x, y_1\}$, and $(x^3, y^3)R_1 = (x^3, x^3y_1^3)R_1 = x^3R_1$. We check this directly. In $C_x$ we have $f = x^3(1 + y_1^3)$. Then $x\partial_x f = 3x^3(1 + y_1^3) = x^3(1 + y_1^3)$ and $y_1\partial_{y_1}f = 3x^3y_1^3 = x^3y_1^3$, and $x^3 = x^3(1 + y_1^3) + x^3y_1^3$ in characteristic 2. So $J_{\{x, y_1\}}(f) = x^3R_1$ at the points where $y_1$ is a parameter. At a point where $y_1$ is a unit, the divisor is $\{x\}$, and $J_{\{x\}}(f) = (x^3(1 + y_1^3), x^3y_1^2) = x^3R_1$ because $y_1^2$ is a unit. In the chart $C_y$ we get $J_{D'}(f) = y^3R_1$ in the same way (Exercise 3). So after one blow-up, $J_{D'}(f)$ is a monomial at each point over the closed point.

Step 5 (the center and the normal form). On $C_x$ we have $\nu(x) = 1 > 0$, $\nu(y_1) = 0$ and $\nu(s) > 0$. So the center of $\nu$ on $A_1 = k[x, y_1] \supseteq A$ is $(x, s)$, and $R_1 = k[x, y_1]_{(x, s)}$ is regular with the regular system of parameters $(x, s)$ and residue field $k$. Here $y_1$ is a unit, $D' = \{x\}$, $\alpha = 3$ and $f = 0^2 + x^3 v$ with $v = 1 + y_1^3$. In characteristic 2, $1 + y_1^3 = (1 + y_1)(1 + y_1 + y_1^2)$ and $1 + y_1 = s$. The factor $1 + y_1 + y_1^2$ has the value $1 + 1 + 1 = 1$ at $y_1 = 1$, so it is a unit. Thus $v = s \cdot (\text{a unit})$, $v \in \mathfrak{m}$, and $\partial_s v = \partial_{y_1}(1 + y_1^3) = y_1^2$ is a unit. So we are in case (ii) of Proposition 2.8.9, part 4, and case (i) does not hold, because $v$ is not a unit. Proposition 2.8.10 gives (B): $(x, v)$ is a regular system of parameters, $\alpha = 2 \cdot 1 + 1$, and $f = 0^2 + x^2 \cdot x \cdot v$. At the other points of $C_x$ over the origin, with $y_1 \equiv c$ and $1 + c^3 \ne 0$, the element $v$ is a unit and $\alpha = 3$ is odd, so case (A) holds.

Step 6 (case R). We have $\nu(f) = 3 + \nu(v) = 3 + \sqrt{2}$, and $2\Gamma_E = 2\mathbb{Z} + 2\sqrt{2}\mathbb{Z}$ does not contain $3 + \sqrt{2}$. For each $g \in E$ the value $\nu(g^2)$ lies in $2\Gamma_E$, so $\nu(f - g^2) = \min(\nu(f), \nu(g^2)) \le \nu(f)$. So $\delta(f) = \nu(f)$ is a maximum at $g = 0$, and the step $E' = E(\theta)$ with $\theta^2 = f$ is in case R, with $e = 2$ (Theorem 2.8.6, part 1).

Step 7 (a regular center upstairs). Let $z = \theta/x$. Then $z^2 = xv$, and $R_1[z] \cong R_1[Z]/(Z^2 - xv)$ is not regular, because $Z^2 - xv$ lies in the square of the maximal ideal $(z, x, v)$. Let $U = \theta/x^2 = z/x$. Then $U^2 = v/x$, and $w(U) = (\sqrt{2} - 1)/2 > 0$. Let $B = k[x, y_1, U] \subseteq E'$. It contains $A$ and $\theta = x^2U$, and its fraction field is $E(U) = E(\theta) = E'$. Let $G = XT^2 + 1 + Y^3 \in k[X, Y, T]$. It has degree 1 in $X$, and its coefficients $T^2$ and $1 + Y^3$ have no common factor, so $G$ is irreducible. The map $k[X, Y, T] \to B$ with $X \mapsto x$, $Y \mapsto y_1$, $T \mapsto U$ is onto and kills $G$. Its kernel is a prime of height $3 - 2 = 1$ that contains $G$, so it is $(G)$. The center of $w$ on $B$ contains $x$, $s$ and $U$, so it is the maximal ideal of the point $X = 0$, $Y = 1$, $T = 0$. With $Y = 1 + S$ we get $1 + Y^3 = S + S^2 + S^3$ in characteristic 2, so $G = XT^2 + S + S^2 + S^3$ has the linear term $S$, and $G$ does not lie in the square of the maximal ideal $(X, S, T)$. So the local ring of $B$ at the center of $w$ is regular of dimension 2, with the regular system of parameters $(x, U)$. This is a direct check of the conclusion of Corollary 2.8.11 for this example. We do not claim that $B$ is the chart that the proof of Volume 5, Lemma 4.3.12, chooses.

### Exercises

1. Let $p = 3$, $R = k[x_1, y_1]_{(x_1, y_1)}$, $D = \{x_1\}$ and $\alpha = 4$. Compute $\beta(c)$ for the nine vectors $c \in Q$, and check Lemma 2.8.8, part 2, for $f = x_1^4 y_1^2$.
2. Let $R$ be a discrete valuation ring as in Proposition 2.8.14, and let $f = B^p + x^m v$ with $v$ a unit and $p \nmid m$. Show that $J_{\{x\}}(f) = x^mR$. What happens when $p \mid m$?
3. In Example 2.8.20, compute $J_{D'}(f)$ in the chart $C_y = R[x/y]$ in two ways: with Volume 5, Corollary 4.4.19, and directly from $f = y^3(1 + x_1^3)$ with $x_1 = x/y$. Find the points of $C_y$ over the origin where case (B) of Proposition 2.8.10 holds.
4. Let $p = 2$, $R = k[x_1, x_2]_{(x_1, x_2)}$ and $z^2 = x_1x_2$. Show that $R[z] \cong R[Z]/(Z^2 - x_1x_2)$ is normal (it is a hypersurface with an isolated singular point, so Serre's criterion applies [Mat, Section 23]), and that it is not regular. The element $f = x_1x_2$ is in case (A) of Proposition 2.8.10 for $D = \{x_1, x_2\}$. Deduce that the normalization of $R$ in $E(f^{1/p})$ need not be regular for an element $f$ of Proposition 2.8.10.
5. In Proposition 2.8.4, let all steps of the tower be in case R. Show that $(\Gamma_F : \Gamma_{K_0}) = [F : K_0]$. Give an example with $n = 1$, $F = k(t)$, the $t$-adic valuation and $K_0 = k(t^{p^2})$.

### What this section does not prove

This section does not prove local uniformization or resolution of singularities in positive characteristic and dimension 4 or more. These problems are open. It does not prove $\mathrm{MJ}(n, k)$ for $n \ge 4$ (Problem 2.8.16), and the text does not prove $\mathrm{MJ}(3, k)$. Theorem 11.11.9 proves $\mathrm{MJ}(2, k)$, Theorem 11.13.8 proves $\mathrm{MJ}(F, \nu)$ for the pairs with $s = 0$, and Theorem 11.14.12 proves it for the pairs with $\Gamma \cong \mathbb{Z}$. It does not prove that the field $K_0$ of Theorem 2.8.3 has a good ring. It does not solve Problem 2.8.19, the immediate purely inseparable step, and it does not solve Problem 3.50.20. Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields solves Problem 2.8.19 in the form M (see Problem 2.8.19). It does not prove a statement on the normalization of $R[z]/(z^p - a)$. It does not prove the conjectures of Section 2.7. It does not change Section 2.7, and Remark 2.7.17 stays a sketch there; the exact statements are in this section. It does not prove the theorem of Temkin, which it cites.

### Status

Theorem 2.8.3 is Volume 5, Theorem 4.3.2, with the theorem of Temkin [Tem13, Theorem 1.3.2] as input. Theorem 2.8.6 is Volume 5, Theorem 4.6.6 and Corollary 4.6.7. Lemma 2.8.2, Proposition 2.8.4, Lemma 2.8.7, Lemma 2.8.8, Propositions 2.8.9, 2.8.10, 2.8.13 and 2.8.14, and Corollaries 2.8.11 and 2.8.15 are proved here. Proposition 2.8.17 rests on Section 3.50, and Proposition 2.8.18 on Volume 5, Theorem 4.8.6, and Proposition 3.50.7. Problem 2.8.16 is open, and Problem 2.8.19 is solved in the form M by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields. Definition 2.8.1 is the structure `Singularity.IsInT7Class` in Lean (tamnd/singularity-lean#827). These statements are in Lean with no open Prop: Lemma 2.8.2, with finite generation in place of the form $\Gamma_M \cong \mathbb{Z}^r$ (#827), Proposition 2.8.4, part 2 (#827 and #783), Theorem 2.8.6 and Lemma 2.8.7 (#748), Lemma 2.8.8 and Propositions 2.8.9 and 2.8.10 for $\kappa = k$ (#813, with the theorem of Kunz), Corollary 2.8.11 (#755 and #813), Proposition 2.8.14 (#851), the form for the property M of Proposition 2.8.18 (#787), and the form for the property M of Problem 2.8.19, for a finitely generated value group (#787) and in general (`Singularity.T7OpenProblems.propertyMPthRootStepDefect_holds`). Theorem 2.8.3, parts 2 and 3, and Proposition 2.8.4, part 1, are in Lean for the pairs of the class, with the theorem of Temkin as a hypothesis (#838). Theorem 2.8.3, part 4, is in Lean when Target T7$^{\mathrm{rc}}$ gives each step (#838). Proposition 2.8.13 is in Lean with the theorem of Temkin as a hypothesis (#757), and Corollary 2.8.15, part 1, is in Lean for the pairs of the class with the same hypothesis (#838). Proposition 2.8.17, part 3, is in Lean for the property M from the Prop `Singularity.PropertyMRamifiedRadicalStep` (#787), and #861 proves this Prop from the open Prop `Singularity.T3Assembly.RationalM`. Definition 2.8.12 and Problem 2.8.16 are the Props `Singularity.MonomialJacobian` and `Singularity.MonomialJacobianInDim` (#757). Lean proves $\mathrm{MJ}(n, k)$ for $n = 1$ and for no $n \ge 2$. Good rings are defined in Lean (`Singularity.IsGoodRing`, #830). Proposition 2.8.4, part 3, Corollary 2.8.15, part 2, and the claims on good rings are not in Lean.

### Notes and references

The decomposition by steps of degree $p$ follows Temkin [Tem13] and Volume 5, Chapter 4. The log Jacobian ideal is the one of Volume 5, Section 4.4. The good rings and the property M are those of Sections 3.45 and 3.50.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Sections 15 and 23.
- [Kuh-book] F.-V. Kuhlmann, Valuation theory, book in preparation. Used: the henselization of a field of rank one lies in its completion.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Cited through Proposition 3.50.7 and Lemma 3.50.10.
