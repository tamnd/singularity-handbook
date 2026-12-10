---
title: The known cells
nodes: []
sources: [Tem13, KK05, KK09, Abh56s, CP08, CP09, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The known cells

Theorem 11.1.8 says that in each cell Target T7$^{\mathrm{rc}}$ is equivalent to local uniformization for the pairs of the cell, and that local uniformization in the cell gives Target T7. The table of Definition 11.1.4 lists three cells where local uniformization is known or proved: the cell 1 ($n \le 3$), the cell 2 ($n \ge 4$, $s = 0$) and the cell 3 ($n \ge 4$, $s = 1$, a finitely generated value group). This section collects Target T7 in these three cells. For each cell it says which input is cited and which step is proved here, and it proves each step that is ours. In the case $n = 1$ we prove local uniformization in full. In the cell with $s = 0$ we prove that each step is ramified (case R). In the cell 3 we get more than local uniformization: the property M and a good ring hold on each field of the tower. Section 11.8 uses this.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statements T7($n, k$) and T7$^{\mathrm{rc}}$($n, k$) of Definitions 11.1.2 and 11.1.3, and the cells of Definition 11.1.4. For a step we use the notation of Section 11.3: $a \in K \setminus K^p$, $K' = K(\theta)$ with $\theta^p = a$, and $w$ is the unique extension of $\nu$ to $K'$ (Lemma 11.3.1, part 2). We use the property M of Definition 3.45.3 and the good rings of Definition 3.50.1. A valued field $(F, \nu)$ is *in the Setting of Section 3.50* if $F/k$ is a function field of transcendence degree $m + 1$ with $m \ge 1$, $\nu$ has rank one, $\operatorname{rr}\Gamma_F = m$, and $F\nu = k$.

The proofs below never use the hypothesis of Target T7 that $\nu$ has local uniformization. In each known cell we prove local uniformization of $w$ directly, because $(K', w)$ lies in the same cell as $(K, \nu)$ (Corollary 11.2.7).

### The pairs with $s = 0$

The cell 2 and the case $n = 1$ have the transcendence defect $s = 0$. In this case the value group is free, and each step is ramified.

**Lemma 11.7.1 (the pairs with $s = 0$).** Let $n \ge 1$, and let $(F, \nu) \in \mathcal{C}(n, k)$ with $s = 0$.

1. $\nu$ is an Abhyankar valuation of $F/k$, and $\Gamma_F \cong \mathbb{Z}^n$.
2. $(\Gamma_F : p\Gamma_F) = p^n$ and $[F : F^p] = p^n$.
3. Let $a \in F \setminus F^p$, let $F' = F(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $F'$. Then $e(F'/F) = p$, and the step $F'/F$ is in case R.

Lean: `Singularity.isAbhyankarValuation_iff_of_cell` and `Singularity.IsAbhyankarValuation.free_valueGroup` (part 1). Parts 2 and 3 are not in Lean.

Status: proved in this handbook. Part 1 is Lemma 13.7.1 for an algebraically closed field. Part 3 is Exercise 1 of Section 11.3, proved here in full. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. The residue field $F\nu = k$ has the transcendence degree $0$ over $k$, and $\operatorname{rr}\Gamma_F = n - s = n = \operatorname{trdeg}_kF$. So equality holds in the Abhyankar inequality, and $\nu$ is an Abhyankar valuation. By Volume 3, Corollary 2.2.4, $\Gamma_F$ is finitely generated. It is torsion-free, because it is ordered, and it has the rational rank $n$. So $\Gamma_F \cong \mathbb{Z}^n$.

Part 2. By part 1, $\Gamma_F/p\Gamma_F \cong (\mathbb{Z}/p\mathbb{Z})^n$, which has $p^n$ elements. The equality $[F : F^p] = p^n$ is a standard fact for a function field of transcendence degree $n$ over a perfect field [Mat, Section 26]. We quote it, as Exercise 1 of Section 11.3 does.

Part 3. By Proposition 11.2.6, $(F', w) \in \mathcal{C}(n, k)$, and $\Gamma_{F'}$ has the rational rank $n$. So $(F', w)$ also has $s = 0$, and part 2 applies to it: $(\Gamma_{F'} : p\Gamma_{F'}) = p^n$ and $[F' : F'^p] = p^n$. By Lemma 11.3.1, part 1, each $y \in F'$ has $y^p \in F$. So $F'^p \subseteq F \subseteq F'$. The value group of the subfield $F'^p$ is $\{w(y^p) : y \in F'^\times\} = p\Gamma_{F'}$. The indices of groups multiply in the chain $p\Gamma_{F'} \subseteq \Gamma_F \subseteq \Gamma_{F'}$:
$$p^n = (\Gamma_{F'} : p\Gamma_{F'}) = (\Gamma_{F'} : \Gamma_F)\,(\Gamma_F : p\Gamma_{F'}) = e(F'/F)\,e(F/F'^p).$$
The degrees multiply too, so $[F : F'^p] = [F' : F'^p]/[F' : F] = p^{n-1}$. By Lemma 11.2.2, $e(F/F'^p) \le p^{n-1}$. So $e(F'/F) \ge p$. By Lemma 11.3.4, part 2, $e(F'/F) \le p$. So $e(F'/F) = p$. By Theorem 11.3.6, part 3, the step is in case R. $\square$

**Proposition 11.7.2 (the case $n = 1$).** Let $(F, \nu) \in \mathcal{C}(1, k)$.

1. $s = 0$ and $\Gamma_F \cong \mathbb{Z}$.
2. $\nu$ has local uniformization.
3. T7($1, k$) and T7$^{\mathrm{rc}}$($1, k$) hold, and each step $F(a^{1/p})/F$ with $a \in F \setminus F^p$ is in case R.

Lean: `Singularity.hasLocalUniformization_of_trdeg_le_one` (part 2, for each valuation of a function field of transcendence degree at most 1 over any field) and `Singularity.localUniformizationPthRootStep_one` (T7($1, k$) in part 3, with no hypothesis, tamnd/singularity-lean#851). T7$^{\mathrm{rc}}$($1, k$) is in Lean only through the theorem for the cell 1, `Singularity.T7Proof.regularCenterPthRootStepCellOne_of_cited` (#844), which takes the cited theorems for $n = 2$ and $n = 3$ as hypotheses. Part 1 and the case R of part 3 are not in Lean.

Status: proved in this handbook. Part 2 is known (Volume 3, Proposition 4.1.7), and we give a full proof from quoted standard facts. Part 3 is Exercise 1 of Section 11.1 together with Lemma 11.7.1. We do not claim that it is new.

*Proof.* Part 1. We have $1 \le r \le n = 1$, because a valuation of rank one has a nonzero value group. So $r = 1$ and $s = 0$, and Lemma 11.7.1, part 1, gives $\Gamma_F \cong \mathbb{Z}$.

Part 2. Let $S \subseteq \mathcal{O}_\nu$ be finite. Choose $t \in F$ with $\nu(t) > 0$. Such $t$ exists, because $\Gamma_F \ne 0$. The element $t$ is transcendental over $k$: an element of $F$ that is algebraic over $k$ lies in $k$, because $k$ is algebraically closed, and each nonzero element of $k$ has the value $0$. So $F$ is algebraic over $k(t)$, and it is finite over $k(t)$, because $F/k$ is finitely generated. Let $B = k[t, S] \subseteq \mathcal{O}_\nu$, and let $A$ be the integral closure of $B$ in $F$.

First, $A \subseteq \mathcal{O}_\nu$, because a valuation ring is integrally closed in its fraction field. Second, $A$ is a finitely generated $k$-algebra: by the finiteness theorem of E. Noether, which we quote, $A$ is a finite $B$-module. Third, the fraction field of $A$ is $F$: each $y \in F$ is algebraic over $k(t)$, so there is $c \in k[t] \setminus \{0\}$ such that $cy$ is integral over $k[t]$, and then $cy \in A$. So $A$ is an affine model of $F/k$ with $S \subseteq A \subseteq \mathcal{O}_\nu$. It is a normal Noetherian domain, and by the dimension formula $\dim A = \operatorname{trdeg}_kF = 1$.

Let $\mathfrak{p} = \mathfrak{m}_\nu \cap A$ be the center of $\nu$ on $A$. It contains $t \ne 0$, so it is a nonzero prime. Since $\dim A = 1$, the local ring $A_\mathfrak{p}$ is a normal Noetherian local domain of dimension $1$. By [Mat, Theorem 11.2] it is a discrete valuation ring, and so it is regular. Since $S$ was arbitrary, $\nu$ has local uniformization.

Part 3. For $n = 1$ the class $\mathcal{C}(1, k)$ is the cell 1. By part 2 each pair of the cell has local uniformization, and Theorem 11.1.8, part 2, gives T7$^{\mathrm{rc}}$($1, k$) and T7($1, k$). Lemma 11.7.1, part 3, gives case R. $\square$

There is a second proof of part 2 inside this chapter: Proposition 11.6.3 gives $\mathrm{MJ}(1, k)$, and Proposition 11.6.2 gives local uniformization from it. That proof uses the theorem of Temkin (Theorem 11.1.5), and the proof above does not.

### The cell 1 in dimensions 2 and 3

**Theorem 11.7.3 (the cell 1 for $n = 2$ and $n = 3$).** Let $n \in \{2, 3\}$. Each pair of $\mathcal{C}(n, k)$ has local uniformization, and T7($n, k$) and T7$^{\mathrm{rc}}$($n, k$) hold.

Lean: `Singularity.T7Assembly.localUniformizationPthRootStepCellOne_of_cited` (T7 in the cell 1, tamnd/singularity-lean#831) and `Singularity.T7Proof.regularCenterPthRootStepCellOne_of_cited` (T7$^{\mathrm{rc}}$ in the cell 1, #844), with the cited theorems as hypotheses. Local uniformization of each pair for $n \le 3$ is `Singularity.T7Proof.hasLocalUniformization_of_le_three` (#844), with the same hypotheses. The cited theorems are stated in Lean as the propositions `Singularity.LocalUniformizationTrdegTwo` (for $n = 2$) and `Singularity.localUniformization_three` (for $n = 3$). Both are stated, and neither is proved.

Status: a theorem of the literature with an elementary step. Local uniformization for $n = 2$ is the theorem of Abhyankar [Abh56s] (Volume 3, Theorem 4.1.4). For $n = 3$ it is the theorem of Cossart and Piltant [CP08], [CP09] (Volume 3, Theorem 4.1.5). We cite both, and we do not prove them. The step to Target T7 is Theorem 11.1.8, part 2.

*Proof.* Let $(K, \nu) \in \mathcal{C}(n, k)$. The field $K/k$ is a function field of transcendence degree $n$ over a perfect field, and $\nu$ is a valuation of $K/k$. For $n = 2$, Volume 3, Theorem 4.1.4 gives local uniformization of $\nu$. For $n = 3$, Volume 3, Theorem 4.1.5 gives it. The theorem of [CP08], [CP09] asks that $[k : k^p]$ be finite, and here $[k : k^p] = 1$. So each pair of the cell 1 for this $n$ has local uniformization, and Theorem 11.1.8, part 2, gives T7$^{\mathrm{rc}}$($n, k$) and T7($n, k$). $\square$

In the cell 1 both cases of Section 11.3 occur for $n \ge 2$. Example 11.2.11 gives a pair of $\mathcal{C}(2, k)$ with one step in case R and one step in case D. So Theorem 11.7.3 includes steps of defect. The cited theorems treat them by methods that do not go through the tower of Proposition 11.1.6.

### The cell 2

**Theorem 11.7.4 (the cell 2).** Let $n \ge 1$, and let $(K, \nu) \in \mathcal{C}(n, k)$ with $s = 0$. Then $\nu$ has local uniformization. For each $a \in K \setminus K^p$ the step $K'/K$ is in case R, and $w$ has local uniformization. In particular T7 and T7$^{\mathrm{rc}}$ hold in the cell 2 for each $n \ge 4$.

Lean: `Singularity.T7Assembly.localUniformizationPthRootStepCellTwo_holds` (T7 in the cell 2, tamnd/singularity-lean#831) and `Singularity.T7Proof.regularCenterPthRootStepCellTwo_holds` (T7$^{\mathrm{rc}}$ in the cell 2, #844), for each prime $p$ with no hypothesis. Their proofs use Theorem 13.7.5 (`Singularity.localUniformizationCellAlgClosed_abhyankar_holds`) in place of the theorem of Knaf and Kuhlmann. Theorem 13.7.5 is a result of this project, and an outside expert has not read it. It also gives the first claim of the theorem. The form through the theorem of Knaf and Kuhlmann is `Singularity.T7Assembly.localUniformizationPthRootStepCellTwo_of_localUniformization_abhyankar`. That theorem is the proposition `Singularity.localUniformization_abhyankar`, and the library proves it (`Singularity.localUniformization_abhyankar_holds`, tamnd/singularity-lean#2870). Since tamnd/singularity-lean#2898 this form takes no hypothesis. The case R of the step is not in Lean.

Status: a theorem of the literature with steps proved here. Local uniformization is [KK05, Theorem 1.1] (Theorem 2.7.6). We cite it, and we do not prove it. Lemma 11.7.1 and the step to Target T7 are proved here. A second proof of local uniformization is Theorem 13.7.5, a result of this project that an outside expert has not read.

*Proof.* By Lemma 11.7.1, part 1, $\nu$ is an Abhyankar valuation of $K/k$. The theorem [KK05, Theorem 1.1] says that an Abhyankar place of a function field whose residue field is separable over the ground field admits local uniformization. Here the residue field is $k$, so the condition holds, and $\nu$ has local uniformization. By Proposition 11.2.6, $(K', w) \in \mathcal{C}(n, k)$ with $s = 0$, so the same theorem gives local uniformization of $w$. Lemma 11.7.1, part 3, gives case R. The last sentence is Theorem 11.1.8, part 2, for the cell 2. $\square$

In the cell 2 case D does not occur. So the steps of defect, which Section 11.6 shows to be the hard steps for the monomial Jacobian statement, play no role in this cell.

### The cell 3

In the cell 3 the input is Target T1 in the form of Theorem 4.1.3. This form gives the property M and a good ring, and not only local uniformization. We record this for each field of a tower, because Section 11.8 needs it.

**Theorem 11.7.5 (the cell $s = 1$ with a finitely generated value group).** Let $n \ge 2$, and let $(K, \nu) \in \mathcal{C}(n, k)$ with $s = 1$ and a finitely generated value group.

1. M($K$) holds, $K$ has a good ring, and $\nu$ has local uniformization.
2. Let $a \in K \setminus K^p$. Then $(K', w)$ has $s = 1$ and a finitely generated value group. So M($K'$) holds, $K'$ has a good ring, and $w$ has local uniformization.
3. Let $S \subseteq \mathcal{O}_\nu$ be finite, and let $L$, $w$, $q$ and the tower $K_0 = M_0 \subsetneq \dots \subsetneq M_r = K$ be as in Proposition 11.1.6, for $(K, \nu)$ in the place of $(F, \nu)$. Then $L$, $K_0$ and each $M_i$ satisfy M and have a good ring.
4. T7 and T7$^{\mathrm{rc}}$ hold in the cell 3 for each $n \ge 4$.

This statement is not in Lean. Local uniformization of the pairs with $s = 1$ and a finitely generated value group is proved in Lean: the statement `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r` has the proof `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. The property M of Theorem 4.1.3 is proved in Lean for each prime $p$: the statement `Singularity.PropertyMDefectOneFinitelyGenerated p r` has the proof `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712). Part 2 for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_finitelyGenerated` (tamnd/singularity-lean#787), and part 4 for T7 is `Singularity.T7ClassClosure.localUniformizationPthRootStepFinitelyGenerated_holds` (Theorem 11.2.10, tamnd/singularity-lean#783). Both have no open Prop. The closure of Proposition 11.2.6 is in Lean, except its part 3 (tamnd/singularity-lean#827). For part 4, T7 in the cell 3 is `Singularity.T7Assembly.localUniformizationPthRootStepCellThree_holds` (#831), and T7$^{\mathrm{rc}}$ in the cell 3 is `Singularity.T7Proof.regularCenterPthRootStepCellThree_holds` (#844). Both have no open Prop. Good rings are defined in Lean (`Singularity.IsGoodRing`, #830), but the good rings of parts 1 to 3 are not in Lean. Part 3 is not in Lean.

Status: proved in this handbook from Theorem 4.1.3 (Target T1). The status of the result is the status of Theorem 4.1.3: a result of this project with a written proof, read inside the project, that no outside expert has read. The steps from Theorem 4.1.3 to this theorem are elementary.

*Proof.* Part 1. The field $K/k$ is a function field of transcendence degree $n = m + 1$ with $m = n - 1 \ge 1$. The valuation has rank one and the residue field $k$, and $\Gamma_K$ is finitely generated of rational rank $n - s = m$. So Theorem 4.1.3 applies, and it gives M($K$), a good ring of $K$ and local uniformization.

Part 2. By Proposition 11.2.6, $(K', w) \in \mathcal{C}(n, k)$, the group $\Gamma_{K'}$ has the rational rank $m$, and it is finitely generated. So part 1 applies to $(K', w)$.

Part 3. The fields $M_i$ satisfy $K_0 \subseteq M_i \subseteq K$ with $[K : M_i] \le [K : K_0] < \infty$. By Proposition 11.2.5, parts 1 and 2, each $(M_i, \nu)$ lies in $\mathcal{C}(n, k)$ with $s = 1$ and a finitely generated value group. The field $L$ is finite over $K$, and $w$ extends $\nu$, so Proposition 11.2.6 gives the same for $(L, w)$. Part 1 applies to each of these fields.

Part 4. For $n \ge 4$ the pairs of part 1 are the pairs of the cell 3. Each has local uniformization by part 1, and Theorem 11.1.8, part 2, gives the claim. This is also Theorem 11.2.10. $\square$

For $n = 2$ and $n = 3$ the pairs of Theorem 11.7.5 lie in the cell 1. For them parts 1 to 3 give more than Theorem 11.7.3: the property M on each field of the tower. In the cell 3 both cases of Section 11.3 occur. Example 11.3.10 is a step of case D in the cell 3, and Example 11.7.9 below gives a good ring above it by hand.

### Target T7 in the three known cells

**Corollary 11.7.6 (Target T7 in the known cells).** Let $n \ge 1$, and let $c$ be the cell 1, the cell 2 or the cell 3 for this $n$. Then each pair in $c$ has local uniformization, and T7 and T7$^{\mathrm{rc}}$ hold in $c$. In particular, for $n = 4$, the conclusion of Target T7 holds for each pair of $\mathcal{C}(4, k)$ with $s = 0$, and for each pair with $s = 1$ and a finitely generated value group.

Lean: for $n \le 3$, `Singularity.T7Assembly.localUniformizationPthRootStep_of_le_three` (T7, tamnd/singularity-lean#831), `Singularity.T7Proof.regularCenterPthRootStep_of_le_three` (T7$^{\mathrm{rc}}$, #844) and `Singularity.T7Proof.hasLocalUniformization_of_le_three` (local uniformization, #844), with the cited theorems for $n = 2$ and $n = 3$ as hypotheses. For $n = 1$, T7 is `Singularity.localUniformizationPthRootStep_one`, with no hypothesis (#851). For the cells 2 and 3, the theorems of the Lean lines of Theorems 11.7.4 and 11.7.5 give T7 and T7$^{\mathrm{rc}}$ with no open Prop.

Status: an assembly of Proposition 11.7.2 and Theorems 11.7.3, 11.7.4 and 11.7.5, with their status. For $n = 1$ it is proved in this handbook. For $n = 2$ and $n = 3$ it rests on [Abh56s] and [CP08], [CP09]. In the cell 2 it rests on [KK05, Theorem 1.1]. In the cell 3 it rests on Theorem 4.1.3, a result of this project that no outside expert has read.

*Proof.* For $n = 1$ the cell 1 is $\mathcal{C}(1, k)$, and Proposition 11.7.2 applies. For $n \in \{2, 3\}$ the cell 1 is $\mathcal{C}(n, k)$, and Theorem 11.7.3 applies. For $n \le 3$ the cells 2 and 3 are empty. For $n \ge 4$, Theorems 11.7.4 and 11.7.5 treat the cells 2 and 3. $\square$

### Worked examples

**Example 11.7.7 (a step on a curve).** Let $K = k(t)$ with the $t$-adic valuation $\nu$, so $(K, \nu) \in \mathcal{C}(1, k)$ and $\Gamma_K = \mathbb{Z}$. Let $a = t + t^2$. Its derivative $1 + 2t$ is not $0$, and each element of $K^p$ has the derivative $0$, so $a \notin K^p$. We have $\nu(a - 0^p) = 1 \notin p\mathbb{Z}$, so by Lemma 11.3.3, part 2, $\delta(a) = 1$ is the maximum, and the step is in case R, as Lemma 11.7.1 predicts. Let $s \in \bar K$ with $s^p = t$, and let $\theta = s + s^2$. Then $\theta^p = s^p + s^{2p} = t + t^2 = a$. So $K' = K(\theta) \subseteq k(s)$. Both fields have the degree $p$ over $K$, so $K' = k(s)$. The extension $w$ is the $s$-adic valuation with $w(s) = 1/p$, and $\Gamma_{K'} = \frac{1}{p}\mathbb{Z}$. For a finite set $S \subseteq \mathcal{O}_w$, the proof of Proposition 11.7.2 gives the integral closure of $k[s, S]$, and its local ring at the center of $w$ is the discrete valuation ring $k[s]_{(s)} = \mathcal{O}_w$ (Exercise 2).

**Example 11.7.8 (a step in the cell 2).** Let $K = k(x_1, x_2, x_3, x_4)$ with the monomial valuation of Example 11.2.8, with the values $1, \sqrt{2}, \sqrt{3}, \sqrt{5}$. So $(K, \nu)$ lies in the cell 2. Let $a = 1 + x_1$. If $a = h^p$ with $h \in K$, then $x_1 = (h - 1)^p$, and $\nu(x_1) = 1 \in p\Gamma_K$, which is false. So $a \notin K^p$. With $h = 1$ we get $\nu(a - 1^p) = \nu(x_1) = 1 \notin p\Gamma_K$. So $\delta(a) = 1$ is a maximum, and the step is in case R. Let $z = \theta - 1$. Then $z^p = a - 1 = x_1$, and $K' = K(z) = k(z, x_2, x_3, x_4)$. The valuation $w$ is the monomial valuation with the values $1/p, \sqrt{2}, \sqrt{3}, \sqrt{5}$, and $e(K'/K) = p$. On the model $k[z, x_2, x_3, x_4]$ the center of $w$ is the ideal $(z, x_2, x_3, x_4)$, and the local ring there is regular. It contains $\theta = 1 + z$. For a general finite set $S$, Theorem 11.7.4 gives a regular center through [KK05]. The count of Lemma 11.7.1 holds here: $[K' : K'^p] = p^4$, $[K : K'^p] = p^3$, $e(K/K'^p) = p^3$ and $e(K'/K) = p$.

**Example 11.7.9 (a good ring above a step of case D in the cell 3).** We continue Example 11.3.10. There $K = k(t, u, x_2, x_3)$ with $u = \sum_{i \ge 0}c_it^{pi}$, $\Gamma_K = \mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$, and the step $K' = K(u^{1/p})$ is in case D. Let $v = \sum_{i \ge 0}c_i^{1/p}t^i \in k[[t]]$. Then $v^p = u$, so $K' = k(t, v, x_2, x_3)$, and the valuation of $K'$ is given by the same formula as in Example 11.3.10, with $F_0' = k(t, v) \subseteq k((t))$ in the place of $F_0$. The four elements $t, v, x_2, x_3$ are algebraically independent over $k$, because $K'$ has the transcendence degree $4$. Let $c = c_0^{1/p} \in k$, so $\nu(v - c) \ge 1$. Let $P = k[t, v, x_2, x_3]$, $\mathfrak{n} = (t, v - c, x_2, x_3)$, and $S' = P_\mathfrak{n}$. The ring $S'$ is a regular local ring of dimension $4$, essentially of finite type over $k$, with the fraction field $K'$. The four generators of $\mathfrak{n}$ have positive values. Each element of $P$ is its value at the point $(0, c, 0, 0)$ plus an element of $\mathfrak{n}$, so an element of $P \setminus \mathfrak{n}$ has the value $0$. So $S'$ is dominated by $w$. The values $w(t) = 1$, $w(x_2) = \sqrt{2}$ and $w(x_3) = \sqrt{3}$ are linearly independent over $\mathbb{Q}$. So $S'$ is a good ring of $K'$ with the parameters $(t, x_2, x_3; v - c)$, with $m = 3$. This agrees with Theorem 11.7.5, part 2. In this example the field $K'$ is again a rational function field, and the good ring is visible. In general Theorem 4.1.3 is needed.

### Exercises

1. Let $K = k(x_1, x_2)$ with the monomial valuation of the weights $(1, \sqrt{2})$ of Example 11.1.10. Show directly that $(\Gamma_K : p\Gamma_K) = p^2 = [K : K^p]$. Let $a = x_1 + x_2$. Find $h \in K$ with $\nu(a - h^p) \notin p\Gamma_K$, and check Lemma 11.7.1, part 3. Hint: $h = 0$ works, because $\nu(x_1 + x_2) = 1$.
2. In the proof of Proposition 11.7.2, show that $A_\mathfrak{p} = \mathcal{O}_\nu$. Hint: $\mathcal{O}_\nu$ dominates $A_\mathfrak{p}$. The ring $A_\mathfrak{p}$ is a valuation ring of $F$, and a valuation ring is maximal for domination among the local subrings of $F$ (Volume 3).
3. Let $n \ge 2$. Show that the set of the pairs of $\mathcal{C}(n, k)$ with $s = 1$ and a finitely generated value group is closed under steps $K \subseteq K(a^{1/p})$ and under subfields of finite index. Hint: Propositions 11.2.5 and 11.2.6. Compare with Corollary 11.2.7, which treats only $n \ge 4$ under the name of the cell 3.
4. In Example 11.2.11, show that $(F, \nu)$ and each field of both towers lie in $\mathcal{C}(2, k)$ with $s = 1$ and the value group $\mathbb{Z}$ or $p\mathbb{Z}$. Conclude from Theorem 11.7.5, part 3, that each of them has a good ring. Find a good ring of $M_1' = k(t^p, u)$ by hand. Hint: $u - c_0$ has a positive value, and $\nu(t^p) = p$.
5. Let $(K, \nu) \in \mathcal{C}(n, k)$ with $s = 0$, and let $K_0 = M_0 \subsetneq \dots \subsetneq M_r = K$ be a tower of Proposition 11.1.6. Show that each step is in case R, and that $(\Gamma_K : \Gamma_{K_0}) = [K : K_0]$. Hint: Lemma 11.7.1, part 3, for each $M_{i-1}$, and Corollary 11.3.8.

### What this section does not prove

- It does not prove local uniformization for $n = 2$ or $n = 3$ [Abh56s], [CP08], [CP09], or for Abhyankar valuations [KK05]. We cite these theorems.
- It does not prove Theorem 4.1.3. It uses it as stated in Chapter 4, with its status.
- It does not prove the finiteness theorem of E. Noether, the equality $[F : F^p] = p^n$, or the characterization of discrete valuation rings [Mat, Theorem 11.2]. We quote them.
- It does not prove Target T7 in the cell 4 or in the cell 5. Section 11.9 treats these cells.
- It does not prove that local uniformization of a pair gives a good ring. In the cells 2 and 3 we get the conclusion of Target T7 without this.

### Status

- Lemma 11.7.1 is proved in full from Volume 3, Corollary 2.2.4, and a quoted standard fact. Part 1 is in Lean.
- Proposition 11.7.2 is proved in full from quoted standard facts. Part 2 is in Lean for each valuation of a function field of transcendence degree at most 1. T7($1, k$) of part 3 is in Lean with no hypothesis (tamnd/singularity-lean#851).
- Theorem 11.7.3 is a theorem of the literature, with the step of Theorem 11.1.8, part 2. Its step to T7 and T7$^{\mathrm{rc}}$ is in Lean, with the cited theorems as hypotheses (#831, #844).
- Theorem 11.7.4 is a theorem of the literature [KK05, Theorem 1.1], with the steps of Lemma 11.7.1 and Theorem 11.1.8, part 2. T7 and T7$^{\mathrm{rc}}$ in the cell 2 are in Lean with no hypothesis, through Theorem 13.7.5 (#831, #844).
- Theorem 11.7.5 is proved here from Theorem 4.1.3, a result of this project that no outside expert has read. Its parts on local uniformization and on the property M of a pair with $s = 1$ and a finitely generated value group are in Lean (Theorems 4.8.1 and 4.8.24). Part 2 for the property M and part 4 for T7 are in Lean with no open Prop (tamnd/singularity-lean#783 and #787). T7 and T7$^{\mathrm{rc}}$ in the cell 3 are in Lean with no open Prop (#831, #844). The good rings of the theorem are not in Lean.
- Corollary 11.7.6 is an assembly with the status of its parts. It is in Lean, with the cited theorems for $n = 2$ and $n = 3$ as hypotheses in the cell 1 (#831, #844, #851).
- Examples 11.7.7 to 11.7.9 are computed by hand.

### Notes and references

- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956). Used: the cell 1 for $n = 2$, through Volume 3, Theorem 4.1.4.
- [CP08, CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II, J. Algebra 320 (2008) and 321 (2009). Used: the cell 1 for $n = 3$, through Volume 3, Theorem 4.1.5.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 1.1, for the cell 2.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: through Theorem 13.7.5 and the status of Theorem 4.1.3.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: the second proof of Proposition 11.7.2, part 2, through Proposition 11.6.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts on value groups through Section 11.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 11.2 (a normal Noetherian local domain of dimension one is a discrete valuation ring), in Proposition 11.7.2, and Section 26 ($[F : F^p] = p^n$), in Lemma 11.7.1.
