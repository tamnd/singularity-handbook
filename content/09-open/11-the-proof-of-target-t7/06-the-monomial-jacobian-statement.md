---
title: The monomial Jacobian statement
nodes: []
sources: [Tem13, CP08, CP09, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement

Sections 11.4 and 11.5 give one step of the tower when the log Jacobian ideal $J_D(f)$ is a monomial on some regular model. This section states this condition along a valuation as the statement $\mathrm{MJ}(F, \nu)$ of Section 2.8. We prove that it gives local uniformization of $\nu$, and so Target T7 in each cell where it holds for all pairs. We prove it in dimension one. Then we explain why it is hard. The ideal $J_D(f)$ does not see the $p$-th powers in $f$, but it changes under blow-ups, and the blow-ups of the strata of $D$ keep a monomial ideal monomial. Other blow-ups can make a principal ideal not principal. In case D of Section 11.3 the decompositions of $f$ never give a best approximation by $p$-th powers. $\mathrm{MJ}(n, k)$ is open for $n \ge 4$, and this section does not prove it.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, as in the rest of the chapter. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the cells of Definition 11.1.4, and the log Jacobian ideal of Definition 11.4.2. For a field $M$ with $k \subseteq M$ we write $M^p$ for the subfield of $p$-th powers. For a normal crossings divisor $D = \{x_1, \dots, x_r\}$ and $\alpha \in \mathbb{N}^r$ we write $x^\alpha = x_1^{\alpha_1} \cdots x_r^{\alpha_r}$.

### The statement

**Definition 11.6.1 (the monomial Jacobian statement).** Let $(F, \nu) \in \mathcal{C}(n, k)$. The statement $\mathrm{MJ}(F, \nu)$ is the following. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular, and let $f \in A \setminus M^p$. Then there are an affine model $A'$ of $M/k$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$ whose local ring $R'$ at the center of $\nu$ is regular, a normal crossings divisor $D = \{x_1, \dots, x_r\}$ of $R'$, and $\alpha \in \mathbb{N}^r$ with
$$J_D(f) = x^\alpha R'.$$
The statement $\mathrm{MJ}(n, k)$ is: $\mathrm{MJ}(F, \nu)$ holds for each $(F, \nu) \in \mathcal{C}(n, k)$. For a cell $c$ of Definition 11.1.4, *$\mathrm{MJ}$ holds in $c$* if $\mathrm{MJ}(F, \nu)$ holds for each pair $(F, \nu)$ in $c$.

Lean: `Singularity.MonomialJacobian` ($\mathrm{MJ}(F, \nu)$, for each valuation ring of $F$) and `Singularity.MonomialJacobianInDim` ($\mathrm{MJ}(n, k)$), in the module `Singularity.Valuation.T7MonomialJacobian` (tamnd/singularity-lean#757). These are Props, not theorems. In the Lean form the divisor $D$ is a part of a family of coordinates of $R'$ that generates the maximal ideal and has $\dim R'$ elements (`Singularity.HasMonomialLogJacobian`). The statement in a cell is not in Lean.

This is Definition 2.8.12. A stronger form asks for a sequence of blow-ups along $\nu$ in regular centers. A blow-up of $\operatorname{Spec}A$ in a center with the ideal $(g_1, \dots, g_c)$ has the affine charts $A[g_a/g_b : a \ne b]$, and the chart that contains the center of $\nu$ lies in $\mathcal{O}_\nu$. So the form with blow-ups gives Definition 11.6.1. We use only the weaker form. By Proposition 11.2.5, part 4, the residue field of $R'$ is $k$ and $\dim R' = n$. So Proposition 11.4.7 applies to $R'$, and the coordinates of $R'$ are a regular system of parameters.

The statement asks for each subfield $M$ of finite index because the fields of a tower of Proposition 11.1.6 are such subfields. It asks for a model above each given model $A$, because the tower must keep the set $S^q$ of Proposition 11.1.6 in the models.

### MJ gives local uniformization

**Proposition 11.6.2 (MJ gives local uniformization).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and assume $\mathrm{MJ}(F, \nu)$. Then $\nu$ has local uniformization.

Lean: `Singularity.hasLocalUniformization_of_monomialJacobian` (tamnd/singularity-lean#757), for a perfect field $k$ and each valuation of a function field $F/k$, not only the pairs of $\mathcal{C}(n, k)$. It takes the theorem of Temkin as the hypothesis `Singularity.localUniformization_inseparable`, a Prop that the library does not prove. It has no other open Prop. An older Lean analogue for all valuations is `Singularity.hasLocalUniformization_of_regularCenterInseparableStep`, with the step of degree $p$ as the hypothesis `Singularity.RegularCenterInseparableStep`.

Status: a result of this project. It is Proposition 2.8.13. The proof is new, and it is not yet in a journal. It is the proof of Theorem 11.1.8, part 1, with Corollary 11.5.10 in place of T7$^{\mathrm{rc}}$.

*Proof.* Let $S \subseteq \mathcal{O}_\nu$ be finite. We must find a regular center of $\nu$ on an affine model of $F/k$ that contains $S$. Theorem 11.1.5 gives $L$, $w$ and $B$. Proposition 11.1.6 gives $q$, the tower $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ with $M_i = M_{i-1}(b_i)$ and $a_i = b_i^p \in M_{i-1} \setminus M_{i-1}^p$, and the model $B_0$. Each $M_i$ contains $k$, and $[F : M_i]$ is finite.

We show by induction on $i$ that $\nu$ has a regular center on an affine model of $M_i/k$ that contains $S^q$. For $i = 0$ this is Proposition 11.1.6, part 2. Let $i \ge 1$, and let $A_0 \subseteq \mathcal{O}_\nu$ be an affine model of $M_{i-1}/k$ that contains $S^q$ and has a regular local ring at the center of $\nu$. We apply Section 11.5 with $E = M_{i-1}$, $E' = M_i$, $\theta_0 = b_i$, $w$ the restriction of $\nu$ to $M_i$, and $A = A_0$. By Lemma 11.5.2, part 2, there is $\theta \in M_i \setminus M_{i-1}$ with $f = \theta^p \in A_0$, and $f \notin M_{i-1}^p$ by part 1. Now $\mathrm{MJ}(F, \nu)$, with $M = M_{i-1}$, gives an affine model $A'$ of $M_{i-1}/k$ with $A_0 \subseteq A' \subseteq \mathcal{O}_\nu$, a regular local ring $R'$ at the center of $\nu$, and $J_D(f) = x^\alpha R'$. The ring $R'$ is a local domain essentially of finite type over $k$, with fraction field $M_{i-1}$, dominated by $\nu$. By Proposition 11.2.5, part 4, its residue field is $k$. The field $k$ is perfect, and $f \in A_0 \subseteq R'$. Corollary 11.5.10, with the model $A'$, gives a regular center of $\nu$ on an affine model of $M_i/k$ that contains $A' \supseteq S^q$. This ends the induction.

For $i = r$ we get an affine model of $F/k$ that contains $S^q$, lies in $\mathcal{O}_\nu$ and has a regular local ring at the center of $\nu$. Lemma 11.1.7, with $m = q$ for each $s \in S$, gives an affine model that contains $S$ with the same local ring. $\square$

The same proof with Volume 5, Corollary 4.4.17 and Theorem 4.4.11 in place of Corollary 11.5.10 needs only that $J_D(f)$ is principal. So the weaker hypothesis "principal" is enough for Proposition 11.6.2. The monomial form is stronger, and Proposition 11.4.7 shows what it gives on the model: the equation of Definition 11.5.1 itself.

### Dimension one

**Proposition 11.6.3 (dimension one).** $\mathrm{MJ}(1, k)$ holds. More exactly, in Definition 11.6.1 with $n = 1$ we can take $A' = A$ and $D = \{x\}$, where $x$ is a regular parameter of $R = R'$. Then $J_D(f) = x^mR$ with $m \ge 1$, and $f = B^p + u\,x^m$ with $B \in R$, a unit $u$ and $p \nmid m$. That is, case (A) of Proposition 11.4.7 always holds.

Lean: `Singularity.monomialJacobianInDim_one` (tamnd/singularity-lean#851), with no open Prop, for a perfect field $k$ of characteristic $p$. The form for one pair of the class is `Singularity.IsInT7Class.monomialJacobian_one`, with $A' = A$. The form for an algebraically closed field is `Singularity.monomialJacobianInDim_one_of_isAlgClosed`. The proof applies `Singularity.monomialJacobian_of_forall_ringKrullDim_eq_one` (#813) with Proposition 11.2.5, part 4 (`Singularity.IsInT7Class.localDomain`). The hypothesis of that theorem, and of `Singularity.monomialJacobian_of_forall_exists_coordinate` (#757), now asks only for the fields $M$ with $[F : M] < \infty$, as Definition 11.6.1 does (#851). Before #851 it asked for each field $M$ between $k$ and $F$, and for $M = k$ it never held. The step in one ring is `Singularity.IsCoordinateFamily.monomialJacobian_dim_one`. It gives $J_{\{x\}}(f) = x^mR$ with $m \ge 1$ and $f = B^p + u\,x^m$ with a unit $u$ and $p \nmid m$, in a noetherian local domain with one coordinate $x$ that generates the maximal ideal. `Singularity.monomialJacobian_dim_one_originLocalRing` gives this for $k[x]_{(x)}$ with no hypothesis.

Status: a result of this project. It is Proposition 2.8.14. The proof is new, and it is not yet in a journal. The last claim, that case (A) always holds, is new in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* By Proposition 11.2.5, part 4, $R$ is a regular local ring of dimension $1$ with residue field $k$. So it is a discrete valuation ring with a parameter $x$, and $(x)$ is a family of coordinates with $\tau = 0$. Since $f \notin M^p$, Lemma 11.4.3, part 4, gives $J_\emptyset(f) = (\partial_xf) \ne 0$. Then $J_{\{x\}}(f) = (x\,\partial_xf)$ is a nonzero ideal of the discrete valuation ring $R$, and it lies in $xR$. So it is $x^mR$ with $m \ge 1$. By Proposition 11.4.6, part 3, $f = B^p + x^mv$ with $I_m(v) = R$. There are no coordinates $y_j$, because $n = r = 1$. So by Proposition 11.4.6, part 4, the condition (i) holds: $v$ is a unit and $p \nmid m$. $\square$

Proposition 11.6.3 with Proposition 11.6.2 gives local uniformization for the pairs of $\mathcal{C}(1, k)$. This is known for all valuations of curves (Volume 3, Proposition 4.1.7). The point is a check of the chain in the smallest case. In dimension one the decomposition of Proposition 11.6.3 is a best approximation: the value $v(f - B^p) = m\,v(x)$ does not lie in $p\Gamma$, and Lemma 11.3.3, part 2, applies (Exercise 2). Lemma 11.6.8 below shows that this fails in case D.

### The cells

**Corollary 11.6.4 (MJ and the cells).**

1. If $\mathrm{MJ}(4, k)$ holds, then $\mathrm{LU}_4$ holds (Definition 2.7.1).
2. Let $n \ge 1$, and let $c$ be a cell of Definition 11.1.4 for this $n$, or the tame or the wild part of the cell 4. If $\mathrm{MJ}$ holds in $c$, then each pair in $c$ has local uniformization, and T7$^{\mathrm{rc}}$ and T7 hold in $c$.

This statement is not in Lean in this form. Part 1 for the pairs of $\mathcal{C}(4, k)$ is `Singularity.hasLocalUniformization_of_monomialJacobianInDim` with $n = 4$ (tamnd/singularity-lean#838). It takes the theorem of Temkin and $\mathrm{MJ}(n, k)$ as hypotheses, and it gives local uniformization of each pair of $\mathcal{C}(n, k)$. The step from these pairs to all valuations (Definition 2.7.1) and part 2 are not in Lean.

Status: a result of this project. Part 1 is Corollary 2.8.15, part 1. Part 2 replaces Corollary 2.8.15, part 2: the cell of the kernel K1 is the cell 3 for $n = 4$, and there the conclusion is now known from Target T1 (Theorem 11.2.10). The proof is new, and it is not yet in a journal. It is bookkeeping of the cited results.

*Proof.* Part 1. Let $F/k$ have transcendence degree 4, and let $\nu$ be a valuation of $F/k$. If $\nu$ has rank at least 2, or if its residue field has a positive transcendence degree over $k$, Theorem 2.7.5 gives local uniformization. This covers the trivial valuation. Otherwise $\nu$ has rank one, and its residue field is algebraic over $k$, so it is $k$, because $k$ is algebraically closed. Then $(F, \nu) \in \mathcal{C}(4, k)$, and Proposition 11.6.2 applies.

Part 2. Each pair in $c$ has local uniformization by Proposition 11.6.2. Theorem 11.1.8, part 2, gives T7$^{\mathrm{rc}}$ and T7 in $c$. $\square$

With the table of Definition 11.1.4, part 2 is new information only for the open cell: the cell 5, for $n \ge 4$. In the cells 1, 2 and 3 and in the tame part of the cell 4, Target T7 is known or claimed by other means (Section 11.1). In the wild part of the cell 4, Theorem 7.14.1 gives it, as a result of this project that no outside expert has read. For these cells $\mathrm{MJ}$ is a stronger statement than the conclusion, and we do not prove it there.

**Problem 11.6.5 (the monomial Jacobian statement in dimension $n$).** Prove $\mathrm{MJ}(n, k)$.

Status: open for $n \ge 4$. Proposition 11.6.3 proves it for $n = 1$. Theorem 11.11.9 proves it for $n = 2$. Theorem 11.11.9 is a result of this project, and no outside referee has read its proof. Theorem 11.13.8 proves $\mathrm{MJ}(F, \nu)$ for each pair with $s = 0$, in each dimension. This covers the cell 2 and the pairs of $\mathcal{C}(3, k)$ with $s = 0$. Theorem 11.13.8 is a result of this project, and no outside referee has read its proof. Theorem 11.14.12 proves $\mathrm{MJ}(F, \nu)$ for each pair with $\Gamma_F \cong \mathbb{Z}$, in each dimension. This covers the pairs of $\mathcal{C}(3, k)$ with $s = 2$ and a discrete value group, and a part of the cell 5. Theorem 11.14.12 is a result of this project, and no outside referee has read its proof. For $n \ge 3$ and $s \ge 1$ the other pairs stay open (Problems 11.13.12, 11.13.13, 11.14.15 and 11.17.8). Theorem 11.17.5 proves the conclusion of $\mathrm{MJ}$ along a curve of high contact for each pair, but it does not give $\mathrm{MJ}(F, \nu)$ for any new pair. Corollary 11.18.8 shows that a curve of high contact need not exist. It is a result of this project, and no outside referee has read its proof. Theorem 11.19.7 proves the conclusion of $\mathrm{MJ}$ along a surface, for an element adapted to a surface chart, at a good stage of the quadratic sequence of the surface, when a condition on exponents holds. In rational rank one this condition holds when a linear coefficient of $f$ has a value below the values of the transversal parameters (Corollary 11.19.9). Proposition 11.19.12 uses it to prove the conclusion of $\mathrm{MJ}$ for one pair of $\mathcal{C}(3, k)$, the field $M = F$, the model $k[x, y, z]$ and each $f$ with $\partial_zf \ne 0$. It does not give $\mathrm{MJ}(F, \nu)$ for any new pair. Theorem 11.20.6 extends this to the pairs of Proposition 11.19.11, the field $M = F$, every affine model and every $f \notin F^p$, and Corollary 11.20.8 adds the subfields $k(x^q, y^q, z^{qq'})$. Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 add the subfields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$, their Frobenius images, and $k(x^p, y^p, z)$ for each odd $p$. Theorem 11.23.7 and Corollaries 11.23.8 and 11.23.9 add, for each odd $p$, the fields $F^p(xP + Q)$ with $P, Q \in k(y, z)$ and $P \ne 0$, for example $F^p(x)$, $F^p(xz)$ and $F^p(z + cx)$, a larger class of fields $k(h, Y, \zeta)$ and $k(h, s, \zeta)$, and all the monomial subfields of index $p$ and $p^2$, so that for odd $p$ all the monomial subfields $M$ with $F^p \subseteq M \subseteq F$ satisfy the conclusion. Theorem 11.24.2 and Corollary 11.24.3 add, for each odd $p$, more fields $F^p(h)$ of index $p^2$ with a twisted curve element, among them $F^p(x + x^py)$, and for some pairs the field $F^p(x + x^py, z)$ of index $p$. No pair gets all the fields $M$ with $F^p \subseteq M \subseteq F$, for example $F^p(y + x^pz)$ stays open. Theorem 11.25.5 carries the conclusion from a field $M_0$ to each finite separable extension $M$ that lies in the henselization of $M_0$, in each dimension, under the local uniformization hypothesis (LU) and the bounded depth hypothesis (BD) of Definition 11.25.3 for $M_0$. Corollary 11.25.11 reduces $F^p(x + x^pz)$ and $F^p(x + x^py + x^{2p}z)$ to (BD) for $k(h, Y, Z)$ (Problem 11.25.12). Theorem 11.26.3 proves (BD) for the surface charts of each field with a surface system, and Corollary 11.26.5 then proves the statement for these two fields and for the fields $F^p(x + G)$ with $G \in k[X, y, z]_{(X, y, z)}$ and $\nu(G) \ge 6$, for odd $p$. This gives new fields but no new pair, because other fields of index $p$ stay open (Problem 11.26.7). Theorem 11.26.3 is a result of this project, and no outside referee has read its proof. Theorem 11.22.5 proves the same conclusion for the pairs of $\mathcal{C}(4, k)$ of Definition 11.22.1, which lie in the cell 5, for the field $M = F$, every affine model and every $f \notin F^p$, and Theorem 11.22.11 and Corollary 11.22.12 add the subfields with an admissible system, for example $k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$ with $q_1$ odd and $\gcd(q_2, Nq_3, N'q_4) = 1$ and, for odd $p$, the fields $F^p(az + bw)$. The other subfields of finite index stay open (Problems 11.20.11, 11.21.13, 11.22.15, 11.23.12 and 11.24.6), so this does not give $\mathrm{MJ}(F, \nu)$ for these pairs either. These are results of this project, and no outside referee has read their proofs. For $n = 3$ local uniformization is known [CP08], [CP09], but this does not give $\mathrm{MJ}(3, k)$, and this handbook does not prove $\mathrm{MJ}(3, k)$. The Prop `Singularity.MonomialJacobianInDim` states $\mathrm{MJ}(n, k)$ in Lean. Lean proves it for $n = 1$ (`Singularity.monomialJacobianInDim_one`, tamnd/singularity-lean#851), and for no $n \ge 2$.

### Why MJ is hard

A proof of $\mathrm{MJ}(F, \nu)$ must choose models along $\nu$ and divisors on them. We look at the three tools: blow-ups of strata of $D$, other blow-ups, and the approximation of $f$ by $p$-th powers.

We use the blow-ups of Volume 5, Section 4.4. Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$ with an adapted family of coordinates. A center $Z$ has *normal crossings with $D$* if its ideal is $(z_1, \dots, z_c)$, $c \ge 1$, for distinct coordinates $z_a$ that are regular parameters. It is a *stratum* of $D$ if all $z_a$ lie in $D$. For $1 \le b \le c$ the chart $C_b = R[z_a/z_b : a \ne b]$ of the blow-up of $Z$ carries the divisor
$$D'_b = \{z_b\} \cup \{z_a/z_b : a \ne b,\ z_a \in D\} \cup \{x \in D : x \notin \{z_1, \dots, z_c\}\}.$$
Let $R_1 = (C_b)_P$ for a prime $P$ of $C_b$. The elements of $D'_b$ outside $P$ are units of $R_1$. We quote a standard fact, as Volume 5 does after its Corollary 4.4.19: the elements of $D'_b$ in $P$ are distinct elements of a regular system of parameters of $R_1$. So they form a normal crossings divisor $D'$ of $R_1$, and $J_{D'}(f) = J_{D'_b}(f)$ in the notation of Volume 5, Lemma 4.4.18.

**Lemma 11.6.6 (blow-ups of strata).** In this situation, let $f \in R$, and let $Z$ be a stratum of $D$.

1. $J_{D'}(f) = J_D(f)\,R_1$.
2. If $J_D(f)$ is generated by monomials $x^{\beta_1}, \dots, x^{\beta_m}$ in $D$, then $J_{D'}(f)$ is generated by $m$ monomials in $D'$ times units. In particular, if $J_D(f) = x^\alpha R$, then $J_{D'}(f) = x'^{\alpha'}R_1$ for a monomial $x'^{\alpha'}$ in $D'$.
3. If $Z$ has normal crossings with $D$ and is not a stratum, then $J_{D'}(f) \subseteq J_D(f)\,R_1$, and the inclusion can be strict.

Lean: `Singularity.map_centerChart_logJacobian_of_subset` and `Singularity.logJacobian_centerChart_eq_span_of_subset` (parts 1 and 2 in a chart of the blow-up of a coordinate center of the polynomial model $k[x]$), `Singularity.logJacobian_centerChart_le_map` (the inclusion of part 3 in the chart). The local rings at the points of the chart are not in Lean.

Status: proved in this handbook, from Volume 5, Lemma 4.4.18 and Corollary 4.4.19, which are proved there in full, and from the quoted standard fact. We do not claim that it is new.

*Proof.* Part 1 is Volume 5, Corollary 4.4.19, part 2, with the remark that the elements of $D'_b$ outside $P$ are units and impose no condition on a derivation of $R_1$.

Part 2. In $C_b$ each element of $D$ is a monomial in $D'_b$: if $x_i = z_a$ with $a \ne b$, then $x_i = z_b \cdot (z_a/z_b)$; if $x_i = z_b$, it is $z_b$; and if $x_i$ is not among the $z_a$, it lies in $D'_b$. So each $x^{\beta_l}$ is a monomial in $D'_b$. The factors in $D'_b \setminus P$ are units of $R_1$. So $x^{\beta_l}$ is a unit times a monomial in $D'$. Part 1 gives the claim.

Part 3. The inclusion is Volume 5, Corollary 4.4.19, part 1. Example 11.6.7 shows that it can be strict. $\square$

So the blow-ups of strata keep a monomial ideal monomial. They also make some ideals principal. In Example 11.4.10 the ideal $J_{\{x, y\}}(f) = (x^3, y^3)$ is generated by monomials in $D = \{x, y\}$, and the origin is a stratum. By part 1, in the chart $y = xy_1$ the ideal becomes $(x^3, x^3y_1^3)R_1 = x^3R_1$. This is Example 11.4.10, Step 3. It is a classical fact of toric geometry that an ideal generated by monomials in $D$ becomes principal after finitely many blow-ups of strata. We do not prove it, and we do not use it. The hard case is an ideal $J_D(f)$ that is not generated by monomials in $D$ for any $D$. For such an ideal we may need other centers, and these centers do not keep the ideal under control.

**Example 11.6.7 (a blow-up that is not toroidal).** This is Volume 5, Example 4.4.22. Let $R = k[y, u, v, w]_{(y, u, v, w)}$, $D = \emptyset$, $f = y + vw$ and $Z = (y, u)$. The center $Z$ has normal crossings with $D$, and it is not a stratum of $D$. We have $J_\emptyset(f) = (\partial_yf, \partial_uf, \partial_vf, \partial_wf) = (1, 0, w, v) = R$. So $J_\emptyset(f) = x^0R$ is a monomial on $R$. By Volume 5, Lemma 4.4.18, part 1, the derivations of $T_D$ that preserve the ideal of $Z$ are generated by $y\partial_y$, $u\partial_y$, $y\partial_u$, $u\partial_u$, $\partial_v$ and $\partial_w$. Their values at $f$ are $y$, $u$, $0$, $0$, $w$ and $v$. Let $P$ be a point over the closed point in the chart $C_u = R[y']$ with $y' = y/u$, and let $R_1 = (C_u)_P$. By Volume 5, Lemma 4.4.18, part 2, $J_{D'}(f) = (y, u, v, w)R_1 = (u, v, w)R_1$, since $y = uy'$. This ideal is not principal. Indeed, $C_u$ is a localization of the polynomial ring $S = k[u, y', v, w]$, and $(u, v, w)$ is a prime of $S$ of height 3: the quotient $k[y']$ is a domain, the chain $0 \subsetneq (u) \subsetneq (u, v) \subsetneq (u, v, w)$ gives the height at least 3, and Krull's height theorem gives at most 3 [Mat, Section 13]. So $(u, v, w)R_1$ is a prime of height 3. A principal prime has height at most 1 by Krull's principal ideal theorem. So the blow-up turns the monomial ideal $R$ into an ideal that is not principal.

Lean: `Singularity.blowupExample_logJacobian_eq_top` and `Singularity.blowupExample_logJacobian_centerChart_ne_span` (in the polynomial ring of the chart)

Here the remedy is easy: $f$ is a regular parameter of $R$. But the example shows that the blow-ups that a proof of $\mathrm{MJ}$ needs, in order to separate the components of $\{J_D(f) = 0\}$, can destroy a good ideal at other points. A proof must control the ideal at the center of $\nu$ only, and the center moves with each blow-up.

The third tool is the approximation of $f$ by $p$-th powers, as in Section 11.3. It does not give the decomposition of Proposition 11.4.6 in case D.

**Lemma 11.6.8 (case D and the decompositions).** Let $(E, v)$ be a valued field as in the setting of Section 11.3, and let $a \in E \setminus E^p$ with the step $E(a^{1/p})/E$ in case D. Let $R \subseteq \mathcal{O}_v$ be a regular local ring with fraction field $E$, essentially of finite type over $k$, with $a \in R$. Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$, and let $a = B^p + x^\alpha v'$ with $B, v' \in R$, $\alpha \in \mathbb{N}^r$ and $v' \ne 0$.

1. $v(x^\alpha v') \in p\Gamma$, and $v(x^\alpha v') < \delta(a)$. So there is $B_2 \in E$ with $v(a - B_2^p) > v(x^\alpha v')$.
2. If $R$ dominates $v$, the residue field of $R$ is $k$, and $J_D(a) = x^\alpha R$, then $\sum_i\alpha_iv(x_i) \in p\Gamma$ in case (A) of Proposition 11.4.7, and $\sum_i\alpha_iv(x_i) + v(t) \in p\Gamma$ in case (B).

This statement is not in Lean.

Status: proved in this handbook. It is a short consequence of Lemma 11.3.3. We do not claim that it is new.

*Proof.* Part 1. We have $v(x^\alpha v') = v(a - B^p) \in A(a)$. In case D the set $A(a)$ has no largest element. By Lemma 11.3.3, part 2, a value of $A(a)$ outside $p\Gamma$ is the largest element. So $v(a - B^p) \in p\Gamma$. It is not the largest element, so there is $B_2$ with $v(a - B_2^p) > v(a - B^p)$, and $v(a - B^p) < \delta(a)$.

Part 2. In case (A), $a - B^p = u\,x^\alpha$ with a unit $u$ of $R$. Since $R$ dominates $v$, $v(u) = 0$, and part 1 gives $\sum_i\alpha_iv(x_i) \in p\Gamma$. In case (B), $a - B^p = x^\alpha t$, and part 1 gives the claim. $\square$

So in case D a model with a monomial ideal exists only if the values of its parameters satisfy the relation of part 2, although some $\alpha_i$ or the exponent of $t$ is prime to $p$. For example, in case (A) with a free group $\Gamma$, the values $v(x_i)$ cannot be part of a $\mathbb{Z}$-basis of $\Gamma$, because then $p$ would divide each $\alpha_i$. The toric step of Section 11.5 does not need a best approximation, and it works for such a model. But the method of Section 11.3, which improves $h$ in $a - h^p$, cannot find the model: each decomposition can be improved, and the values $v(a - h^p)$ increase without a maximum. In dimension one the decomposition is a best approximation, and case D does not occur (Exercise 2).

We sum up the difficulties.

- Blow-ups of strata keep a monomial ideal monomial (Lemma 11.6.6), and they principalize ideals generated by monomials in $D$ (a classical fact of toric geometry that we do not prove). They change the ideal $J_D(f)$ only by the extension to $R_1$. If $J_D(f)$ is not generated by monomials in $D$, the extended ideal can be a monomial at some points of the blow-up, but we know no choice of strata that makes it a monomial at the center of $\nu$.
- Other blow-ups with normal crossings make $J_D(f)$ smaller, and they can make a principal ideal not principal (Example 11.6.7). Adding a component to $D$ makes $J_D(f)$ smaller (Lemma 11.4.3, part 5).
- A principal ideal need not be a monomial. In Volume 5, Example 4.4.20, $J_\emptyset(f) = qR$ with a prime $q \in \mathfrak{m}^2$, and $f$ is not monomial modulo $p$-th powers in $R$. For such an $f$ no divisor $D$ gives a monomial ideal on $R$ (Exercise 5). Volume 5, Theorem 4.4.16 and Corollary 4.4.17, treat the principal case with a first integral, and Volume 5, Theorem 4.4.11, shows that "principal" is enough for the step. So the true target is the weaker statement that $J_D(f)$ is principal on some model. It is also open for $n \ge 4$.
- In case D the approximation by $p$-th powers does not stop (Lemma 11.6.8). The steps of case D are the defect steps, and the wild part of the cell 4 and the cell 5 contain them. Volume 5, Section 4.4, part "What stays open", says that we do not know if along a valuation with a defect the ideal $J_D(f)$ becomes principal on some model.

We do not know a choice of centers and divisors that makes $J_D(f)$ a monomial along each valuation of $\mathcal{C}(n, k)$ for $n \ge 4$. $\mathrm{MJ}(n, k)$ is open for $n \ge 4$.

### Worked examples

**Example 11.6.9 (MJ for $x^3 + y^3$).** We collect Examples 11.4.10 and 11.5.12. Let $p = 2$, $F = k(x, y)$, and let $\nu$ be the monomial valuation of $k(x, s)$ with $s = y/x - 1$, $\nu(x) = 1$ and $\nu(s) = \sqrt{2}$. Then $(F, \nu) \in \mathcal{C}(2, k)$, with $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt{2}$. Let $A = k[x, y]$ and $f = x^3 + y^3 \in A \setminus F^2$. On $R = A_{(x, y)}$ no divisor gives a monomial ideal (Example 11.4.10, Step 2). The model $A' = k[x, y/x]$ contains $A$ and lies in $\mathcal{O}_\nu$, because $\nu(y/x) = 0$. Its local ring $R'$ at the center $(x, s)$ is regular, and $J_{\{x\}}(f) = x^3R'$. This is $\mathrm{MJ}(F, \nu)$ for $M = F$, $A$ and $f$. Case (B) holds, and Example 11.5.12 gives the regular center of the extension $w$ of $\nu$ to $F(\sqrt{f})$ on the model $k[x, y/x, \theta/x^2]$. By Lemma 11.3.3, part 3, the step is in case R, because $v(f - 0^2) = 3 + \sqrt{2} \notin 2\Gamma$. So the model was reached by a blow-up of a stratum, and the step is not a defect step.

**Example 11.6.10 (a principal ideal that is not a monomial).** This is Volume 5, Example 4.4.20. Let $p$ be odd, $R = k[t, y_2, y_3]_{(t, y_2, y_3)}$ and $f = y_2^pt + y_3^pt^2$. Then $df = (y_2^p + 2ty_3^p)\,dt$, so $J_\emptyset(f) = qR$ with $q = y_2^p + 2ty_3^p$. Volume 5 shows that $q$ is a prime element in $\mathfrak{m}^2$. By Exercise 5, $J_D(f)$ is not a monomial for any $D$ on $R$. But the step for $f$ is easy on this model. Let $E$ be the fraction field of $R$, and let $\theta^p = f$. Then $\theta = y_2t^{1/p} + y_3t^{2/p}$ lies in $E(t^{1/p})$, and both fields have the degree $p$ over $E$, so $E(\theta) = E(t^{1/p})$. For a valuation centered at the closed point of $R$, the element $z = t^{1/p}$ gives the end case of Proposition 11.5.5, case 2, because $t \in \mathfrak{m} \setminus \mathfrak{m}^2$. So on this model the step is easy, while $\mathrm{MJ}$ asks for more. A proof of $\mathrm{MJ}$ would have to blow up further, and the weaker principal form is enough here.

### Exercises

1. Check Lemma 11.6.6, part 1, on Example 11.4.10 in the chart $x = yx_1$ of the blow-up of the origin. Compute $J_{D'}(f)$ at each point of this chart over the origin.
2. Let $(F, \nu) \in \mathcal{C}(1, k)$, and let $a \in F \setminus F^p$. Show that the step $F(a^{1/p})/F$ is in case R. Hint: by Volume 3, Proposition 4.1.7, there is a regular model $A \subseteq \mathcal{O}_\nu$ at the center; replace $a$ by $ac^p$ with $c \in A$ so that $a \in A$ (Exercise 4 of Section 11.3). Show that $R = \mathcal{O}_\nu$, so $\Gamma = \mathbb{Z}\,v(x)$. Then use Proposition 11.6.3 and Lemma 11.3.3, part 3.
3. In Example 11.6.7, compute $J_{D'}(f)$ in the chart $C_y = R[u/y]$, and show that it is not principal at the points over the closed point.
4. Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Show that $\mathrm{MJ}(F, \nu)$ implies $\mathrm{MJ}(M, \nu)$. Hint: $(M, \nu) \in \mathcal{C}(n, k)$ by Proposition 11.2.5, part 1, and a subfield of finite index in $M$ has finite index in $F$.
5. In Example 11.6.10, show that $J_D(f) \ne x^\alpha R$ for each normal crossings divisor $D$ of $R$ and each $\alpha$. Hint: by Lemma 11.4.3, part 5, $J_D(f) \subseteq qR$. So $x^\alpha \in qR$, and $\alpha \ne 0$ because $q$ is not a unit. Since $q$ is prime, $q$ divides some $x_i$, and $x_i \notin \mathfrak{m}^2$. Compare with Proposition 11.4.7 and Volume 5, Example 4.4.20.

### What this section does not prove

- It does not prove $\mathrm{MJ}(n, k)$ for $n \ge 2$. Theorem 11.11.9 proves it for $n = 2$. It is open for $n \ge 4$, and the handbook does not check it for $n = 3$.
- It does not prove the weaker statement that $J_D(f)$ is principal on some model along $\nu$. Over a perfect field the hypothesis $\mathrm{FLM}(n, k)$ of Volume 5, Definition 4.4.9, is equivalent to this statement for all valuations (Volume 5, Section 4.4, part "What stays open"). It is also open for $n \ge 4$.
- It does not prove the standard fact that the elements of $D'_b$ in $P$ are part of a regular system of parameters of $R_1$, or the principalization of monomial ideals by blow-ups of strata. We quote the first and do not use the second.
- It does not prove Target T7 in the wild part of the cell 4 or in the cell 5. Corollary 11.6.4 reduces it there to $\mathrm{MJ}$, which is open.

### Status

- Definition 11.6.1 is Definition 2.8.12. It is the Prop `Singularity.MonomialJacobian` in Lean, and $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim` (tamnd/singularity-lean#757).
- Proposition 11.6.2, Proposition 11.6.3 and Corollary 11.6.4 are Propositions 2.8.13 and 2.8.14 and Corollary 2.8.15, with part 2 of the corollary restated cell by cell. They are results of this project, proved here in full from Theorem 11.1.5 and the sections before. Proposition 11.6.2 is in Lean with the theorem of Temkin as a hypothesis (`Singularity.hasLocalUniformization_of_monomialJacobian`, #757). Proposition 11.6.3 is in Lean with no open Prop (`Singularity.monomialJacobianInDim_one`, #851). Corollary 11.6.4, part 1, is in Lean for the pairs of $\mathcal{C}(4, k)$, with the theorem of Temkin as a hypothesis (#838). Part 2 is not in Lean.
- Problem 11.6.5 is open for $n \ge 4$. For $n = 2$ it is Theorem 11.11.9, a result of this project that no outside referee has read. For the pairs with $s = 0$, in each dimension, it is Theorem 11.13.8, a result of this project that no outside referee has read. For the pairs with $\Gamma \cong \mathbb{Z}$, in each dimension, it is Theorem 11.14.12, a result of this project that no outside referee has read. For $n = 3$ this handbook does not prove it for the pairs with $s = 1$, or for the pairs with $s = 2$ whose value group is not finitely generated. In Lean, $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`, and Lean proves it for $n = 1$ (#851) and for no $n \ge 2$.
- Lemma 11.6.6 is proved from Volume 5, Corollary 4.4.19, and a quoted standard fact. It is in Lean in the charts of the polynomial model. Lemma 11.6.8 is proved in full. It is not in Lean.
- Examples 11.6.7, 11.6.9 and 11.6.10 are elementary. Example 11.6.7 is in Lean in the polynomial ring of the chart.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: through Theorem 11.1.5, in Proposition 11.6.2.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in Problem 11.6.5.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Krull's principal ideal theorem and height theorem (Section 13), in Example 11.6.7.
- By Proposition 11.4.7, the model $A'$ of $\mathrm{MJ}(F, \nu)$ has the property that the statement $\mathrm{WLM}(n, k)$ of Volume 5, Definition 4.3.15, asks for: $f$ is monomial modulo $p$-th powers in $R'$. So $\mathrm{MJ}$ is a stronger form of $\mathrm{WLM}(n, k)$ along the valuations of $\mathcal{C}(n, k)$. The converse fails, because the factor $g$ of Definition 11.5.1 need not be a monomial.
