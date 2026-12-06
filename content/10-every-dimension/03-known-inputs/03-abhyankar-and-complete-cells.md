---
title: "Abhyankar and complete cells"
nodes: [SG0000001E, SG0000004D]
sources: [KK05, Cut20, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Abhyankar and complete cells

This section states the known inputs G3.4 and G3.5: local uniformization of Abhyankar valuations in every dimension, and local uniformization in the complete case of Knaf and Kuhlmann. The book cites them and does not prove them. In Lean they are the fields `abhyankar` and `completeCase` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260).

### Abhyankar valuations

Let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with value group $\Gamma$ and residue field $\kappa$. The rational rank of $\nu$ is $r = \dim_{\mathbb{Q}} (\Gamma \otimes \mathbb{Q})$, and its residue transcendence degree is $s = \operatorname{trdeg}_k \kappa$. The Abhyankar inequality says $r + s \le n$. The valuation $\nu$ is an Abhyankar valuation if $r + s = n$.

**Theorem 3.3.1 (G3.4, local uniformization of Abhyankar valuations).** Let $F/k$ be a function field over a field $k$, and let $\nu$ be an Abhyankar valuation of $F/k$. Then $\nu$ has local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar`

Status: known (cited). The theorem holds in each characteristic and in each dimension. Knaf and Kuhlmann prove it when the residue field $\kappa$ is separably generated over $k$ [KK05]. Cutkosky proves it with no condition on the residue field [Cut20, Theorem 1.1] (Michigan Math. J. 71 (2022)). The node SG0000001E has the form of [KK05].

The idea of the proof is this. An Abhyankar valuation has a finitely generated value group $\Gamma \cong \mathbb{Z}^r$ and a residue field that is a function field over $k$. So, on a suitable model, $\nu$ is a monomial valuation in $r$ parameters over a function field of transcendence degree $s$. A monomial valuation has local uniformization by a lattice argument (the node SG0000004D). The work is to reach the monomial form, and this is where the condition on $\kappa$ enters in [KK05].

Lean: the field `abhyankar : Singularity.LocalUniformizationAbhyankarInseparable` of `Singularity.General.KnownInputs` states the form of [Cut20]. The theorem `KnownInputs.localUniformization_abhyankar` derives the form of [KK05], `Singularity.localUniformization_abhyankar`, from it. Over algebraically closed fields the cell $(n, 0)$ is proved in Lean, with no citation: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` (Release 0.10.30).

### The complete case

**Theorem 3.3.2 (G3.5, the complete case).** Let $k$ be an algebraically closed field of characteristic $p$, let $F/k$ be a function field, and let $\nu$ be a valuation of $F/k$. Assume that there is a subfield $F_0$ of $F$ that contains $k$, such that $F_0$ is dense in $F$ for the topology of $\nu$ and the restriction of $\nu$ to $F_0$ is an Abhyankar valuation of $F_0/k$. Then $\nu$ has local uniformization.

Lean: `Singularity.LocalUniformizationCompleteCase`, the field `completeCase` of `Singularity.General.KnownInputs`.

Status: known (cited). The reference is Knaf and Kuhlmann [KK09, Theorem 1.5]. It is Volume 9, Theorem 2.7.7. [KK09] also asks that the value group of $\nu$ on $F_0$ has no torsion and that its residue field is separable over $k$. Both conditions hold over an algebraically closed field.

A dense subfield has the same value group and the same residue field as $F$. So the Abhyankar condition on $F_0$ is $r + s = \operatorname{trdeg}_k F_0$, where $r$ and $s$ are the rational rank and the residue transcendence degree of $\nu$ on $F$. If $\nu$ is an Abhyankar valuation of $F/k$, then $F_0 = F$ satisfies the hypothesis. So Theorem 3.3.2 contains Theorem 3.3.1 over algebraically closed fields. In Lean this is `Singularity.isCompleteCase_of_isAbhyankarValuation`.

Lean: the field `completeCase : ∀ p, p.Prime → Singularity.LocalUniformizationCompleteCase p` states Theorem 3.3.2 for each prime $p$. The predicate of the hypothesis is `Singularity.IsCompleteCase`.

### Example

**Example 3.3.3 (an Abhyankar valuation of rational rank 3).** Let $k$ be a field and let $F = k(x, y, z)$. Let $\nu$ be the monomial valuation with $\nu(x) = 1$, $\nu(y) = \sqrt{2}$ and $\nu(z) = \pi$, with values in $\mathbb{R}$: $\nu$ of a polynomial is the least value $a + b \sqrt{2} + c \pi$ of its monomials $x^a y^b z^c$. The numbers $1$, $\sqrt{2}$ and $\pi$ are linearly independent over $\mathbb{Q}$, because $\pi$ is transcendental and $\sqrt{2}$ is irrational. So distinct monomials have distinct values, $\nu$ has rank 1 and rational rank 3, and its residue field is $k$. So $r + s = 3 + 0 = 3 = \operatorname{trdeg}_k F$, and $\nu$ is an Abhyankar valuation in the cell $(3, 0)$. It has local uniformization by Theorem 3.3.1, and also directly by the lattice argument for monomial valuations.

### Use in the tree

- Theorem 3.3.1 is the cell $(m, 0)$ of each dimension $m$ (target G4).
- Theorem 3.3.2 is the complete part of the cells $(r, s)$ with $s \ge 2$ (target G4.2), in part 2 of the main arrow (Theorem 0.1.4). The rest of these cells is the open statement $\mathrm{K3}_m(p)$. Section 4.3 (Theorems 4.3.8 and 4.3.9) treats the complete part in Layer I: it cites Theorem 3.3.2 and proves in Lean the case that is complete over the first level (Target T4). A Lean proof of the whole complete part, in place of the citation, is a further step of target G4.2.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005).
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022) 859 to 891, arXiv 2003.06374.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5.
