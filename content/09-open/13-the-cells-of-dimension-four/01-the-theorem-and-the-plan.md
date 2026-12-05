---
title: The theorem, the setting and the plan
nodes: [SG0000000Y]
sources: [Abh56, NS14, Tem23, KK05, KK09, Cut20, CP08, CP19, Lip78]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem, the setting and the plan

This chapter collects the proof of Target T6 in one place. Target T6 sorts the valuations of a function field of transcendence degree 4 in characteristic $p$ into cells, and it gives a status to each cell. The parts of the proof are in Section 2.7, in Section 3.43, and in Volumes 3 and 5. This chapter writes them again as one text for students, with each step proved or quoted with a precise reference. This section fixes the setting, defines the invariants and the cells, states the main theorem of the chapter, and explains why the ground field must be allowed to be any field of characteristic $p$.

### Setting

In this chapter $p$ is a prime number and $k$ is a field of characteristic $p$. We do not assume that $k$ is perfect, unless we say so. A *function field* $F/k$ is a finitely generated field extension of $k$, and $n = \operatorname{trdeg}_k F$. A *valuation* of $F/k$ is a valuation ring $\mathcal{O}_\nu$ of $F$ with $k \subseteq \mathcal{O}_\nu$. We write $\nu \colon F^\times \to \Gamma$ for the valuation, with the value group $\Gamma$ written additively, $\mathfrak{m}_\nu$ for the maximal ideal and $\kappa_\nu = \mathcal{O}_\nu/\mathfrak{m}_\nu$ for the residue field. The valuation is trivial on $k$, because $k^\times$ lies in the units of $\mathcal{O}_\nu$. The *trivial valuation* is $\mathcal{O}_\nu = F$.

An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A \subseteq F$ with $\operatorname{Frac} A = F$. A local ring is *essentially of finite type* over $k$ if it is the localization of a finitely generated $k$-algebra at a prime ideal. We use local uniformization in its affine form (Volume 3, Proposition 4.1.6): the valuation $\nu$ has *local uniformization* if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $F/k$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular. In Lean this is `Singularity.HasLocalUniformization`. If $k \subseteq k' \subseteq \mathcal{O}_\nu$ for a larger field $k'$, then $\nu$ is also a valuation of $F/k'$, and local uniformization over $k'$ is a second statement, with affine models over $k'$. We say "over $k'$" when we mean it.

### The statements and the invariants

**Definition 13.1.1 (the statements $\mathrm{LU}(p, n)$ and $\mathrm{Core}(p, n)$).** For $n \ge 0$, $\mathrm{LU}(p, n)$ is the statement: for each field $k$ of characteristic $p$ and each function field $F/k$ of transcendence degree $n$, each valuation of $F/k$ has local uniformization. $\mathrm{Core}(p, n)$ is the statement: for each such $k$ and $F/k$, each valuation $\nu$ of $F/k$ of rank one with $\kappa_\nu$ algebraic over $k$ has local uniformization.

This is Definition 3.43.1.

Status: a definition. The statements $\mathrm{LU}(p, n)$ for $n \le 3$ hold by Lemma 3.43.3, which cites [CP19]. The statement $\mathrm{LU}(p, 4)$ is open.

Lean: `Singularity.LocalUniformizationInDim` (the statement $\mathrm{LU}(p, n)$). The statement $\mathrm{Core}(p, n)$ is `Singularity.LocalUniformizationRankOneAlgebraicInDim`, where rank one is the condition that the Krull dimension of $\mathcal{O}_\nu$ is 1.

The field $k$ in $\mathrm{LU}(p, n)$ is each field of characteristic $p$. It need not be perfect, and it need not be algebraically closed. The last part of this section explains why. Conjecture 2.3.1 of this volume is $\mathrm{LU}(p, 4)$ for each prime $p$, in the Lean form `Singularity.LocalUniformizationFour`. It is open.

**Definition 13.1.2 (the invariants).** Let $\nu$ be a valuation of a function field $F/k$ of transcendence degree $n$.

1. The *rank* of $\nu$ is the number of convex subgroups $\Delta \ne \Gamma$ of $\Gamma$ (Volume 3, Definition 1.2.1).
2. The *rational rank* is $r = \dim_\mathbb{Q}(\Gamma \otimes_\mathbb{Z} \mathbb{Q})$.
3. The *residue transcendence degree* is $d = \operatorname{trdeg}_k \kappa_\nu$.
4. The *transcendence defect* is $s = n - r - d$.

This is Definition 2.7.2. Section 3.43 writes $t(\nu)$ for $d$. We write $d(\nu)$, $r(\nu)$ and $s(\nu)$ when we must name the valuation. The rank is a number only when $\Gamma$ has finitely many convex subgroups. For a valuation of a function field this is always true (Theorem 13.2.13), and Proposition 13.1.3 shows that $r$, $d$ and $s$ are finite.

Status: a definition.

Lean: `Singularity.rationalRank` (the number $r$) and `Singularity.residueTrdeg` (the number $d$). In Lean the rank is the Krull dimension `ringKrullDim` of the valuation ring. The two agree by Volume 3, Corollary 1.2.4.

**Proposition 13.1.3 (the Abhyankar inequality, Abhyankar [Abh56]).** In Definition 13.1.2, $r + d \le n$, so $s \ge 0$. The rank of $\nu$ is at most $r$.

Node: SG0000000Y · Lean: `Singularity.abhyankar_inequality`

Status: a theorem of the literature. Volume 3 proves it in full.

*Proof.* Volume 3, Theorem 2.1.5, gives $r + d \le n$. Proposition 13.2.12 gives that the rank is at most $r$. $\square$

So the rank, $r$ and $d$ are at most $n$, and the rank is finite. A valuation with $s = 0$ is an *Abhyankar valuation*. In Lean this is `Singularity.IsAbhyankarValuation`.

### The cells

The theorem of Novacoski and Spivakovsky [NS14] and the height reduction of Temkin [Tem23] reduce local uniformization to valuations of rank one. Section 3.43 gives a direct proof for function fields (Proposition 3.43.8), and Section 13.5 will write it again. Lemma 3.43.4 reduces it further to valuations with $d = 0$. So the valuations that matter are the valuations of rank one with $d = 0$. For them $r + s = n$, and the pair $(r, s)$ sorts them.

**Definition 13.1.4 (the cells).** Let $r, s \ge 0$. The *cell* $(r, s)$ is the class of the valuations $\nu$ of function fields $F/k$ with $\operatorname{trdeg}_k F = r + s$, rank one, $d = 0$ and rational rank $r$. The statement $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ says: for each field $k$ of characteristic $p$, each valuation in the cell $(r, s)$ has local uniformization.

Status: a definition. Example 13.1.12 places some valuations in their cells.

Lean: `Singularity.LocalUniformizationCell` (the statement $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$), `Singularity.LocalUniformizationAbhyankarCell` (the cell $(n, 0)$), `Singularity.LocalUniformizationDefectOneCell` (the cell $(r, 1)$). The form over algebraically closed fields is `Singularity.LocalUniformizationCellAlgClosed`, in `Singularity/Valuation/T6Statements.lean` on the main branch (tamnd/singularity-lean#703).

**Lemma 13.1.5 (each valuation of rank one with $d = 0$ lies in one cell).** Let $\nu$ be a valuation of rank one of a function field $F/k$ of transcendence degree $n$, with $d = 0$. Then $1 \le r \le n$, and $\nu$ lies in the cell $(r, n - r)$ and in no other cell. The cell $(0, s)$ is empty for each $s$.

Status: elementary.

Lean: `Singularity.exists_rationalRank_eq_of_ringKrullDim_eq_one` (the bounds $1 \le r \le n$), `Singularity.localUniformizationCell_zero_left` (the cell $(0, s)$ is empty), `Singularity.localUniformizationRankOneAlgebraicInDim_iff_cells` ($\mathrm{Core}(p, n)$ is equivalent to the cells $(r, n - r)$ with $r \ge 1$).

*Proof.* Rank one means that $\Gamma$ has exactly one convex subgroup different from $\Gamma$, namely $0$. So $\Gamma \ne 0$. An ordered group is torsion free: if $\gamma > 0$, then $m\gamma > 0$ for each $m \ge 1$, and the case $\gamma < 0$ is the same. For a torsion free group the map $\Gamma \to \Gamma \otimes_\mathbb{Z} \mathbb{Q}$ is injective, because $\Gamma \otimes_\mathbb{Z} \mathbb{Q}$ is the localization of the $\mathbb{Z}$-module $\Gamma$ at $\mathbb{Z} \setminus \{0\}$. So $\Gamma \otimes_\mathbb{Z} \mathbb{Q} \ne 0$ and $r \ge 1$. By Proposition 13.1.3, $r = r + d \le n$. Then $s = n - r$, and the cell of $\nu$ is $(r, n - r)$. The pair is fixed by $\nu$, so there is no other cell. A valuation of rank one has $r \ge 1$, so the cell $(0, s)$ is empty. $\square$

**Remark 13.1.6 (the residue field over an algebraically closed field).** If $k$ is algebraically closed and $d = 0$, then $\kappa_\nu = k$. Indeed $\kappa_\nu$ is algebraic over the image of $k$, and this image is algebraically closed. So over an algebraically closed field a cell is a class of valuations of rank one with residue field $k$. Over a field that is not perfect this fails, and the residue field can be purely inseparable over $k$ (Exercise 5).

Status: elementary.

Lean: `Singularity.surjective_algebraMap_residueField_iff`.

In a cell, $\nu$ is an Abhyankar valuation if and only if $s = 0$, because $d = 0$. In Lean this is `Singularity.isAbhyankarValuation_iff_of_cell`. So the cell $(n, 0)$ is the class of the Abhyankar valuations of rank one with $d = 0$, and the cells with $s \ge 1$ contain no Abhyankar valuation.

### The main theorem

The main theorem collects the cells of dimension 4 over an algebraically closed field. It is a conditional statement. Its hypotheses are the two open kernels K2 and K3 of Section 2.7. It does not prove local uniformization in transcendence degree 4.

**Theorem 13.1.7 (the cells of dimension four).** Let $k$ be an algebraically closed field of characteristic $p$. Assume Conjecture 2.7.11 (kernel K2) and Conjecture 2.7.12 (kernel K3) for $k$. Then each valuation of each function field $F/k$ of transcendence degree 4 has local uniformization.

Status: a result of this project with cited input. It is Proposition 2.7.14 with Conjecture 2.7.10 replaced by Theorem 4.1.1 (Target T1). The proof uses the theorems [CP19, Theorem 1.1] (through Lemma 3.43.3), [KK05, Theorem 1.1] and [KK09, Theorem 1.5], Corollary 3.43.10 and Theorem 4.1.1. Corollary 3.43.10 and Theorem 4.1.1 are results of this project with written proofs. They are not in a journal, and an outside expert has not read them. Since Conjectures 2.7.11 and 2.7.12 are open, the theorem does not prove $\mathrm{LU}(p, 4)$, and it does not prove local uniformization over any field in transcendence degree 4.

Lean: `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` in `Singularity/Valuation/T6Proof.lean`, proved on the main branch with the hypothesis `Singularity.T6CellTableFour` (tamnd/singularity-lean#808). The fields `k2` and `k3` of this hypothesis are Conjectures 2.7.11 and 2.7.12. Lean now proves the field `k2`, so `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` gives the theorem in Lean with K3 as its only open hypothesis (tamnd/singularity-lean#1094). Remark 13.1.8 describes its form.

*Proof.* Let $\nu$ be a valuation of $F/k$, where $\operatorname{trdeg}_k F = 4$. By Lemma 3.43.3, $\mathrm{LU}(p, m)$ holds for each $m \le 3$. So Corollary 3.43.10 applies. If the rank of $\nu$ is at least 2, or $d \ge 1$, then $\nu$ has local uniformization. The trivial valuation has $d = 4$, so it is in this case.

Otherwise $\nu$ has rank one and $d = 0$. By Remark 13.1.6, $\kappa_\nu = k$. By Lemma 13.1.5, $\nu$ lies in the cell $(r, 4 - r)$ with $1 \le r \le 4$. The group $\Gamma$ is torsion free of rational rank $r$, so it is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$.

1. $r = 4$. Then $s = 0$, and $\nu$ is an Abhyankar valuation. Its residue field $k$ is separable over $k$. So $\nu$ has local uniformization by [KK05, Theorem 1.1] (Theorem 2.7.6).
2. $r = 3$ and $\Gamma$ is finitely generated. Then $\Gamma \cong \mathbb{Z}^3 = \mathbb{Z}^{n-1}$ with $n = 4$, the residue field is $k$, and Theorem 4.1.1 gives local uniformization.
3. $r = 3$ and $\Gamma$ is not finitely generated. Then Conjecture 2.7.11 gives local uniformization.
4. $r \le 2$ and $(F, \nu)$ is in the complete case. Then [KK09, Theorem 1.5] (Theorem 2.7.7) gives local uniformization.
5. $r \le 2$ and $(F, \nu)$ is not in the complete case. Then Conjecture 2.7.12 gives local uniformization.

The five cases cover each $r$ with $1 \le r \le 4$. So $\nu$ has local uniformization. $\square$

The proof is bookkeeping, and its weight is in the cited results. Sections 13.2 to 13.9 write each input in full or state it with its exact hypotheses, and Section 13.10 gives the proof again with the table of the cells. Case 2 contains both the complete case and the case of a finite distance of the cell $(3, 1)$ with $\Gamma \cong \mathbb{Z}^3$. In case 5 with $r = 1$, the group $\Gamma$ is not discrete, because a valuation with $\Gamma \cong \mathbb{Z}$ is in the complete case (Proposition 2.7.9, part 3).

**Remark 13.1.8 (the form in Lean).** The Lean statement of Theorem 13.1.7 takes one hypothesis, the structure `Singularity.T6CellTableFour`. It has five fields. The field `two` is `Singularity.LocalUniformizationTrdegTwo`, local uniformization in transcendence degree 2 over each field (Lipman, Volume 5, Proposition 3.1.2). The field `three` is `Singularity.localUniformization_three`, local uniformization in transcendence degree 3 over each field (Cossart and Piltant, Lemma 3.43.3). The field `complete` is the complete case [KK09, Theorem 1.5], as the statement `Singularity.LocalUniformizationCompleteCase`. The fields `k2` and `k3` are the kernels K2 and K3, as the statements `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated` and `Singularity.LocalUniformizationNotCompleteCell`. The first three fields are theorems of the literature. The last two are open on paper. All five are definitions of type `Prop`, and none of them is an axiom. Lean proves the field `k2`: `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` gives it from the Lean proofs of Targets T2 and T3 (tamnd/singularity-lean#1094). The theorem `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree` builds the table from the fields `two`, `three`, `complete` and `k3` only, and `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` are the two final forms below with this table. So the open inputs of the Lean form are K3 and, for the second form, the statement `Singularity.LocalUniformizationOfAlgClosedFour`. The conclusion is `Singularity.LocalUniformizationAlgClosedInDim` for $n = 4$ and each prime $p$. Arrows (a) and (b), the cell $(4, 0)$, the finitely generated part of the cell $(3, 1)$ and the discrete part of the cell $(1, 3)$ are treated inside the Lean proof. So the Lean form proves the cell $(4, 0)$ over an algebraically closed field with no cited input (Section 13.7), while the proof above cites [KK05] for it. This Lean proof of the cell is on the main branch: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` proves the cell $(n, 0)$ over the algebraically closed fields of each prime characteristic with no hypothesis (tamnd/singularity-lean#728). A second theorem, `Singularity.T6Proof.localUniformizationFour_of_cellTable`, adds the open hypothesis `Singularity.LocalUniformizationOfAlgClosedFour` of Remark 13.1.11 and concludes `Singularity.LocalUniformizationFour`. Both theorems are box A7 (tamnd/singularity-lean#808). An earlier form on the main branch is `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`. It has two more hypotheses, arrow (a) over each algebraically closed field and Target T1, and it takes the cell $(4, 0)$ from the field `complete`. Box A7 proves arrow (a) over each field of characteristic $p$ from the fields `two` and `three` (`Singularity.T6Proof.rankOneReductionOverField_four`), and box A6 gets Target T1 from its proof (tamnd/singularity-lean#810). Section 13.12 gives both forms and the boxes of tamnd/singularity-lean#687 that remove the extra hypotheses.

Status: a description of the Lean statements. All of them are on the main branch.

Lean: `Singularity.T6CellTableFour`, `Singularity.LocalUniformizationCompleteCase`, `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated`, `Singularity.LocalUniformizationNotCompleteCell`, `Singularity.LocalUniformizationAlgClosedInDim`, `Singularity.LocalUniformizationOfAlgClosedFour` and `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` are in `Singularity/Valuation/T6Statements.lean` on the main branch (tamnd/singularity-lean#703). `Singularity.LocalUniformizationTrdegTwo`, `Singularity.localUniformization_three` and `Singularity.LocalUniformizationFour` are also on the main branch. The final forms `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `Singularity.T6Proof.localUniformizationFour_of_cellTable` are in `Singularity/Valuation/T6Proof.lean` on the main branch (tamnd/singularity-lean#808). `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` is on the main branch (tamnd/singularity-lean#728), and so is `Singularity.T6RankReduction.rankOneReductionInDim_holds` (tamnd/singularity-lean#735). The theorems of the namespace `Singularity.T3KernelTwo` are in `Singularity/Valuation/T3KernelTwo.lean` on the main branch (tamnd/singularity-lean#1094).

### The ground field

Arrow (b) of Target T6 changes the ground field. If $d \ge 1$, choose $y_1, \dots, y_d \in \mathcal{O}_\nu$ whose residues form a transcendence basis of $\kappa_\nu$ over $k$. Then $\nu$ is a valuation of $F$ over the larger field $k' = k(y_1, \dots, y_d)$, with $\operatorname{trdeg}_{k'} F = n - d$ (Section 13.4). The new field $k'$ is never perfect, even if $k$ is algebraically closed.

**Lemma 13.1.9 (a rational function field is not perfect).** Let $L$ be a field of characteristic $p$, and let $y$ be transcendental over $L$. Then $y$ is not a $p$-th power in $L(y)$, and $X^p - y$ is irreducible over $L(y)$. So $L(y)$ is not perfect. In particular, if $y_1, \dots, y_t$ are algebraically independent over $k$ and $t \ge 1$, then $k(y_1, \dots, y_t)$ is not perfect.

Status: elementary.

Lean: this statement is not in Lean.

*Proof.* Assume $y = (g/h)^p$ with $g, h \in L[y]$ and $h \ne 0$. Then $y h^p = g^p$ in $L[y]$, and $g \ne 0$. Compare the degrees in $y$: $1 + p \deg h = p \deg g$. The left side is $1$ modulo $p$, and the right side is $0$ modulo $p$. This is a contradiction. So $y$ is not a $p$-th power.

Let $\alpha$ be a root of $X^p - y$ in an algebraic closure of $L(y)$. Then $X^p - y = X^p - \alpha^p = (X - \alpha)^p$, because the characteristic is $p$. A monic factor of $X^p - y$ in $L(y)[X]$ of degree $j$ with $0 < j < p$ is $(X - \alpha)^j$. Indeed $L(y)[X] \subseteq \bar L[X]$ for an algebraic closure $\bar L$ of $L(y)$, the ring $\bar L[X]$ is a unique factorization domain, and the only monic factors of $(X - \alpha)^p$ in it are the powers $(X - \alpha)^j$. Its coefficient of $X^{j-1}$ is $-j\alpha$, and it lies in $L(y)$. Since $j$ is invertible in $L$, $\alpha \in L(y)$, and $y = \alpha^p$ is a $p$-th power. This is false, so $X^p - y$ is irreducible.

For the last claim, put $L = k(y_2, \dots, y_t)$. The element $y_1$ is transcendental over $L$, because $y_1, \dots, y_t$ are algebraically independent, and $k(y_1, \dots, y_t) = L(y_1)$. $\square$

Over a field that is not perfect, a regular ring need not be smooth. The next example shows this in the simplest case.

**Example 13.1.10 (regular but not smooth).** Let $k$ be any field of characteristic $p$, let $k' = k(y)$ with $y$ transcendental, and let $A = k'[z]/(z^p - y)$. By Lemma 13.1.9 the polynomial $z^p - y$ is irreducible, so $A$ is a field, namely $k'(y^{1/p})$. A field is a regular local ring of dimension 0. But $A$ is not smooth over $k'$. Let $\alpha = y^{1/p}$ in an algebraic closure. In $A \otimes_{k'} k'(\alpha) = k'(\alpha)[z]/(z^p - y)$ the element $z - \alpha$ is not 0, and $(z - \alpha)^p = z^p - y = 0$. So $A$ is not geometrically reduced over $k'$, and a smooth algebra is geometrically reduced. The derivative of $z^p - y$ with respect to $z$ is $p z^{p-1} = 0$, so the Jacobian criterion fails as well. The same happens for $A[x] = k'[x, z]/(z^p - y)$, a polynomial ring in $x$ over the field $A$: it is regular of dimension 1 and not smooth over $k'$ (Volume 5, the Remark after Lemma 1.4.2). Indeed $A[x] \otimes_{k'} k'(\alpha) = (A \otimes_{k'} k'(\alpha))[x]$ contains the nonzero nilpotent element $z - \alpha$, and $A[x]$ is a polynomial ring in one variable over a field, so it is a regular domain of dimension 1.

Status: elementary.

Lean: this example is not in Lean.

**Remark 13.1.11 (the ground field quantifier).** The quantifier "for each field $k$ of characteristic $p$" in $\mathrm{LU}(p, n)$ has two roles in this chapter.

1. Downward. Arrow (b) uses local uniformization in transcendence degree $n - d$ over $k' = k(y_1, \dots, y_d)$. By Lemma 13.1.9 this field is not perfect when $d \ge 1$, even if $k$ is algebraically closed. So Theorem 13.1.7, which is over an algebraically closed field, needs $\mathrm{LU}(p, m)$ for $m \le 3$ over fields that are not perfect. Local uniformization asks for a regular center, not a smooth one, and this is the right notion over $k'$ (Example 13.1.10). If $k$ is perfect, then $k'$ is finitely generated over a perfect field, and [CP08] with its sequel is enough in transcendence degree 3. Over an arbitrary field of characteristic $p$ the proof needs [CP19, Theorem 1.1] (Lemma 3.43.3).
2. Upward. Theorem 13.1.7 gives local uniformization only over algebraically closed fields. To pass to $\mathrm{LU}(p, 4)$, one needs the statement: if each valuation of each function field of transcendence degree 4 over each algebraically closed field of characteristic $p$ has local uniformization, then $\mathrm{LU}(p, 4)$ holds. In Lean this is the statement `Singularity.LocalUniformizationOfAlgClosedFour`. It is open. A finite extension of the constants gives a finite extension of $F$, and no known argument moves local uniformization down along a finite extension of $F$ (Remark 3.43.13). Such a descent would prove local uniformization in general, because local uniformization holds after a finite extension of $F$ [KK09].

Status: the first part is a consequence of Lemma 13.1.9 and Lemma 3.43.3. The statement of the second part is open.

Lean: the statement of part 2 is `Singularity.LocalUniformizationOfAlgClosedFour`, in `Singularity/Valuation/T6Statements.lean`. It is a definition of type `Prop` with no proof. Part 1 is not in Lean.

### The cells of dimension four

The table gives the status of each arrow and each cell for $n = 4$, over an algebraically closed field $k$. It is the table of Section 2.7, with the row of Target T1 updated. Section 13.10 will give it again with the proofs.

| Arrow or cell | Value group | Status | Section |
|---|---|---|---|
| (a) rank 2 or more | | proved: Proposition 3.43.8, from $\mathrm{LU}(p, m)$ for $m \le 3$ | 13.5 |
| (b) $d \ge 1$ | | proved: Lemma 3.43.4, from $\mathrm{LU}(p, m)$ for $m \le 3$ | 13.4 |
| $(4, 0)$ | $\mathbb{Z}^4$ | known: [KK05, Theorem 1.1] | 13.7 |
| $(3, 1)$ | $\mathbb{Z}^3$ | proved over an algebraically closed field: Theorem 4.1.1 (Target T1) | 13.9 |
| $(3, 1)$ | not finitely generated | open: kernel K2, Conjecture 2.7.11 | 13.9 |
| $(2, 2)$ | $\mathbb{Z}^2$, complete case | known: [KK09, Theorem 1.5] | 13.8 |
| $(2, 2)$ | other | open: kernel K3, Conjecture 2.7.12 | 13.11 |
| $(1, 3)$ | $\mathbb{Z}$ | known: Proposition 2.7.9, part 3, with [KK09, Theorem 1.5] | 13.8 |
| $(1, 3)$ | not discrete | open: kernel K3, Conjecture 2.7.12 | 13.11 |
| each cell | $k$ not algebraically closed | open: Remark 13.1.11 | 13.11 |

The input $\mathrm{LU}(p, m)$ for $m \le 3$ of arrows (a) and (b) is Lemma 3.43.3, from [CP19], and for $m = 2$ also Lipman [Lip78] (Volume 5, Proposition 3.1.2). The row of Target T1 has a written proof (Chapter 4) and a Lean proof, `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. Neither has had an outside reading.

### The plan

The chapter has twelve sections. Sections 13.2 and 13.3 give the tools. Sections 13.4 and 13.5 give the two arrows. Sections 13.6 to 13.9 treat the low dimensions and the cells. Sections 13.10 to 13.12 give the table, the open part and the formal proof.

1. Section 13.2 proves the dimension formulas (D1) and (D2) of Lemma 3.43.2 from the Noether normalization, and it proves that the rank of a valuation of a function field is finite.
2. Section 13.3 proves that a group of finite rank has a smallest nonzero convex subgroup $\Delta$, and that $\Delta$ is archimedean. It builds the coarsening $\nu_1$ of $\nu$ with respect to $\Delta$ and the residue valuation $\bar\nu$, and it proves $d(\nu_1) \ge 1$.
3. Section 13.4 proves arrow (b): the change of the ground field (Volume 5, Lemma 1.4.2) and Lemma 3.43.4.
4. Section 13.5 will prove arrow (a): the gluing lemma, Proposition 3.43.8 and Theorem 3.43.9.
5. Section 13.6 will treat the transcendence degrees 0 to 3.
6. Sections 13.7, 13.8 and 13.9 will treat the Abhyankar cell, the complete case and the cell $(3, 1)$.
7. Section 13.10 will give the table and the proof of Theorem 13.1.7 with the table, Section 13.11 will state what stays open, and Section 13.12 will describe the formal proof.

### Worked examples

**Example 13.1.12 (the invariants and the cells of four valuations).** Let $k$ be a field.

1. Let $F = k(x, y, z, w)$, and let $\nu = \operatorname{ord}_x$ be the valuation of the discrete valuation ring $k[x, y, z, w]_{(x)}$. Its value group is $\mathbb{Z}$, so the rank is 1 and $r = 1$. Its residue field is $k[x, y, z, w]_{(x)}/(x) = k(y, z, w)$, so $d = 3$ and $s = 4 - 1 - 3 = 0$. Since $d \ne 0$, $\nu$ is in no cell. Arrow (b) moves it into the cell $(1, 0)$ over the field $k(y, z, w)$ (Example 13.4.9).
2. Let $F = k(x, y, z, w)$, and let $\nu$ be the monomial valuation of Volume 3, Lemma 1.6.1, over the field $k(z, w)$, on $k(z, w)(x, y)$ with values in $\mathbb{R}$, $\nu(x) = 1$ and $\nu(y) = \sqrt 2$. By Volume 3, Example 1.6.3, over the field $k(z, w)$, distinct monomials $x^i y^j$ have distinct values, the value group is $\mathbb{Z} + \mathbb{Z}\sqrt 2$, and the residue field is $k(z, w)$. So the rank is 1, $r = 2$, $d = 2$ and $s = 0$. Again $\nu$ is in no cell. Over $k(z, w)$ it is in the cell $(2, 0)$ (Proposition 13.4.4).
3. Let $F = k(x, y, z, w)$, and let $\nu$ be the monomial valuation over the field $k(z, w)$ on $k(z, w)(x, y)$ with values in $\mathbb{Z}^2$ with the lexicographic order, $\nu(x) = (0, 1)$ and $\nu(y) = (1, 0)$. By Volume 3, Example 1.6.4, over the field $k(z, w)$, the value group is $\mathbb{Z}^2$, the rank is 2 and the residue field is $k(z, w)$. So $r = 2$, $d = 2$ and $s = 0$. The rank is 2, so $\nu$ is in no cell, and arrow (a) treats it (Section 13.5).
4. Let $F = k(x, y)$, let $\varphi = \sum_{i \ge 1} t^{i!} \in k[[t]]$, and let $\nu$ be the valuation of the arc $(t, \varphi(t))$ of Volume 3, Section 1.6. The series $\varphi$ is transcendental over $k(t)$ (Volume 3, Lemma 1.6.5), so $\nu(f) = \operatorname{ord}_t f(t, \varphi(t))$ is a valuation of $F/k$. Its value group is a subgroup of $\mathbb{Z}$ that contains $\nu(x) = 1$, so it is $\mathbb{Z}$, the rank is 1 and $r = 1$. Its residue field is a subfield of the residue field $k$ of $k((t))$ that contains $k$, so it is $k$ and $d = 0$. So $s = 2 - 1 - 0 = 1$, and $\nu$ lies in the cell $(1, 1)$, as Lemma 13.1.5 says. It is not an Abhyankar valuation.

In items 1 to 3 the inequality of Proposition 13.1.3 is an equality, $r + d = 4$. In item 4 it is strict, $r + d = 1 < 2$.

Status: elementary.

Lean: this example is not in Lean.

### Exercises

1. Find the rank, $r$, $d$ and $s$ of each valuation. (a) The order of vanishing along $x = 0$ on $k(x, y, z, w)$. (b) The monomial valuation of $k(x_1, x_2, x_3, x_4)$ with values in $\mathbb{Z}^4$ with the lexicographic order and $\nu(x_i) = e_i$, the $i$-th unit vector. (c) The valuation of Example 3.43.7 on $k(y, z, w)$. Hint: in (b) the values of the monomials are distinct, so the value group is $\mathbb{Z}^4$, and the convex subgroups are $0^{4-j} \times \mathbb{Z}^j$ (Volume 3, Example 1.2.7). In (c) the value group is $(\mathbb{Z} + \mathbb{Z}\sqrt 2) \times \mathbb{Z}$.
2. Let $L$ be a perfect field of characteristic $p$, and let $y$ be transcendental over $L$. Show that $L(y)^p = L(y^p)$ and that $[L(y) : L(y)^p] = p$. Hint: $y$ is a root of $X^p - y^p$, and Lemma 13.1.9 over the field $L(y^p)$ gives its irreducibility.
3. Show that a valuation of rank 0 is the trivial valuation, and that it has $d = n$ and $r = 0$. Deduce that the trivial valuation is in no cell. Hint: rank 0 means $\Gamma = 0$, so each nonzero element is a unit of $\mathcal{O}_\nu$.
4. Show that $\mathrm{Core}(p, n)$ holds if and only if $\mathrm{LU}_{\mathrm{cell}}(p, r, n - r)$ holds for each $r$ with $1 \le r \le n$. Hint: use Lemma 13.1.5.
5. Let $k = \mathbb{F}_p(t)$ with $t$ transcendental over $\mathbb{F}_p$, let $F = k(x)$, and let $\nu$ be the order of vanishing at the prime element $x^p - t$ of $k[x]$. Show that $\nu$ lies in the cell $(1, 0)$ and that $\kappa_\nu = k(t^{1/p})$ is purely inseparable of degree $p$ over $k$. Hint: Lemma 13.1.9 over $L = \mathbb{F}_p$, with $t$ in place of $y$, shows that $X^p - t$ is irreducible over $k$. The valuation ring is $k[x]_{(x^p - t)}$, its residue field is $k[x]/(x^p - t)$, and the residue of $x$ is a $p$-th root of $t$.

### What this section does not prove

- It does not prove local uniformization in transcendence degree 4, and it does not prove resolution of singularities in characteristic $p$ in dimension 4 or more. Theorem 13.1.7 assumes the open kernels K2 and K3. Lean proves the Lean form of K2, but the Lean form of the theorem still assumes K3.
- It does not prove the statement `Singularity.LocalUniformizationOfAlgClosedFour` of Remark 13.1.11. So it gives nothing over a field that is not algebraically closed in transcendence degree 4.
- It does not treat the patching statement of Layer II (Conjecture 2.7.13).
- It does not prove the cited inputs of Theorem 13.1.7. Sections 13.2 to 13.9 treat them.

### Status

- Definitions 13.1.1, 13.1.2 and 13.1.4 are the definitions of Sections 2.7 and 3.43.
- Proposition 13.1.3 is a theorem of the literature [Abh56], proved in Volume 3.
- Lemma 13.1.5, Remark 13.1.6, Lemma 13.1.9 and Examples 13.1.10 and 13.1.12 are elementary.
- Theorem 13.1.7 is a result of this project with cited input. It is not in a journal, and an outside expert has not read it. Its Lean form is proved on the main branch with the table as its hypothesis (tamnd/singularity-lean#808). Lean proves the field K2 of the table (tamnd/singularity-lean#1094), and `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` has K3 as its only open hypothesis. So Lean does not prove the theorem without K3. On paper K2 stays open (Section 2.7).
- The second part of Remark 13.1.11 is open.

### Notes and references

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the inequality, through Volume 3, Theorem 2.1.5.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Cited for arrow (a), Theorem 1.1.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Cited for arrow (a), Theorem 2.3.1.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, for the cell $(4, 0)$.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, for the complete case, and the main theorem, in Remark 13.1.11.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Cited for the Abhyankar cell over a field that is not perfect (Section 13.7).
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). With its sequel, cited for transcendence degree 3 over a field that is finitely generated over a perfect field.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Theorem 1.1, through Lemma 3.43.3.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for transcendence degree 2, through Volume 5, Proposition 3.1.2.
