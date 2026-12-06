---
title: "Dimension n after the targets"
nodes: []
sources: [KK05, KK09, Cut20, NS14, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension n after the targets

Section 14.7 ran the assembly in each dimension $n \ge 4$ with the kernels $\mathrm{K2}_m$ and $\mathrm{K3}_m$ of Definition 14.7.1. Targets T1, T2 and T3 are stated for each rational rank, and Lean now proves the kernel $\mathrm{K2}_m(p)$ for each $m$. This section records what the targets of this volume give in dimension $n$. It splits each cell of dimension $m$ into parts and gives the state of each part on paper and in Lean (Definition 14.11.1, Remark 14.11.6). It proves that Targets T1, T2 and T3 give the whole cell $(m - 1, 1)$ over an algebraically closed field in each dimension (Proposition 14.11.5). It says what Targets T4, T5, T7 and T9 give in the cells with $s \ge 2$, and which results are uniform in $n$ (Proposition 14.11.7, Remarks 14.11.8 and 14.11.9). It proves $\mathrm{Res}(p, n)$ from a shorter list of open statements: $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$ (Theorem 14.11.10). Resolution of singularities in characteristic $p > 0$ is open in each dimension $n \ge 4$. Nothing here proves $\mathrm{Res}(p, n)$ or $\mathrm{LU}(p, n)$ for any $n \ge 4$ and any prime $p$, and nothing here proves an open kernel.

### Setting

We keep the setting of Section 14.7. For $n \ge 0$, $\mathrm{Res}(p, n)$ is Definition 2.5.1, Layer I and $\mathrm{Patch}(p, n)$ are those of Definition 14.1.2, $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, r, s)$ is Definition 14.3.1, $\mathrm{G}_m(p)$ is Definition 14.5.2, and $\mathrm{K2}_m$ and $\mathrm{K3}_m$ are Definition 14.7.1. The cells are those of Definition 13.1.4: the cell $(r, s)$ is the class of the valuations of rank one with $d = 0$, rational rank $r$ and $s = \operatorname{trdeg}_k F - r$. The complete case is Definition 13.8.1. The Setting of Section 13.8 allows each transcendence degree, so Proposition 13.8.3 holds in each dimension. For a torsion free abelian group $\Gamma$ of finite rational rank we write $e(\Gamma) = \dim_{\mathbb{F}_p} \Gamma/p\Gamma$, as in Section 13.9. Lemma 13.9.1 is a statement on groups, and it holds for each rational rank $r$.

### The parts of a cell

**Definition 14.11.1 (the parts of a cell).** Let $p$ be a prime, let $m \ge 2$, and let $k$ be an algebraically closed field of characteristic $p$. Let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $d = 0$ and rational rank $r$, so that $\nu$ is in the cell $(r, s)$ with $s = m - r$.

1. If $s = 0$, then $\nu$ is in the *Abhyankar part*. It is the whole cell $(m, 0)$.
2. If $s = 1$, then $\nu$ is in the *finitely generated part* if $\Gamma$ is finitely generated, in the *tame part* if $\Gamma$ is not finitely generated and $e(\Gamma) = m - 1$, and in the *wild part* if $\Gamma$ is not finitely generated and $e(\Gamma) < m - 1$.
3. If $s \ge 2$, then $\nu$ is in the *complete part* if $(F, \nu)$ is in the complete case, in the part $\mathrm{Z}(r, s)$ if $\Gamma \cong \mathbb{Z}^r$ and $(F, \nu)$ is not in the complete case, and in the part $\mathrm{N}(r, s)$ if $\Gamma$ is not finitely generated.

Status: definitions. For $m = 4$ and $s = 1$ the three parts are those of Lemma 13.9.3. For $m = 4$ and $s \ge 2$, the parts $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$ are parts 1, 2 and 3 of K3 in Proposition 13.11.5.

Lean: the parts of a cell with $s \ge 2$ are `Singularity.General.IsCompletePart`, `Singularity.General.IsPartZ` and `Singularity.General.IsPartN`, in `Singularity/General/G4LayerI/Parts.lean` (tamnd/singularity-lean#1264, in Release 0.10.31 of singularity-lean). Local uniformization on them is `Singularity.General.LocalUniformizationPartZ p r s` and `Singularity.General.LocalUniformizationPartN p r s`. The parts with $s \le 1$ have no names. Lean states local uniformization on them as follows, with $r = m - 1$ for $s = 1$. The finitely generated part is `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r`, the tame part is `Singularity.LocalUniformizationTameCorankOne p r`, and the wild part is `Singularity.LocalUniformizationWildCorankOne p r`. The parts $\mathrm{Z}(r, s)$ and $\mathrm{N}(r, s)$ together are `Singularity.LocalUniformizationNotCompleteCell p r s`. The complete parts are in `Singularity.LocalUniformizationCompleteCase p`.

**Lemma 14.11.2 (the parts and their number).** Let $p$, $m$, $k$, $F$ and $\nu$ be as in Definition 14.11.1.

1. The valuation $\nu$ lies in exactly one part of its cell.
2. The part $\mathrm{Z}(1, m - 1)$ is empty.
3. $\mathrm{K2}_m(k)$ is local uniformization on the tame part and the wild part of the cell $(m - 1, 1)$. $\mathrm{K3}_m(k)$ is local uniformization on the parts $\mathrm{N}(r, m - r)$ for $1 \le r \le m - 2$ and $\mathrm{Z}(r, m - r)$ for $2 \le r \le m - 2$. For $m \ge 3$ these are $2m - 5$ parts in $m - 2$ cells.
4. Let $n \ge 4$. The cells $(r, m - r)$ with $s = m - r \ge 2$ and $4 \le m \le n$ are $(n - 2)(n - 1)/2 - 1$ cells. The parts of $\mathrm{K3}_m(k)$ for $4 \le m \le n$ are $(n - 3)(n - 1)$ parts.

Status: elementary, given Lemma 13.9.1 and Proposition 13.8.3. For $m = 4$, parts 1 to 3 are Lemma 13.9.3 and Proposition 13.11.5.

Lean: part 1 is `Singularity.General.trichotomy_of_inCell`, and part 2 is `Singularity.General.not_isPartZ_one`, in `Singularity/General/G4LayerI/Parts.lean` (tamnd/singularity-lean#1264, in Release 0.10.31 of singularity-lean). The statement of $\mathrm{K3}_m(k)$ in part 3 is `Singularity.General.kernelThreeInDim_iff_parts`, and `Singularity.General.kernelThreeInDim_iff_openParts` and `Singularity.General.card_openParts` (the $2m - 5$ parts) are in `Singularity/General/G4LayerI/PartCount.lean` (tamnd/singularity-lean#1272, in Release 0.10.31). The statement on $\mathrm{K2}_m(k)$ in part 3 has no Lean form as parts. Part 4 is `Singularity.General.card_cellsUpTo` and `Singularity.General.card_openPartsUpTo`, in the same file.

*Proof.* Since $\nu$ has rank one, $\Gamma \ne 0$, and $\Gamma$ is torsion free, so $r \ge 1$. Since $d = 0$ and $k$ is algebraically closed, $\kappa_\nu = k$ (Remark 13.1.6).

1. For $s = 0$ there is one part. Let $s = 1$, so $r = m - 1$. If $\Gamma$ is not finitely generated, then $e(\Gamma) \le r = m - 1$ by Lemma 13.9.1, part 1, so $\nu$ is in the tame part or in the wild part, and not in both. Let $s \ge 2$. By Lemma 13.9.1, part 2, $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$. If $(F, \nu)$ is in the complete case, then $\Gamma \cong \mathbb{Z}^r$ by Proposition 13.8.3, part 1. So the complete part and $\mathrm{N}(r, s)$ do not meet. The part $\mathrm{Z}(r, s)$ meets neither of them by its definition. Each valuation of the cell is complete, or not complete with $\Gamma \cong \mathbb{Z}^r$, or has a group that is not finitely generated. So $\nu$ lies in exactly one part.

2. Let $r = 1$ and $\Gamma \cong \mathbb{Z}$. Proposition 13.8.3, part 3, puts $(F, \nu)$ in the complete case. So no valuation lies in $\mathrm{Z}(1, m - 1)$.

3. A valuation of $\mathrm{K2}_m(k)$ has rank one, $\kappa_\nu = k$, $r = m - 1$ and a group that is not finitely generated (Definition 14.7.1, part 1). By part 1 these are the valuations of the tame part and of the wild part. A valuation of $\mathrm{K3}_m(k)$ has rank one, $\kappa_\nu = k$, $1 \le r \le m - 2$, and it is not in the complete case (Definition 14.7.1, part 2). By part 1 it lies in $\mathrm{N}(r, m - r)$ or in $\mathrm{Z}(r, m - r)$, and by part 2 it does not lie in $\mathrm{Z}(1, m - 1)$. Conversely, each valuation of these parts satisfies the hypotheses of $\mathrm{K3}_m(k)$: a valuation of $\mathrm{N}(r, s)$ is not in the complete case, by Proposition 13.8.3, part 1. The parts $\mathrm{N}$ are $m - 2$, one for each $r$ with $1 \le r \le m - 2$, and the parts $\mathrm{Z}$ are $m - 3$. This gives $2m - 5$.

4. Dimension $m$ has $m - 2$ cells with $s \ge 2$. So the number of cells is $\sum_{m = 4}^{n} (m - 2) = \sum_{j = 2}^{n - 2} j = (n - 2)(n - 1)/2 - 1$. The number of parts is $\sum_{m = 4}^{n} (2m - 5) = 3 + 5 + \dots + (2n - 5)$. This sum has $n - 3$ terms, and their mean is $(3 + 2n - 5)/2 = n - 1$. So it is $(n - 3)(n - 1)$. $\square$

**Lemma 14.11.3 (a new variable with a new value).** Let $k$ be a field, let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$. We take $\Gamma \subseteq \mathbb{R}$, and we write $\mathbb{Q}\Gamma$ for the $\mathbb{Q}$-linear span of $\Gamma$ in $\mathbb{R}$. Let $\beta \in \mathbb{R} \setminus \mathbb{Q}\Gamma$, and let $F' = F(w)$ with $w$ transcendental over $F$. Then there is a valuation $\nu'$ of $F'/k$ with $\nu'(\sum_i a_i w^i) = \min_i (\nu(a_i) + i\beta)$ for each nonzero polynomial $\sum_i a_i w^i \in F[w]$, and it has these properties.

1. $\nu'$ extends $\nu$, it has rank one, its value group is $\Gamma' = \Gamma \oplus \mathbb{Z}\beta$, and its residue field is $k$.
2. $\operatorname{trdeg}_k F' = m + 1$, the rational rank of $\Gamma'$ is $r + 1$, and $e(\Gamma') = e(\Gamma) + 1$. So if $\nu$ is in the cell $(r, s)$, then $\nu'$ is in the cell $(r + 1, s)$.
3. $\Gamma'$ is finitely generated if and only if $\Gamma$ is finitely generated.

Such a $\beta$ exists, because $\mathbb{Q}\Gamma$ is countable and $\mathbb{R}$ is not.

Status: elementary. This is the construction of Example 14.7.13, and its proof answers Section 14.7, Exercise 2.

Lean: this statement is not in Lean.

*Proof.* Let $f = \sum_i a_i w^i$ be a nonzero polynomial. If $a_i \ne 0$, $a_j \ne 0$ and $i \ne j$, then $\nu(a_i) + i\beta \ne \nu(a_j) + j\beta$, since otherwise $\beta = (\nu(a_i) - \nu(a_j))/(j - i) \in \mathbb{Q}\Gamma$. So the minimum is taken at exactly one index $i_f$. Let $g = \sum_j b_j w^j$ be another nonzero polynomial, with index $j_g$. The coefficient of $w^l$ in $fg$ is $c_l = \sum_{i + j = l} a_i b_j$, and $\nu(c_l) + l\beta \ge \min_{i + j = l} (\nu(a_i) + i\beta + \nu(b_j) + j\beta) \ge \nu'(f) + \nu'(g)$. For $l = i_f + j_g$, the term $a_{i_f} b_{j_g}$ has the value $\nu'(f) + \nu'(g) - l\beta$, and each other term of $c_l$ has a strictly larger value, because $i \ne i_f$ or $j \ne j_g$. So $\nu'(fg) = \nu'(f) + \nu'(g)$. The inequality $\nu'(f + g) \ge \min(\nu'(f), \nu'(g))$ holds term by term. So $\nu'$ extends to a valuation of $F'$ by $\nu'(f/g) = \nu'(f) - \nu'(g)$. This is the monomial valuation of Volume 3, Lemma 1.6.1, over the valued field $F$, as in Example 13.9.11. It is trivial on $k$.

1. On $F$ the valuation $\nu'$ is $\nu$. Its values are $\nu(a) + i\beta$ with $a \in F^\times$ and $i \in \mathbb{Z}$, so $\Gamma' = \Gamma + \mathbb{Z}\beta \subseteq \mathbb{R}$. The sum is direct, since $\beta \notin \mathbb{Q}\Gamma$. The group $\Gamma'$ is a nonzero subgroup of $\mathbb{R}$, so it has rank one, and so has $\nu'$. Let $f/g$ be a unit of $\nu'$, so $\nu'(f) = \nu'(g)$. Then $\nu(a_{i_f}) + i_f\beta = \nu(b_{j_g}) + j_g\beta$, so $i_f = j_g$ and $\nu(a_{i_f}) = \nu(b_{j_g})$. Write $f = a_{i_f} w^{i_f}(1 + u)$ and $g = b_{j_g} w^{j_g}(1 + v)$ with $\nu'(u) > 0$ and $\nu'(v) > 0$. Then the residue of $f/g$ is the residue of $a_{i_f}/b_{j_g}$, which lies in $\kappa_\nu = k$. So the residue field of $\nu'$ is $k$.

2. $F'$ is finitely generated over $k$, and $w$ is transcendental over $F$, so $\operatorname{trdeg}_k F' = m + 1$. Since $\Gamma' = \Gamma \oplus \mathbb{Z}\beta$, the rational rank is $r + 1$, and $\Gamma'/p\Gamma' \cong \Gamma/p\Gamma \oplus \mathbb{Z}/p\mathbb{Z}$, so $e(\Gamma') = e(\Gamma) + 1$. The residue field is $k$, so $d = 0$ for $\nu'$, and $s' = (m + 1) - (r + 1) = s$.

3. $\Gamma$ is a subgroup of $\Gamma'$, and a subgroup of a finitely generated abelian group is finitely generated. Conversely, if $\Gamma$ is finitely generated, then so is $\Gamma \oplus \mathbb{Z}\beta$. $\square$

**Proposition 14.11.4 (the parts without a finitely generated group are not empty).** Let $p$ be a prime and let $k$ be an algebraic closure of $\mathbb{F}_p$. For each $r \ge 1$ and $s \ge 1$ there are a function field $F/k$ of transcendence degree $r + s$ and a valuation $\nu$ of $F/k$ of rank one, with $\kappa_\nu = k$ and rational rank $r$, such that $\Gamma$ is not finitely generated. So for each $m \ge 3$ and each $1 \le r \le m - 2$ the part $\mathrm{N}(r, m - r)$ over $k$ is not empty, and $\mathrm{K3}_m(p)$ is not a statement on an empty class. For each $m \ge 2$, the valuations of $\mathrm{K2}_m(k)$ form a class that is not empty.

Status: elementary, given Example 3.46.17. Example 13.10.9 is the case $r = 1$, $s = 3$, and Example 14.7.13 is a case with $s = 1$.

Lean: this statement is not in Lean.

*Proof.* First let $r = 1$. Let $\ell \ne p$ be a prime, let $H = k((u^\mathbb{Q}))$ with the valuation given by the least exponent, and let $y = \sum_{i \ge 1} u^{1 - \ell^{-i}}$ and $E = k(u, y)$, as in Example 13.10.9. By Example 3.46.17, $y$ is transcendental over $k(u)$, and $\nu(E^\times) = \mathbb{Z}[1/\ell]$. The field $k$ is countable, so the algebraic closure in $H$ of a field that is generated over $k$ by finitely many elements is countable. The ring $k[[u]] \subseteq H$ is not countable. So we can choose $\varphi_1, \dots, \varphi_{s - 1} \in k[[u]]$ such that each $\varphi_j$ is transcendental over $E(\varphi_1, \dots, \varphi_{j - 1})$. Let $F = E(\varphi_1, \dots, \varphi_{s - 1})$ with the restriction of the valuation of $H$. Then $\operatorname{trdeg}_k F = 2 + (s - 1) = 1 + s$. The value group satisfies $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, so $r = 1$, the rank is one, and $\Gamma$ is not finitely generated, because it contains $\mathbb{Z}[1/\ell]$. The residue field lies between $k$ and the residue field $k$ of $H$, so it is $k$.

Now let $r \ge 2$. Apply Lemma 14.11.3 $r - 1$ times to the valued field of the first step. Each step adds 1 to the transcendence degree and to the rational rank, keeps the residue field $k$, and keeps a group that is not finitely generated. The result has transcendence degree $r + s$ and rational rank $r$.

For $s \ge 2$ the valuation lies in $\mathrm{N}(r, s)$ with $m = r + s$, by Definition 14.11.1. For $s = 1$ it lies in $\mathrm{K2}_{r + 1}(k)$ by Lemma 14.11.2, part 3. $\square$

The parts $\mathrm{Z}(r, s)$ are different. For $r \ge 2$ and $s \ge 2$ this text knows no valuation in $\mathrm{Z}(r, s)$, and it has no test that decides whether a field with $\Gamma \cong \mathbb{Z}^r$ is in the complete case (Proposition 13.11.5 and the paragraph after it, Remark 8.1.6).

### The cell (m - 1, 1) in each dimension

**Proposition 14.11.5 (Targets T1, T2 and T3 give the cell $(m - 1, 1)$).** Let $p$ be a prime, let $m \ge 2$, and let $k$ be an algebraically closed field of characteristic $p$.

1. Theorem 4.1.1 with $n = m$ gives local uniformization on the finitely generated part of the cell $(m - 1, 1)$.
2. Theorem 5.1.1 with $m - 1$ in place of $m$ gives local uniformization on the tame part.
3. Theorem 7.14.1, part 1, with $m - 1$ in place of $m$, gives local uniformization on the wild part.

So Theorems 5.1.1 and 7.14.1 give $\mathrm{K2}_m(p)$, and together with Theorem 4.1.1 they give $\mathrm{LU}^{\mathrm{ac}}_{\mathrm{cell}}(p, m - 1, 1)$.

Status: elementary, given Theorems 4.1.1, 5.1.1 and 7.14.1. On paper, Theorem 4.1.1 is a result of this project with cited input that no outside expert has read. Theorem 5.1.1 is a claim of this project with a written proof that no outside expert has read. Theorem 7.14.1 is a result of this project with a complete written proof, and no outside expert has read it. Under the policy of Theorem 13.9.7 they do not yet close $\mathrm{K2}_m(p)$. So on paper $\mathrm{K2}_m(p)$ stays open for each $m \ge 4$, and this proposition reduces it to Theorems 5.1.1 and 7.14.1. The three theorems are stated for each rational rank, and their written proofs take the rank as a parameter. For $m = 4$ the proposition is Proposition 14.4.17 together with Theorem 13.9.7 and Theorem 7.14.1. We did not read the three proofs again for this section.

Lean: $\mathrm{K2}_m(p)$ is `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds p (m - 1) hp`, and the whole cell over the algebraically closed fields is `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_defectOne_holds p (m - 1) hp`, with `hp : p.Prime`. Both are proved, for each prime $p$ and each rank (tamnd/singularity-lean#1094). The three parts are `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p (m - 1)`, `Singularity.T2Proof.localUniformizationTameCorankOne_holds p (m - 1)` and `Singularity.T3Main.localUniformizationWildCorankOne_holds p (m - 1)`. No reader outside the project has checked these Lean proofs. We did not run Lean for this section.

*Proof.* Let $F/k$ be a function field of transcendence degree $m$, and let $\nu$ be in the cell $(m - 1, 1)$. Then $\nu$ has rank one, it is trivial on $k$, $\kappa_\nu = k$ (Remark 13.1.6), and the rational rank of $\Gamma$ is $m - 1 \ge 1$. So $\operatorname{trdeg}_k F = (m - 1) + 1$, and $(F, \nu)$ satisfies the hypotheses of Theorem 5.1.1 and the Setting of Definition 7.1.1, each with $m - 1$ in place of $m$, apart from the condition on $\Gamma/p\Gamma$.

1. If $\Gamma$ is finitely generated, then $\Gamma \cong \mathbb{Z}^{m - 1}$ by Lemma 13.9.1, part 2. This is the hypothesis of Theorem 4.1.1 with $n = m$.

2. If $\nu$ is in the tame part, then $\dim_{\mathbb{F}_p} \Gamma/p\Gamma = m - 1$, and Theorem 5.1.1 with $m - 1$ in place of $m$ applies.

3. If $\nu$ is in the wild part, then $\dim_{\mathbb{F}_p} \Gamma/p\Gamma < m - 1$. In the notation of Definition 7.1.1 with the rational rank $m - 1$, this is $s < m - 1$. So Theorem 7.14.1, part 1, with $m - 1$ in place of $m$ applies.

By Lemma 14.11.2, parts 1 and 3, the tame part and the wild part are the valuations of $\mathrm{K2}_m(k)$, and the three parts are the whole cell. This holds for each algebraically closed field $k$ of characteristic $p$. $\square$

**Remark 14.11.6 (the table of dimension $m$).** Let $m \ge 4$. The table gives the state of each part of each cell of dimension $m$ over an algebraically closed field $k$ of characteristic $p$. "Claim" means a written proof of this project that no outside expert has read and that this text does not count as proved (Theorem 13.9.7). "Proved, no outside reading" means a result of this project with a complete written proof that no outside expert has read. Under the policy of Theorem 13.9.7 it does not yet close a kernel.

| Cell | Part | On paper | In Lean |
|---|---|---|---|
| $(m, 0)$ | the cell | cited: [KK05, Theorem 1.1], [Cut20, Theorem 1.1] (Theorem 13.7.8) | proved: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds p m` |
| $(m - 1, 1)$ | finitely generated | Target T1, Theorem 4.1.1: a result of this project, no outside reading | proved: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p (m - 1)` |
| $(m - 1, 1)$ | tame | Target T2, Theorem 5.1.1: a claim | proved: `Singularity.T2Proof.localUniformizationTameCorankOne_holds p (m - 1)` |
| $(m - 1, 1)$ | wild | Target T3, Theorem 7.14.1, part 1: proved, no outside reading | proved: `Singularity.T3Main.localUniformizationWildCorankOne_holds p (m - 1)` |
| $(r, m - r)$, $1 \le r \le m - 2$ | complete | cited: [KK09, Theorem 1.5] (Theorem 13.8.2) | cited: the statement `Singularity.LocalUniformizationCompleteCase p`, not proved |
| $(r, m - r)$, $2 \le r \le m - 2$ | $\mathrm{Z}(r, m - r)$ | open, part of $\mathrm{K3}_m$ | open: `Singularity.LocalUniformizationNotCompleteCell p r (m - r)` |
| $(r, m - r)$, $1 \le r \le m - 2$ | $\mathrm{N}(r, m - r)$ | open, part of $\mathrm{K3}_m$ | open: the same statement |

For $m = 4, 5, 6$ the cells with $s \ge 2$ and the open parts are these.

| $m$ | Cells with $s \ge 2$ | Parts of $\mathrm{K3}_m$ | Number |
|---|---|---|---|
| 4 | $(2, 2)$, $(1, 3)$ | $\mathrm{N}(2, 2)$, $\mathrm{Z}(2, 2)$, $\mathrm{N}(1, 3)$ | 3 |
| 5 | $(3, 2)$, $(2, 3)$, $(1, 4)$ | $\mathrm{N}(3, 2)$, $\mathrm{Z}(3, 2)$, $\mathrm{N}(2, 3)$, $\mathrm{Z}(2, 3)$, $\mathrm{N}(1, 4)$ | 5 |
| 6 | $(4, 2)$, $(3, 3)$, $(2, 4)$, $(1, 5)$ | $\mathrm{N}(4, 2)$, $\mathrm{Z}(4, 2)$, $\mathrm{N}(3, 3)$, $\mathrm{Z}(3, 3)$, $\mathrm{N}(2, 4)$, $\mathrm{Z}(2, 4)$, $\mathrm{N}(1, 5)$ | 7 |

So in each dimension $m \ge 4$ the cells $(m, 0)$ and $(m - 1, 1)$ are covered: by cited results and Target T1 on paper, with Target T2 as a claim and Target T3 proved with no outside reading, and in Lean with no open input. In each cell with $s \ge 2$ only the complete part is covered, and it is cited.

Status: a summary of Lemma 14.11.2, Proposition 14.11.5 and Proposition 14.7.3 with their status. It adds no claim.

Lean: this table is not in Lean as one statement. The statement for the cell $(m, 0)$ over the algebraically closed fields has no hypothesis. Its proof follows Theorem 13.7.5.

### The targets in the cells with s at least 2

**Proposition 14.11.7 (what Targets T4, T5, T7 and T9 give in dimension $n$).** Let $p$ be a prime, let $n \ge 4$, and let $k$ be an algebraically closed field of characteristic $p$.

1. Target T4. Let $(F, x, t_1)$ be in the setting of Target T4 (Definition 8.1.1), with $x = (x_1, \dots, x_r)$ and $\operatorname{trdeg}_k F = n$, so that $s = n - r \ge 1$ there. Then $\nu$ is in the cell $(r, n - r)$ with $\Gamma \cong \mathbb{Z}^r$, and it has local uniformization (Theorem 8.1.2). If $r \le n - 2$, then $\nu$ is in the complete part or in $\mathrm{Z}(r, n - r)$, and not in $\mathrm{N}(r, n - r)$.
2. Target T5. The data of Target T5 (Definition 9.1.1) with $m = n - 2$ give fields $F = k(x, t_1, t_2)$ of transcendence degree $n$ in the cell $(n - 2, 2)$ with $\Gamma \cong \mathbb{Z}^{n - 2}$. They are in the complete part or in $\mathrm{Z}(n - 2, 2)$. No other cell of dimension $n$ with $s \ge 2$ contains data of Target T5.
3. Target T7. Let $c$ be the cell 5 of Definition 11.1.4 for this $n$. Then T7$^{\mathrm{rc}}$ holds in $c$ if and only if each valuation of the cells $(r, n - r)$ with $1 \le r \le n - 2$ of each function field of transcendence degree $n$ over $k$ has local uniformization. Given [KK09, Theorem 1.5], this holds if and only if $\mathrm{K3}_n(k)$ holds. If it holds, then T7 holds in $c$.
4. Target T9. Theorem 10.1.1 has no hypothesis on the transcendence degree or on $\Gamma$. It lifts the property M along one step $E \subseteq E(t)$ of transcendental type. It gives local uniformization in no cell by itself.

Status: parts 1 and 2 are elementary, given Theorem 8.1.2 and Lemma 9.1.2. Part 3 is a consequence of Theorem 11.1.8 and [KK09, Theorem 1.5]. Part 4 restates Theorem 10.1.1. The targets keep their status: Target T4 is a result of this project with no outside reading; T5-R is open in cell 4 of Chapter 9, and T5-HR is open; T7 in the cell 5 is open for each $n \ge 4$; Target T9 is a result of this project.

Lean: part 1 is `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds p`, proved for each $m \ge 1$ and $s \ge 1$. For part 2, the data are `Singularity.T5Data`, and T5-R in the case of transcendental type is `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds p`, proved. The other parts of Target T5 are not proved in Lean. For part 3, T7 and T7$^{\mathrm{rc}}$ in the cell 5 are `Singularity.LocalUniformizationPthRootStepCellFive p n` and `Singularity.RegularCenterPthRootStepCellFive p n`, open, and `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive` gives local uniformization on the class $\mathcal{C}(n, k)$ for $n \ge 4$ from T7$^{\mathrm{rc}}$ in the cell 5 and the theorem of Temkin. The equivalence with $\mathrm{K3}_n(k)$ is not in Lean. Part 4 is `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` and `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds`, proved.

*Proof.* 1. By Theorem 8.1.2, part 1, $\Gamma_F = \Gamma = w(\mathbb{Z}^r) \cong \mathbb{Z}^r$, and the residue field of $F$ is $k$, so $d = 0$. The valuation has rank one by Definition 8.1.1, part 1. So $\nu$ is in the cell $(r, n - r)$, and Theorem 8.1.2 gives local uniformization. For $r \le n - 2$, the group is finitely generated, so Lemma 14.11.2, part 1, puts $\nu$ in the complete part or in $\mathrm{Z}(r, n - r)$.

2. By Lemma 9.1.2, parts 2 and 3, $F$ has rank one, the residue field $k$, the value group $\Gamma \cong \mathbb{Z}^{n - 2}$, $\operatorname{trdeg}_k F = (n - 2) + 2$, and transcendence defect 2. So $F$ is in the cell $(n - 2, 2)$, and Lemma 14.11.2, part 1, gives the rest. The transcendence defect of the data is always 2, so no other cell with $s \ge 2$ contains data of Target T5.

3. A pair of $\mathcal{C}(n, k)$ has rank one and residue field $k$, so $d = 0$ and $r \ge 1$. It lies in the cell 5 if and only if $s = n - r \ge 2$, that is, if it lies in a cell $(r, n - r)$ with $1 \le r \le n - 2$. Theorem 11.1.8, part 3, gives the first claim, and the last claim. By Lemma 14.11.2, parts 1 and 3, the valuations of these cells are those of the complete parts and those of $\mathrm{K3}_n(k)$. The complete parts have local uniformization by [KK09, Theorem 1.5] (Proposition 14.7.3, part 3). This gives the second claim.

4. This is the statement of Theorem 10.1.1. Its conclusion is the property M of the field $E(t)$, given the property M of $E$. $\square$

So no target of this volume names a valuation of $\mathrm{K3}_n(k)$ for any $n \ge 4$. Targets T4 and T5 assume $\Gamma \cong \mathbb{Z}^r$, so they do not reach the parts $\mathrm{N}$, and we do not know whether their fields with a finite distance lie in a part $\mathrm{Z}$ (Remark 8.1.6 for $n = 4$; its argument does not use $n = 4$). Target T7 in the cell 5 is a restatement of $\mathrm{K3}_n$, not a reduction of it. Target T9 is one step, and Remark 13.11.6 names the step of algebraic type as the obstacle.

**Remark 14.11.8 (what is uniform in $n$ and what is specific to $n = 4$).**

1. Uniform in $n$. Target T1 (Theorem 4.1.1, for each $n$), Target T2 (Theorem 5.1.1, for each $m \ge 1$) and Target T3 (Theorem 7.14.1, for each $m \ge 1$), and so the cell $(m - 1, 1)$ for each $m$ (Proposition 14.11.5). Target T4 (Theorem 8.1.2, for each $m \ge 1$ and $s \ge 1$). Target T7 (Definitions 11.1.2 to 11.1.4 and Theorem 11.1.8, for each $n \ge 1$). Target T9 (Theorem 10.1.1, with no dimension). The cited input in each dimension: [KK05], [Cut20], [KK09, Theorem 1.5] and the reduction to rank one (C5). The reduction to the cells over one field (Theorem 14.3.6) and the assembly (Theorem 14.7.5). The Lean statements of the cells, `Singularity.LocalUniformizationCellAlgClosed p r s`, and the step `Singularity.localUniformizationAlgClosedInDim_of_cells` for one $m$. The Lean form of Theorem 14.11.10, `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, for each $n$.
2. Uniform in the rational rank, fixed in $s$. Target T5 has $s = 2$ (Lemma 9.1.2, part 3). In dimension $n$ it speaks only to the cell $(n - 2, 2)$.
3. Specific to $n = 4$. Target T6, the table of the four cells of dimension 4 (Chapter 13, Lean `Singularity.T6CellTableFour`). Target T8 and the route of Chapter 12 through $\mathrm{Fund}_4$ (Remark 14.11.9). Proposition 14.5.18, the reduced form of $\mathrm{G}(p)$. In dimension 4 the lower levels $\mathrm{LU}(p, j)$, $j \le 3$, are cited ((C1) and (C2)); in dimension $n \ge 5$ the lower levels $4 \le j < n$ are open. The Lean structures `Singularity.T0Statements.T0KernelsFour` and `Singularity.T0GroundField.T0KernelsFourSharp`, the statement `Singularity.LocalUniformizationOfAlgClosedFour`, and the theorem `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` are for $n = 4$ only.

Status: a summary of the statements cited in it. It adds no claim.

Lean: this statement is not in Lean.

### The ground field and patching in dimension n

**Remark 14.11.9 ($\mathrm{G}_m$ and $\mathrm{Patch}(p, n)$ in dimension $n$).** The ground field.

1. $\mathrm{G}_n(p)$ is defined for each $n$ (Definition 14.5.2). Proposition 14.5.4 holds for each $n$: $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{G}_n(p)$ hold, and $\mathrm{G}_n(p)$ holds for $n \le 3$. In Lean, part 1 is `Singularity.T0GroundField.localUniformizationInDim_iff_algClosed_and_ground` for each $n$, and $\mathrm{G}_n(p)$ is the implication `Singularity.LocalUniformizationAlgClosedInDim p n → Singularity.LocalUniformizationInDim p n` in it. There is no named Lean statement of $\mathrm{G}_n(p)$ for $n \ne 4$.
2. Corollary 14.5.10, Proposition 14.5.12, Definition 14.5.13, Propositions 14.5.14 and 14.5.16 and Corollary 14.5.23 are stated in the Setting of Section 14.5, for each $n$. In Lean, Corollary 14.5.23 is `Singularity.T0GroundField.localUniformizationCell_of_algClosedInDim_of_ground`, for each $n$.
3. The open part in dimension $m$ is the descent $\mathrm{D}^{\mathrm{c}}_m(p)$, which gives $\mathrm{G}_m(p)$ by Proposition 14.5.14. The four obstacles of Remark 14.5.17 (unstable models, inseparable constants, the perfect case, and a general descent) do not use the number 4. We know no proof of $\mathrm{D}^{\mathrm{c}}_m(p)$ or of $\mathrm{G}_m(p)$ for any $m \ge 4$.
4. Specific to $n = 4$: Proposition 14.5.18 is stated and proved for $n = 4$ only. Remark 14.7.8, part 3, describes its analogue in dimension $m$, but this text does not state the analogue as a proposition.

Patching.

5. $\mathrm{E}_n(k)$ and $\mathrm{Patch}^1_n(k)$ are defined for each $n$ (Definition 12.4.1). Theorem 12.4.3 ($\mathrm{E}_n(k)$ gives a regular modification), Theorem 12.4.4 and Corollary 12.4.5 hold for each $n$. They use compactness (Theorem 12.3.9), which has no dimension. In Lean, `Singularity.T8Bookkeeping.exists_isRegularModel_of_twoModels` holds in each dimension. The other Lean forms of Section 12.4 are for $n = 4$.
6. $\mathrm{Fund}_n(k)$ is defined for each $n$ (Definition 12.6.1), and Lean states it as `Singularity.FundamentalTheoremInDim p n`. $\mathrm{Fund}_3$ holds over each algebraically closed field (Corollary 12.6.7). Proposition 12.7.18 gives $\mathrm{Fund}_n(N_0)$ for each finite set $N_0$ of divisorial valuations, for each $n$.
7. Specific to $n = 4$: Proposition 12.1.7 ($\mathrm{Fund}_4$ gives Target T8 over an algebraically closed field), the kernels K1, K2 and K4 of Chapter 12 (Conjectures 12.1.9 to 12.1.11), Theorem 3.29.11 (which reduces K1 of Chapter 12 to $\mathrm{Emb}_3^{\rm bd,iso}$), and Remark 14.2.8. The kernel K2 of Chapter 12 is the condition (A$^{\rm w}$). It is not $\mathrm{K2}_4$. For $n \ge 5$ this text has no analogue of Proposition 12.1.7 and no named kernels of patching.
8. $\mathrm{Patch}(p, n)$ is open for each $n \ge 4$ and each prime $p$. By Remark 13.11.12, no proof by patching is known for $n \ge 4$ in any characteristic. Theorem 14.7.5 asks for patching in the top dimension only (Remark 14.7.10).

Status: a summary of the statements cited in it, with their status. It adds no claim.

Lean: this statement is not in Lean as one statement.

### The reduced list in dimension n

**Theorem 14.11.10 ($\mathrm{Res}(p, n)$ from the reduced list).** Let $p$ be a prime and let $n \ge 4$. Assume these statements.

1. For each $m$ with $4 \le m \le n$: $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$.
2. $\mathrm{Patch}(p, n)$.

Then $\mathrm{Res}(p, n)$ holds. Without part 2 of the hypotheses, Layer I in dimension $n$ holds. Conversely, $\mathrm{Res}(p, n)$ implies each statement of parts 1 and 2.

Status: a result of this project with cited input. It uses Theorem 14.7.5 and Proposition 14.11.5, so the cited input (C1) to (C5) for each $m \le n$, the results (R1) to (R3), and Theorems 5.1.1 and 7.14.1. Theorem 5.1.1 is a claim, and Theorem 7.14.1 is a result of this project with a complete written proof. No outside expert has read either proof, and under the policy of Theorem 13.9.7 they do not yet close $\mathrm{K2}_m(p)$. So on paper the theorem is proved relative to these two theorems. Without them, the list of Theorem 14.7.5 stays the list on paper. The hypotheses are open for each prime $p$ and each $n \ge 4$. So the theorem does not prove $\mathrm{Res}(p, n)$ for any $n \ge 4$. For $n = 4$ it is Theorem 14.1.9 with the wild part of (K2) supplied by Theorem 7.14.1.

Lean: `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, proved for each prime $p$ and each $n$ (tamnd/singularity-lean#1113, first in Release 0.10.5 of singularity-lean). Its hypotheses are `hp : p.Prime` and the structure `Singularity.T0OpenInDim.T0OpenKernelsInDim p n`. The structure has five fields. The fields `two` and `three` are $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$, that is, (C1) and (C2), cited. The field `cell` is `Singularity.LocalUniformizationCellAlgClosed p r s` for each $m$ with $4 \le m \le n$ and each $r, s$ with $r + s = m$, $r \ge 1$ and $s \ge 2$. It is $\mathrm{K3}_m(p)$ together with the complete case (C4) in these cells. The field `ground` is $\mathrm{G}_m(p)$ for each $m$ with $4 \le m \le n$, as the implication of Remark 14.11.9, item 1. The field `patch` is $\mathrm{Patch}(p, n)$, that is, `Singularity.T0Statements.PatchInDim p n`. So the Lean hypotheses are parts 1 and 2 of the theorem, with two differences. First, (C1), (C2) and (C4) are fields of the structure, where on paper they are cited input. Second, the field `cell` does not separate the complete case from $\mathrm{K3}_m(p)$. The cells $(r, 0)$ and $(r, 1)$ are not hypotheses. Lean proves them over the algebraically closed fields for each $r$ (`Singularity.T0OpenInDim.localUniformizationCellAlgClosed_of_le_one`), so in Lean $\mathrm{K2}_m(p)$ comes from the Lean proofs of Targets T1, T2 and T3, and not from Theorems 5.1.1 and 7.14.1. The reduction to rank one (C5) is proved in Lean (`Singularity.T6RankReduction.rankOneReductionInDim_holds`). The proof goes through `Singularity.T0Assembly.resolutionInDim_of_kernels`, and `Singularity.T0OpenInDim.t0OpenKernelsInDim_iff` proves that, for a prime $p$, the structure holds if and only if `Singularity.T0Statements.T0KernelsInDim p n` holds. The converse part of the theorem, from $\mathrm{Res}(p, n)$ to the list, is not in Lean. For $n = 4$ there is also `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels`, proved, for all primes at the same time. Its hypotheses are (C1) and (C2), cited, the cells $(2, 2)$ and $(1, 3)$ over the algebraically closed fields, which are $\mathrm{K3}_4$ together with the complete case, $\mathrm{G}(p)$ and $\mathrm{P}(p)$. Some fields of the structure are open, so no Lean theorem here proves $\mathrm{Res}(p, n)$ for any $n \ge 4$.

*Proof.* Let $4 \le m \le n$. By Proposition 14.11.5, Theorems 5.1.1 and 7.14.1 give $\mathrm{K2}_m(p)$. So the hypotheses of Theorem 14.7.5 hold: $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$ for each $m$ with $4 \le m \le n$, and $\mathrm{Patch}(p, n)$. Theorem 14.7.5 gives $\mathrm{Res}(p, n)$, and without $\mathrm{Patch}(p, n)$ it gives Layer I in dimension $n$. The converse is Proposition 14.7.6. $\square$

**Example 14.11.11 (the reduced list for $n = 4$, $5$ and $6$).** The reduced list of Theorem 14.11.10 has $2(n - 3) + 1 = 2n - 5$ statements. The list of Remark 14.7.9 has $3(n - 3) + 1$ statements. The difference is the $n - 3$ statements $\mathrm{K2}_m(p)$. The last two columns count the cells with $s \ge 2$ and the parts of the kernels $\mathrm{K3}_m$ in dimensions 4 to $n$ (Lemma 14.11.2, part 4).

| $n$ | The reduced list | Number | List of Remark 14.7.9 | Cells with $s \ge 2$ | Parts of $\mathrm{K3}_4, \dots, \mathrm{K3}_n$ |
|---|---|---|---|---|---|
| 4 | $\mathrm{K3}_4$, $\mathrm{G}_4$, $\mathrm{Patch}(p, 4)$ | 3 | 4 | 2 | 3 |
| 5 | $\mathrm{K3}_4$, $\mathrm{K3}_5$, $\mathrm{G}_4$, $\mathrm{G}_5$, $\mathrm{Patch}(p, 5)$ | 5 | 7 | 5 | 8 |
| 6 | $\mathrm{K3}_4$, $\mathrm{K3}_5$, $\mathrm{K3}_6$, $\mathrm{G}_4$, $\mathrm{G}_5$, $\mathrm{G}_6$, $\mathrm{Patch}(p, 6)$ | 7 | 10 | 9 | 15 |
| $n$ | $\mathrm{K3}_m$, $\mathrm{G}_m$ for $4 \le m \le n$, $\mathrm{Patch}(p, n)$ | $2n - 5$ | $3n - 8$ | $(n - 2)(n - 1)/2 - 1$ | $(n - 3)(n - 1)$ |

For $n = 4$ the reduced list is (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$ of Section 14.1. Each statement of each row is open.

Status: elementary.

Lean: this example is not in Lean.

### Why dimension 5 and higher is harder

**Remark 14.11.12 (why $n \ge 5$ is harder).** This remark compares the lists and the methods. It does not prove that a statement of dimension $n + 1$ implies a statement of dimension $n$, or the converse. Lemma 14.11.3 moves a valuation from dimension $m$ to dimension $m + 1$, but it does not move local uniformization in either direction.

1. The lower levels are open. For $n = 4$ the induction uses $\mathrm{LU}(p, j)$ for $j \le 3$ only, and this is cited (Proposition 14.3.5). For $n \ge 5$, the step $m = 5$ uses $\mathrm{LU}(p, 4)$ over each field of characteristic $p$, through arrows (a) and (b), over fields that are not perfect (Remark 14.7.8, parts 1 and 2). $\mathrm{LU}(p, 4)$ is open. So in the route of Theorem 14.7.5 the step $m = 5$ needs the whole list of dimension 4, and it needs $\mathrm{G}_4(p)$ even for $\mathrm{LU}^{\mathrm{ac}}(p, 5)$.
2. More immediate levels. Let $\nu$ be in $\mathrm{Z}(r, s)$, and let $x_1, \dots, x_r \in F$ have values that are a basis of $\Gamma$. On $k(x)$ the valuation is monomial, with the value group $\Gamma$ and the residue field $k$. So $F/k(x)$ is immediate, of transcendence degree $s$, and $F$ is algebraic over a tower $k(x) \subseteq k(x, t_1) \subseteq \dots \subseteq k(x, t_1, \dots, t_s)$ of $s$ immediate steps. Target T4 treats the fields that are dense over the first level, Target T5 treats two levels, and Target T9 treats one step of transcendental type. This volume has no target with three or more levels. In dimension 4 the only cell with $s \ge 3$ is $(1, 3)$, and $\mathrm{Z}(1, 3)$ is empty (Lemma 14.11.2, part 2). So in dimension 4 each part $\mathrm{Z}$ has $s = 2$, the shape of Target T5. In dimension 5, $\mathrm{Z}(2, 3)$ has $s = 3$. It is the first part $\mathrm{Z}$ with three levels that this text cannot rule out. In dimension $n$ the parts $\mathrm{Z}(r, n - r)$ with $s \ge 3$ are $n - 4$.
3. More parts with a group that is not finitely generated. Each cell with $s \ge 2$ has a part $\mathrm{N}$, and it is not empty (Proposition 14.11.4). Dimension $m$ has $m - 2$ of them. In the cell $(m - 1, 1)$, Targets T2 and T3 handle such groups with the invariant $e(\Gamma)$. For $s \ge 2$ this volume has no target for them. Methods 2 to 4 of Remark 13.11.6 start from a basis of $\Gamma$, and the complete case forces $\Gamma \cong \mathbb{Z}^r$. This holds in each dimension.
4. Patching. For $n = 4$, Chapter 12 gives a route with named kernels: $\mathrm{Fund}_4$, and K1, K2 and K4 of Chapter 12 (Remark 14.11.9, item 7). For $n \ge 5$ this text has no such route. The analogue of Theorem 3.29.11 would ask for an embedded resolution with a boundary in dimension $n - 1 \ge 4$, and even $\mathrm{Res}(p, 4)$ is open. Temkin writes that "it is unknown if one can reduce global desingularization to local uniformization in higher dimensions" [Tem13, Section 1.2] (Remark 13.11.12, item 4).
5. The ground field. $\mathrm{G}_m(p)$ is open for each $m \ge 4$, and its obstacles do not depend on $m$ (Remark 14.11.9, item 3). But dimension $n$ needs $n - 3$ of them.

What does not get harder: Targets T1, T2, T3, T4 and T9, the cited input, the results of Section 14.5, and the bookkeeping of Section 12.4 hold in each dimension. The reduced list grows by two statements for each new dimension.

Status: a comparison of the lists of this section with the methods of Remark 13.11.6 and Remark 13.11.12. It adds no claim beyond Lemma 14.11.2 and Proposition 14.11.4.

Lean: this statement is not in Lean.

### Examples in dimension 5

**Example 14.11.13 (dimension 5, the wild part of the cell $(4, 1)$).** Let $k$ be an algebraically closed field of characteristic $p$. Let $\alpha = 2^{1/4} \in \mathbb{R}$. The polynomial $X^4 - 2$ is irreducible over $\mathbb{Q}$ by the criterion of Eisenstein at 2, so $1, \alpha, \alpha^2, \alpha^3$ are linearly independent over $\mathbb{Q}$. Apply Corollary 6.10.17 with $m = 4$ and $\gamma_i = \alpha^{i - 1}$ for $i = 2, 3, 4$. It gives a field $F = k(x_1, x_2, x_3, x_4, t)$ in the Setting of Definition 7.1.1 with the rational rank 4, so $\operatorname{trdeg}_k F = 5$, with
$$\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\alpha \oplus \mathbb{Z}\alpha^2 \oplus \mathbb{Z}\alpha^3 \subseteq \mathbb{R}.$$
The valuation has rank one and residue field $k$, so it is in the cell $(4, 1)$. The group contains $\mathbb{Z}[1/p]$, so it is not finitely generated. Since $p$ is invertible in $\mathbb{Z}[1/p]$, $\mathbb{Z}[1/p]/p\mathbb{Z}[1/p] = 0$, and $e(\Gamma) = 3 < 4$. So $\nu$ is in the wild part, and it is a valuation of $\mathrm{K2}_5(k)$. Theorem 7.14.1, part 1, with $m = 4$ gives local uniformization for it. Here there is also a direct argument. Corollary 6.10.17 gives $\operatorname{trdeg}_k F = 5$, so $x_1, \dots, x_4, t$ are algebraically independent, and $F$ is a rational function field. So HR($F$) holds with $k(x, t) = F$ (Remark 7.1.4, part 4), and Theorem 7.1.3, part 3, gives M($F$) and local uniformization, as in Example 13.9.12 for $m = 3$. In Lean the valuation is covered by `Singularity.T3Main.localUniformizationWildCorankOne_holds p 4`.

Status: elementary, given Corollary 6.10.17, a claim with a written proof, and Theorem 7.1.3, part 3.

Lean: this example is not in Lean.

**Example 14.11.14 (dimension 5, the part $\mathrm{N}(1, 4)$).** Let $k$ be an algebraic closure of $\mathbb{F}_p$, and take $r = 1$ and $s = 4$ in the proof of Proposition 14.11.4. With $\ell \ne p$ a prime, $y = \sum_{i \ge 1} u^{1 - \ell^{-i}}$ and $E = k(u, y) \subseteq k((u^\mathbb{Q}))$, choose $\varphi_1, \varphi_2, \varphi_3 \in k[[u]]$ with each $\varphi_j$ transcendental over $E(\varphi_1, \dots, \varphi_{j - 1})$, and let $F = k(u, y, \varphi_1, \varphi_2, \varphi_3)$. Then $\operatorname{trdeg}_k F = 5$, $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, the rank is one and $\kappa_\nu = k$. So $\nu$ is in $\mathrm{N}(1, 4)$, and it is a valuation of $\mathrm{K3}_5(k)$. This is Example 13.10.9 with one more power series. No proved result of this text gives local uniformization for it. Targets T1, T2 and T3 need $s = 1$. The complete case does not apply, by Proposition 13.8.3, part 1. Targets T4 and T5 need $\Gamma \cong \mathbb{Z}^r$. Its local uniformization is an open case of $\mathrm{K3}_5$.

Status: elementary, given Example 3.46.17.

Lean: this example is not in Lean.

**Example 14.11.15 (dimension 5, the part $\mathrm{N}(2, 3)$).** Let $k$ be an algebraic closure of $\mathbb{F}_p$, and let $(F, \nu)$ be the field of Example 13.10.9. It has transcendence degree 4, and $\nu$ is in $\mathrm{N}(1, 3)$, with $\Gamma \subseteq \mathbb{Q}$. So $\mathbb{Q}\Gamma = \mathbb{Q}$, and $\beta = \sqrt 2 \notin \mathbb{Q}\Gamma$. Lemma 14.11.3 gives $F' = F(w)$ with $\nu'(w) = \sqrt 2$, transcendence degree 5, residue field $k$, and $\Gamma' = \Gamma \oplus \mathbb{Z}\sqrt 2$, which is not finitely generated. So $\nu'$ is in $\mathrm{N}(2, 3)$, and it is a valuation of $\mathrm{K3}_5(k)$. Its restriction to $F$ is a valuation of $\mathrm{K3}_4(k)$. We know no argument that gives local uniformization for $\nu'$ from local uniformization for $\nu$, or the converse. The same step applied to Example 13.9.11 gives Example 14.7.13, a valuation of $\mathrm{K2}_5(k)$, and there Proposition 14.11.5 covers both fields.

Status: elementary, given Example 13.10.9 and Lemma 14.11.3.

Lean: this example is not in Lean.

### Exercises

1. Let $m \ge 3$. List the parts of Definition 14.11.1 in dimension $m$, and show that there are $3m - 2$ of them in the cells $(r, m - r)$ with $1 \le r \le m$, and that the part $\mathrm{Z}(1, m - 1)$ is empty. For $m = 3$, show that each other part is not empty. For $m \ge 4$, name the parts that this text does not know to be not empty. Hint: one part for $s = 0$, three for $s = 1$, three for each of the $m - 2$ cells with $s \ge 2$, Lemma 14.11.2, part 2, and the paragraph after Proposition 14.11.4.
2. In Lemma 14.11.3, assume that $(F, \nu)$ is in the complete case. Show that $(F', \nu')$ is in the complete case. Hint: let $F_0 \subseteq F$ be as in Definition 13.8.1. Show that $\nu'$ is an Abhyankar valuation on $F_0(w)$, and that $F_0(w)$ is dense in $F'$: approximate each coefficient of a polynomial in $w$ by an element of $F_0$, and use the formula for $\nu'$.
3. Show that the data of Target T5 never lie in a cell with $s \ge 3$, and that in dimension 4 they never lie in the cell $(1, 3)$. Hint: Lemma 9.1.2, part 3.
4. Write out the hypotheses of Theorem 14.11.10 for $n = 5$ in the Lean notation of Definition 14.7.1 and Remark 14.11.9, item 1. Compare them with the fields of `Singularity.T0OpenInDim.T0OpenKernelsInDim p 5` and with the fields of `Singularity.T0Statements.T0KernelsInDim p 5`.
5. Let $\nu$ be in $\mathrm{N}(r, s)$ with $s \ge 2$. Show that $e(\Gamma) \le r$. Show that in Example 14.11.14 the value group is $\mathbb{Z}[1/\ell]$ and $e(\Gamma) = 1$, and that in Example 14.11.15 $e(\Gamma') = 2$. Hint: Lemma 13.9.1, part 1. The elements $u$, $y$ and $\varphi_j$ lie in the field of Hahn series with exponents in $\mathbb{Z}[1/\ell]$, and $p$ is not invertible in $\mathbb{Z}[1/\ell]$. For $\Gamma'$ use Lemma 14.11.3, part 2.
6. Show that Theorem 14.11.10 for $n = 4$ is Theorem 14.1.9 with the wild part of (K2) given by Theorem 7.14.1. Hint: Proposition 14.4.17 and Proposition 14.11.5 with $m = 4$.

### What this section does not prove

- It does not prove $\mathrm{Res}(p, n)$, $\mathrm{LU}(p, n)$ or $\mathrm{LU}^{\mathrm{ac}}(p, n)$ for any $n \ge 4$ and any prime $p$.
- It does not prove $\mathrm{K3}_m(p)$ or $\mathrm{G}_m(p)$ for any $m \ge 4$, or $\mathrm{Patch}(p, n)$ for any $n \ge 4$.
- It does not close $\mathrm{K2}_m(p)$ on paper. Proposition 14.11.5 reduces it to Theorems 5.1.1 and 7.14.1, which no outside expert has read, so under the policy of Theorem 13.9.7 the kernel stays open on paper. Lean proves it.
- It does not show that any part $\mathrm{Z}(r, s)$ with $r \ge 2$ and $s \ge 2$ is not empty, or that a field of Target T4 or Target T5 lies in such a part.
- It does not read the proofs of Targets T1, T2 and T3 again for each rank. It uses that their statements are for each rank.
- It does not give a route to $\mathrm{Patch}(p, n)$ for $n \ge 5$.

### Status

- Definition 14.11.1 is a definition.
- Lemmas 14.11.2 and 14.11.3 and Proposition 14.11.4 are elementary. Proposition 14.11.4 uses Example 3.46.17.
- Proposition 14.11.5 is elementary given Targets T1, T2 and T3. On paper Target T2 is a claim and Target T3 is proved in this text (Theorem 7.14.1), both with no outside reading, so $\mathrm{K2}_m(p)$ is open on paper for $m \ge 4$ under the policy of Theorem 13.9.7. In Lean it is proved for each $m$.
- Proposition 14.11.7 is elementary given Theorems 8.1.2, 10.1.1 and 11.1.8, Lemma 9.1.2 and [KK09, Theorem 1.5].
- Theorem 14.11.10 is a result of this project with cited input, relative to Theorems 5.1.1 and 7.14.1. Its hypotheses are open. Its direction to $\mathrm{Res}(p, n)$ is proved in Lean for each prime $p$ and each $n$ (`Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`), with (C1), (C2) and the complete case as explicit hypotheses. Its converse part is not in Lean.
- Remarks 14.11.6, 14.11.8, 14.11.9 and 14.11.12 and Examples 14.11.11 and 14.11.13 to 14.11.15 add no claim beyond the statements that they cite.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, the cell $(m, 0)$, in Remark 14.11.6.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, the cell $(m, 0)$ over each field.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, in Remark 14.11.6 and Proposition 14.11.7.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1, (C5), through Theorem 14.7.5.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Quoted: Section 1.2, in Remark 14.11.12, item 4, as in Remark 13.11.12.
- The other inputs are sections of this handbook: Sections 4.1, 5.1, 7.1, 7.14, 8.1, 9.1, 10.1 and 11.1 for the targets, Chapter 12 for patching, Sections 13.8, 13.9 and 13.11 for the cells of dimension 4, and Sections 14.5 and 14.7 for the ground field and the assembly in dimension $n$.
