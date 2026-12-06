---
title: "The reduction to rank one and to algebraically closed fields"
nodes: [SG0000004F]
sources: [NS14, Tem23, Zar40, Cut20, KK09, CP19, Lip78]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction to rank one and to algebraically closed fields

This section treats sub-targets G2.2 and G2.7. Sub-target G2.2 reduces local uniformization in transcendence degree $n$ to the valuations of rank one with an algebraic residue field, that is, to the cells, given local uniformization in lower transcendence degree over all fields. It has two arrows. Arrow (a) treats the valuations of rank at least 2, and arrow (b) treats the valuations whose residue field is not algebraic over the ground field. Then it passes from the algebraically closed fields to all fields with the ground field step $\mathrm{GF}_n(p)$. Sub-target G2.7 splits $\mathrm{GF}_n(p)$ into an inseparable half and a Galois half. All the statements of this section are proved, on paper or in Lean. They prove no open case. They show where the open content sits: in the cells over algebraically closed fields and in the ground field step.

### The setting

Let $p$ be a prime. A function field $F/k$ is a finitely generated field extension, and a valuation of $F/k$ is a valuation of $F$ that is trivial on $k$. For a valuation $\nu$ of $F/k$ we write $\kappa_\nu$ for its residue field, $d = \operatorname{trdeg}_k \kappa_\nu$ and $r$ for the rational rank of its value group. The Abhyankar inequality gives $r + d \le \operatorname{trdeg}_k F$, and the rank of $\nu$ is at most $r$. For $r \ge 1$ and $s \ge 0$, the cell $(r, s)$ is the class of the valuations of rank one with $d = 0$ and rational rank $r$ of function fields of transcendence degree $r + s$ (Volume 9, Definition 14.3.1). Over an algebraically closed field $k$ the condition $d = 0$ gives $\kappa_\nu = k$, and the cell is the cell of Definition 4.1.1. $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ says that each valuation in the cell $(r, s)$ has local uniformization, over each field of characteristic $p$. $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, s)$ is the same statement over the algebraically closed fields, and $\mathrm{LU}^{\mathrm{perf}}(p, n)$ is $\mathrm{LU}(p, n)$ over the perfect fields.

### The reduction to rank one

**Definition 2.2.1 (the reduction to rank one in transcendence degree $n$).** Let $p$ be a prime and let $n \ge 0$. $\mathrm{RR}(p, n)$ is the statement: if each valuation of rank one of each function field of transcendence degree $m \le n$ over each field of characteristic $p$ has local uniformization, then $\mathrm{LU}(p, n)$ holds.

Status: a definition.

Lean: `Singularity.RankOneReductionInDim p n`.

**Proposition 2.2.2 (arrow (a), the valuations of rank at least 2).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ of rank at least 2. Then $\nu$ has local uniformization. Also, $\mathrm{RR}(p, n)$ holds for each $p$ and $n$.

Status: a result of this project, Volume 9, Proposition 14.3.3 (which is Proposition 13.5.5). The proof is new, it is not in a journal, and no outside expert has read it. The statement is a form for function fields of [NS14, Theorem 1.1]. Temkin proves another form [Tem23, Theorem 2.3.1]. The second claim is the known input G3.7 of Section 3.4 (Theorem 3.4.2).

Lean: `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim`, proved, with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis (tamnd/singularity-lean#735). The second claim is `Singularity.T6RankReduction.rankOneReductionInDim_holds p n`, proved with no hypothesis.

*Proof sketch.* Write $\nu$ as the composite of a valuation $\nu_1$ of $F/k$ of smaller rank and a valuation $\bar\nu$ of rank one of the residue field $\kappa_{\nu_1}$. Since $\nu_1$ is not trivial, the Abhyankar inequality gives $\operatorname{trdeg}_k \kappa_{\nu_1} < n$. So the hypothesis gives local uniformization of $\bar\nu$, a valuation of a function field of lower transcendence degree. The valuation $\nu_1$ has rank less than the rank of $\nu$, so induction on the rank gives local uniformization of $\nu_1$. Volume 9, Proposition 13.5.5, glues the two local uniformizations into one for $\nu$. The second claim follows by strong induction on $n$. $\square$

**Proposition 2.2.3 (arrow (b), the residue fields that are not algebraic).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with $d \ge 1$. Then $\nu$ has local uniformization.

Status: a result of this project, Volume 9, Proposition 14.3.4 (which is Corollary 13.4.6). In characteristic 0 it is due to Zariski [Zar40].

Lean: `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`, proved.

*Proof sketch.* Choose $y_1, \dots, y_d \in \mathcal{O}_\nu$ whose residues form a transcendence basis of $\kappa_\nu$ over $k$. Then $y_1, \dots, y_d$ are algebraically independent over $k$, the field $k' = k(y_1, \dots, y_d)$ lies in $\mathcal{O}_\nu$, and $\nu$ is a valuation of the function field $F/k'$ of transcendence degree $n - d < n$. The hypothesis $\mathrm{LU}(p, n - d)$ over the field $k'$ gives local uniformization of $\nu$ over $k'$, and this gives local uniformization over $k$ (Volume 5, Lemma 1.4.2, the map node SG0000004F; Volume 9, Lemma 13.4.2). $\square$

The field $k' = k(y_1, \dots, y_d)$ is not perfect, even when $k$ is algebraically closed: $y_1$ has no $p$-th root in $k'$. So arrow (b) needs $\mathrm{LU}(p, n - d)$ over fields that are not perfect. This is the source of Remark 2.2.8.

### From the cells to local uniformization

**Theorem 2.2.4 (from the cells to local uniformization over one field).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$. Assume that for each function field $F/k$ of transcendence degree $n$ and each $r$ with $1 \le r \le n$, each valuation of $F/k$ in the cell $(r, n - r)$ has local uniformization. Then each valuation of each function field $F/k$ of transcendence degree $n$ has local uniformization.

Status: a result of this project, given Propositions 2.2.2 and 2.2.3. The case split is elementary. It is Volume 9, Theorem 14.3.6.

Lean: `Singularity.localUniformizationInDim_of_cells`, over all fields of characteristic $p$ at the same time, with $\mathrm{RR}(p, n)$ as a hypothesis, which `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves. Over the algebraically closed fields the form with no such hypothesis is `Singularity.T6Proof.localUniformizationAlgClosedInDim_of_lt_of_cells` (tamnd/singularity-lean#808).

*Proof.* Let $F/k$ have transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. The rank of $\nu$ is at most $r \le n$, so it is finite. There are four cases.

1. $\nu$ is trivial. Then $\mathcal{O}_\nu = F$. Its center on each affine model is the generic point, with local ring $F$, a field. A field is a regular local ring.
2. $\nu$ has rank at least 2. Proposition 2.2.2 applies.
3. $\nu$ has rank one and $d \ge 1$. Proposition 2.2.3 applies.
4. $\nu$ has rank one and $d = 0$. The value group is not zero and torsion free, so $r \ge 1$, and $r \le n$ by the Abhyankar inequality. So $\nu$ is in the cell $(r, n - r)$ with $1 \le r \le n$, and the hypothesis applies.

In each case $\nu$ has local uniformization. $\square$

**Theorem 2.2.5 (Layer I from the cells by strong induction).** Let $p$ be a prime and let $n \ge 0$. Then $\mathrm{LU}(p, m)$ holds for each $m \le n$ if and only if $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ holds for each $r \ge 1$ and $s \ge 0$ with $r + s \le n$.

Status: a result of this project, given Propositions 2.2.2 and 2.2.3. The induction is elementary. It is Volume 9, Theorem 14.3.7.

Lean: the direction from the cells is `Singularity.T0Induction.localUniformizationInDim_le_of_cells` (tamnd/singularity-lean#702), with $\mathrm{RR}(p, m)$ for $m \le n$ as a hypothesis, which `Singularity.T6RankReduction.rankOneReductionInDim_holds` proves. The other direction is `Singularity.localUniformizationCell_of_localUniformizationInDim`, for each cell.

*Proof.* Assume $\mathrm{LU}(p, m)$ for each $m \le n$. A valuation in the cell $(r, s)$ with $r + s \le n$ is a valuation of a function field of transcendence degree $r + s \le n$, so it has local uniformization. Conversely, assume the cells. We prove $\mathrm{LU}(p, m)$ for $m \le n$ by strong induction on $m$. For $m = 0$ each valuation of $F/k$ is trivial, because $F/k$ is algebraic, and case 1 of the proof of Theorem 2.2.4 applies. For $1 \le m \le n$, the induction hypothesis gives $\mathrm{LU}(p, j)$ for $j < m$, and Theorem 2.2.4 over each field $k$ of characteristic $p$, with the cells $(r, m - r)$, gives $\mathrm{LU}(p, m)$. $\square$

**Example 2.2.6 (arrow (b) in transcendence degree 3).** Let $k$ be algebraically closed, let $F = k(x, y, z)$, and let $\nu$ be the monomial valuation of $F/k$ with $\nu(x) = 1$ and $\nu(z) = \sqrt 2$ that is trivial on $k(y)$. Thus $\nu$ is the restriction to $F$ of the monomial valuation of $k(y)(x, z)$ over the field $k(y)$. Its value group is $\mathbb{Z} + \mathbb{Z}\sqrt 2$, so it has rank one and rational rank $r = 2$. Its residue field is $k(y)$, so $d = 1$. The valuation is not in a cell, and arrow (b) applies. It takes $y_1 = y$ and $k' = k(y)$. Over $k'$ the field $F = k'(x, z)$ has transcendence degree 2, and $\nu$ is in the cell $(2, 0)$ over $k'$. So the problem becomes local uniformization in transcendence degree 2 over the field $k(y)$, and $k(y)$ is not perfect. Here $\mathrm{LU}(p, 2)$ holds over each field [Lip78], so nothing is open. The point is the field: even for $k$ algebraically closed, arrow (b) leaves the class of algebraically closed fields.

### The ground field step

Recall from Section 0.1 that $\mathrm{GF}_n(p)$ is the implication $\mathrm{LU}^{\mathrm{ac}}(p, n) \Rightarrow \mathrm{LU}(p, n)$. Volume 9 writes $\mathrm{G}_n(p)$.

**Proposition 2.2.7 (local uniformization from the algebraically closed case).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{GF}_n(p)$ both hold.
2. If $n \le 3$, then $\mathrm{GF}_n(p)$ holds.

Status: elementary, given the cited $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$ [Lip78, CP19] for part 2. It is Volume 9, Proposition 14.5.4, parts 1 and 3.

Lean: part 1 is `Singularity.T0GroundField.localUniformizationInDim_iff_algClosed_and_ground`, proved for each $n$. Part 2 is `Singularity.General.G7GroundField.groundFieldInDim_le_three_of_cited`, proved with the cited theorems as hypotheses (tamnd/singularity-lean#1276, on main, not yet in a release).

*Proof.* 1. If $\mathrm{LU}(p, n)$ holds, then it holds over the algebraically closed fields, and the conclusion of $\mathrm{GF}_n(p)$ holds, so the implication holds. Conversely, $\mathrm{GF}_n(p)$ applied to $\mathrm{LU}^{\mathrm{ac}}(p, n)$ gives $\mathrm{LU}(p, n)$.

2. For $n \le 3$ the conclusion $\mathrm{LU}(p, n)$ holds: for $n \le 1$ it is proved, and for $n = 2, 3$ it is cited. So the implication holds. $\square$

**Remark 2.2.8 (the ground field step at each level).** The assembly of Section 2.1 needs $\mathrm{GF}_m(p)$ for each $m$ with $4 \le m \le n$, and not only for $m = n$. The step $m + 1$ over an algebraically closed field $k$ uses arrow (b), and arrow (b) uses $\mathrm{LU}(p, j)$ for $j \le m$ over the fields $k(y_1, \dots, y_e)$, which are not perfect. Arrow (a) also uses $\mathrm{LU}(p, j)$ over residue fields that are not algebraically closed. So $\mathrm{LU}^{\mathrm{ac}}(p, m)$ does not feed the induction, and $\mathrm{LU}(p, m)$ over all fields is needed. One could avoid the steps $\mathrm{GF}_m(p)$ only with a stronger form of the kernels: the cells over each field. This is Volume 9, Remark 14.7.8. So, by this route, a proof of local uniformization over the algebraically closed fields in every dimension does not give local uniformization over all fields without G7.

### The split of the ground field step

The ground field step has two layers: from the algebraically closed fields to the perfect fields, and from the perfect fields to all fields. Each layer is a descent of a uniformizing model along an extension of the field of constants. A uniformizing model over $k$ for a finite set $Z \subseteq \mathcal{O}_\nu$ is an affine model of $F/k$ that contains $Z$, is contained in $\mathcal{O}_\nu$, and has a regular local ring at the center of $\nu$. For a field $k_2 \supseteq k$ inside $\bar k$, we write $F[k_2]$ for the composite of $F$ and $k_2$.

**Definition 2.2.9 (the two descents, Volume 9, Definition 14.10.2).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{D}^{\mathrm{ins}}_n(p)$: for each field $k$ of characteristic $p$, each $a \in k \setminus k^p$ with $k' = k(a^{1/p})$, each function field $F/k$ of transcendence degree $n$, each valuation $\nu$ of $F/k$ with its extension $\nu'$ to $F' = F[k']$, and each finite set $Z \subseteq \mathcal{O}_\nu$: if there is a uniformizing model over $k'$ for $Z$ of $\nu'$, then there is a uniformizing model over $k$ for $Z$ of $\nu$.
2. $\mathrm{D}^{\mathrm{Gal}}_n(p)$: the same statement for each perfect field $k$ of characteristic $p$ and each finite Galois extension $k_2$ of $k$ inside $\bar k$ in place of $k'$, with $F_2 = F[k_2]$ and an extension $\nu_2$ of $\nu$ to $F_2$.

Status: definitions. Both hold for $n \le 3$, because $\mathrm{LU}(p, n)$ gives the conclusion of each instance. For each $n \ge 4$ no proof of either statement is known.

Lean: `Singularity.General.G7GroundField.DescentInsInDim p n` and `Singularity.General.G7GroundField.DescentGalInDim p n` (tamnd/singularity-lean#1276, on main, not yet in a release).

**Theorem 2.2.10 (the ground field step as two descents, G2.7).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{LU}^{\mathrm{perf}}(p, n)$ and $\mathrm{D}^{\mathrm{ins}}_n(p)$ imply $\mathrm{LU}(p, n)$.
2. $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, n)$.
3. Assume $\mathrm{LU}^{\mathrm{ac}}(p, n)$. Then $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ both hold. So, given $\mathrm{LU}^{\mathrm{ac}}(p, n)$, $\mathrm{GF}_n(p)$ is equivalent to $\mathrm{D}^{\mathrm{ins}}_n(p) \wedge \mathrm{D}^{\mathrm{Gal}}_n(p)$.

Status: paper. It is Volume 9, Theorem 14.10.3, elementary given Volume 9, Lemma 14.10.1 and Corollary 14.5.10. Volume 9 states and proves it for each $n$. The proof uses nothing that is special to $n = 4$.

Lean: the direction from $\mathrm{GF}_n(p)$ to the two descents in part 3 is `Singularity.General.G7GroundField.descentInsInDim_and_descentGalInDim_of_groundFieldInDim`, proved (tamnd/singularity-lean#1276, on main, not yet in a release). Parts 1 and 2, and the direction from the two descents in part 3, are not in Lean.

*Proof.* We follow Volume 9, Theorem 14.10.3.

1. Let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Let $\nu^{\mathrm{perf}}$ be the extension of $\nu$ to $F[k^{\mathrm{perf}}]$. It is the only extension, because $F[k^{\mathrm{perf}}]/F$ is purely inseparable. The field $F[k^{\mathrm{perf}}]$ is a function field of transcendence degree $n$ over the perfect field $k^{\mathrm{perf}}$, so $\mathrm{LU}^{\mathrm{perf}}(p, n)$ gives local uniformization of $\nu^{\mathrm{perf}}$. Volume 9, Lemma 14.10.1, with $k^{\mathrm{perf}}$ as the intermediate field, gives a finite extension $k_2$ of $k$ inside $k^{\mathrm{perf}}$ and a uniformizing model over $k_2$ for $Z$ of the restriction of $\nu^{\mathrm{perf}}$ to $F[k_2]$. The extension $k_2/k$ is finite and purely inseparable, so it is a tower $k = L_0 \subset L_1 \subset \dots \subset L_N = k_2$ with $L_l = L_{l - 1}(\gamma_l)$, $\gamma_l^p \in L_{l - 1}$ and $\gamma_l \notin L_{l - 1}$. Apply $\mathrm{D}^{\mathrm{ins}}_n(p)$ at each step, from $L_N$ down to $L_0$, with the ground field $L_{l - 1}$ and $a = \gamma_l^p$. This gives a uniformizing model over $k$ for $Z$ of $\nu$.

2. Let $k$ be perfect, let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Let $\bar\nu$ extend $\nu$ to $F[\bar k]$. By Volume 9, Corollary 14.5.10, $\bar\nu$ is a valuation of a function field of transcendence degree $n$ over $\bar k$, so $\mathrm{LU}^{\mathrm{ac}}(p, n)$ gives it local uniformization. Volume 9, Lemma 14.10.1, with $\bar k$ as the intermediate field, gives a finite extension $k_2$ of $k$ inside $\bar k$, and a uniformizing model for $Z$ over each finite extension $k_3 \supseteq k_2$ inside $\bar k$. Since $k$ is perfect, $k_2/k$ is separable, and its normal closure $k_3$ is a finite Galois extension of $k$. Then $\mathrm{D}^{\mathrm{Gal}}_n(p)$ gives a uniformizing model over $k$ for $Z$ of $\nu$.

3. If both descents hold, part 2 gives $\mathrm{LU}^{\mathrm{perf}}(p, n)$ and part 1 gives $\mathrm{LU}(p, n)$. Conversely, $\mathrm{LU}(p, n)$ gives a uniformizing model over $k$ for $Z$ of $\nu$ in each instance of the two descents. The last claim follows from Proposition 2.2.7, part 1. $\square$

The descent along a general finite extension of the constants is $\mathrm{D}^{\mathrm{c}}_n(p)$ (Volume 9, Definition 14.5.13). It implies $\mathrm{GF}_n(p)$, given Volume 9, Proposition 14.5.12 (Volume 9, Proposition 14.5.14). Both descents of Definition 2.2.9 are special cases of $\mathrm{D}^{\mathrm{c}}_n(p)$. Chapter 7 treats the two halves: the Galois half is target G7.2.1, and the inseparable half is target G7.2.2.

### Exercises

1. Let $\nu$ be a valuation of rank 3 of a function field of transcendence degree 4. Write $\nu$ as a composite as in the proof of Proposition 2.2.2, and give the largest possible transcendence degree of each residue field that occurs.
2. In Example 2.2.6, show that $k(y)$ is not perfect, and find the transcendence degree of $F$ over $k(y)$.
3. Show that the four cases of the proof of Theorem 2.2.4 cover each valuation and that cases 2, 3 and 4 do not overlap.
4. Prove the easy direction of Theorem 2.2.10, part 3, from the definitions, and compare it with the Lean theorem `Singularity.General.G7GroundField.descentInsInDim_and_descentGalInDim_of_groundFieldInDim`.
5. Show that $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ hold for $n \le 3$.

### Status

- Definitions 2.2.1 and 2.2.9 are definitions.
- Proposition 2.2.2 is a result of this project with no outside reading, a form of [NS14, Theorem 1.1]. It is proved in Lean.
- Proposition 2.2.3 is a result of this project. It is proved in Lean.
- Theorems 2.2.4 and 2.2.5 are elementary given Propositions 2.2.2 and 2.2.3. They are proved in Lean.
- Proposition 2.2.7 is elementary. Part 1 is proved in Lean. Part 2 is proved in Lean on main from the cited inputs, and it is not yet in a release.
- Theorem 2.2.10 is paper, elementary given Volume 9, Lemma 14.10.1. The direction from $\mathrm{GF}_n(p)$ is proved in Lean on main, and it is not yet in a release. The rest is not in Lean.
- Example 2.2.6 and Remark 2.2.8 add no new claim.

### Notes and references

- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Cited: Theorem 1.1, for comparison with arrow (a).
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Cited: Theorem 2.3.1, another form of arrow (a).
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Cited for arrow (b) in characteristic 0.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for $\mathrm{LU}(p, 2)$.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for $\mathrm{LU}(p, 3)$ over all fields.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Cited for the cell $(m, 0)$ over each field, in Remark 2.2.8 through Volume 9, Remark 14.7.8.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete case, through Volume 9, Remark 14.7.8.
