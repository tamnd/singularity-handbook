---
title: "The kernel K3 after the targets"
nodes: [SG0000001E]
sources: [KK09, CP19, CJS20, Tem13, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The kernel K3 after the targets

Kernel K3 is one of the four open statements of Target T0 (Conjecture 14.4.6). The ledger says that four targets serve it: T4, T5, T7 and T9 (Table 14.8.1). But each of these targets has its own form. Target T4 is about a field in the completion of $k(x, t_1)$. Target T5 is about a rational field $k(x, t_1, t_2)$. Target T9 is about one step $E \subseteq E(t)$. Target T7 is about one step $K \subseteq K(a^{1/p})$. None of them is stated for the fields of K3. This section puts the four targets against K3. It splits K3 into sub-cases. Each sub-case is either covered by a named result with its status, or it is open and has a name. So the section gives a sharp form of the row K3 of the ledger: what a proof of K3 must still do, and what each target gives to it.

The new step is small. Theorem 3.48.7 gives the property M for each valued function field of transcendence degree 3. Theorem 3.58.7, which is Target T9, carries M up along one step of transcendental type. Lemma 3.45.8 carries M up inside the henselization. Together they give M and local uniformization for each field of K3 that is one such step over a subfield of transcendence degree 3 (Lemma 14.9.4). This class has no hypothesis on the value group. It contains fields of parts 1 and 2 of K3 (Examples 14.9.19 and 14.9.21), and it contains the valuation of Example 13.10.9, for which Section 13.10 names no case of its table. We know no field of part 3, in this class or outside it. The open rest of K3 is then three named statements, K3.a, K3.b and K3.c (Definition 14.9.8). Theorem 14.9.9 proves that they give K3, and Proposition 14.9.10 proves that K3 gives them. The section does not prove K3, and it does not prove any of K3.a, K3.b and K3.c. Target T0 stays open for each prime $p$.

Throughout the section, $k$ is an algebraically closed field of characteristic $p > 0$. A valued function field is as in Definition 3.45.1. For a valued function field $(F, \nu)$ of rank one we fix a completion $\hat F$, and we take closures $\bar A$ and henselizations $h(A)$ of subfields $A \subseteq \hat F$ inside $\hat F$, as in Definition 8.1.1 and Section 8.2. The class $\mathcal{C}(n, k)$ is that of Definition 11.1.1: function fields of transcendence degree $n$ over $k$ with a valuation of rank one and residue field $k$.

### The statement and its three parts

We first write K3 with all its parameters, so that each sub-case below is a subclass of one explicit class.

**Definition 14.9.1 (the class of kernel K3).** The class $\mathcal{K}_3(k)$ is the class of the pairs $(F, \nu)$ with these properties.

1. $F/k$ is a function field with $\operatorname{trdeg}_k F = 4$.
2. $\nu$ is a valuation of $F/k$ of rank one. So the value group $\Gamma = \nu(F^\times)$ is not $0$, and it is isomorphic to a subgroup of $(\mathbb{R}, +)$.
3. The residue field $\kappa_\nu$ is $k$. So the residue transcendence degree $d = \operatorname{trdeg}_k \kappa_\nu$ is $0$.
4. The rational rank $r = \dim_\mathbb{Q}(\Gamma \otimes_\mathbb{Z} \mathbb{Q})$ is $1$ or $2$. Then the transcendence defect $s = 4 - r - d$ is $3$ or $2$, and $(r, s)$ is the cell $(1, 3)$ or the cell $(2, 2)$.
5. $(F, \nu)$ is not in the complete case (Definition 13.8.1).

Kernel K3 for $k$ is the statement: for each $(F, \nu) \in \mathcal{K}_3(k)$, the valuation $\nu$ has local uniformization.

Status: a definition. Kernel K3 is Conjecture 14.4.6, which is Conjecture 13.11.4 and Conjecture 2.7.12. It is open for each prime $p$.

Lean: `Singularity.LocalUniformizationNotCompleteCell p r s` for $(r, s) = (2, 2)$ and $(1, 3)$, the statement only. Its hypotheses are `ringKrullDim V = 1` (rank one), `residueTrdeg k V = 0` (with $k$ algebraically closed, this gives $\kappa_\nu = k$), `rationalRank V = r` and `¬ IsCompleteCase k V`. It is the field `k3` of `Singularity.T6CellTableFour`.

The shape of the value group follows from the parameters. For $r = 1$ the group $\Gamma$ is isomorphic to a subgroup of $\mathbb{Q}$ that contains $\mathbb{Z}$. For $r = 2$ it is a subgroup of $\mathbb{R}$ of rational rank 2, so it is dense in $\mathbb{R}$. By Lemma 13.9.1, part 2, $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$. Since $r + d \le 2 < 4$, the valuation is not an Abhyankar valuation. The definition puts no condition on the defect of the finite subextensions of $F$. The defect enters through the obstacle: in each known method, the obstacle is an immediate step of algebraic type, which carries a defect (Remark 13.11.6 and [Kap42, Theorem 3]).

**Lemma 14.9.2 (the parts in each cell).** Let $(F, \nu) \in \mathcal{K}_3(k)$.

1. If $(F, \nu)$ is in the cell $(1, 3)$, then $\Gamma$ is not finitely generated, and $(F, \nu)$ is in part 1 of Proposition 13.11.5.
2. If $(F, \nu)$ is in the cell $(2, 2)$, then it is in exactly one of part 2 and part 3 of Proposition 13.11.5.
3. Conversely, let $(F, \nu)$ have properties 1 to 4 of Definition 14.9.1, and let $\Gamma$ not be finitely generated. Then $(F, \nu) \in \mathcal{K}_3(k)$.

Status: elementary, given Proposition 13.11.5 and Proposition 13.8.3.

Lean: part 3 is `Singularity.not_isCompleteCase_of_not_finite`. For $r = 1$, the equivalence of the complete case with a finitely generated group is `Singularity.isCompleteCase_iff_finite_of_rationalRank_eq_one`. Parts 1 and 2 are not in Lean in this form.

*Proof.* The hypotheses of Proposition 13.11.5 hold: $k$ is algebraically closed, $\nu$ has rank one, $\kappa_\nu = k$, $r \le 2$, and $(F, \nu)$ is not in the complete case. So exactly one of its parts 1, 2 and 3 holds. Part 1 has $r = 1$, and parts 2 and 3 have $r = 2$. This gives claims 1 and 2. For claim 3, Proposition 13.8.3, part 1, says that a pair in the complete case has $\Gamma \cong \mathbb{Z}^r$. So a pair with a group that is not finitely generated is not in the complete case, and property 5 holds. $\square$

We write part 1, part 2 and part 3 of K3 for the three classes of Proposition 13.11.5. In the notation of Definition 14.11.1 they are $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$. Parts 1 and 2 are described by the value group alone. Part 3 is not: a field with $\Gamma \cong \mathbb{Z}^2$ can be in the complete case with some subfield, and we know no test for it (Remark 8.1.6). We know no valuation that lies in part 3.

### One step over dimension three

The four targets all build M or local uniformization from a smaller field. Target T9 does this along one step of transcendental type, with no hypothesis on the value group. In transcendence degree 4, one step starts at a field of transcendence degree 3, and for those fields Theorem 3.48.7 gives M. This is the glue that the next definition and lemma make explicit.

**Definition 14.9.3 (one step over dimension three).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with $\operatorname{trdeg}_k F = 4$. The pair $(F, \nu)$ is *one step over dimension three*, or in the class $\mathcal{D}_3$, if there are a field $E$ with $k \subseteq E \subseteq F$ and $\operatorname{trdeg}_k E = 3$, and an element $t \in F$ that is transcendental over $E$, with these two properties.

1. The element $t$ lies in the closure $\bar E$, or $t$ is a limit of a pCs in $E$ of transcendental type (Definition 3.58.2).
2. $F \subseteq h(E(t))$.

We call $(E, t)$ a *witness*. The case $F = E(t)$ is allowed. Then property 2 holds.

Status: a definition of this section.

Lean: `Singularity.T0KernelThreeStep.IsStepOverSubfield V E t` is the witness of one step (a transcendental $t$ that is a limit of a pCs of transcendental type indexed by $\mathbb{N}$, or lies in the closure of $E$). The class $\mathcal{D}_3$ is `Singularity.T0KernelThreeStep.IsOneStepOverDimThree k V` (tamnd/singularity-lean#1106).

**Lemma 14.9.4 (the glue lemma for one step over dimension three).** Let $(F, \nu)$ be in the class $\mathcal{D}_3$, with a witness $(E, t)$.

1. M($F$) holds, and $\nu$ has local uniformization.
2. The extensions $E(t)/E$ and $F/E(t)$ are immediate. So $\nu(E^\times) = \Gamma$, and the residue field of $E$ is the residue field of $F$.
3. In particular, each pair of $\mathcal{K}_3(k)$ that is in $\mathcal{D}_3$ has local uniformization.

Status: a result of this project, with the cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] through Theorem 3.48.7. It puts together Theorem 3.48.7, Proposition 3.59.25 (which rests on Theorem 3.58.7 and Lemma 3.45.8) and Lemma 3.45.6. These are results of this project. They are not yet in a journal, and they have had no outside reading. The combination is new in this text. We did not search the literature for these cases of local uniformization, and we do not claim that they are new.

Lean: parts 1 and 2 are `Singularity.T0KernelThreeStep.hasPropertyM_and_hasLocalUniformization` and `Singularity.T0KernelThreeStep.isImmediateWithin_univ`, proved with M($E$) as the explicit hypothesis `hM` (tamnd/singularity-lean#1106). Theorem 3.48.7 is not in Lean. The proof composes `Singularity.T9Tower.hasPropertyM_adjoin_insert`, `Singularity.CompletionPrinciple.hasPropertyM_of_transcendental` (the dense step), `Singularity.T9Tower.hasPropertyM_of_le_henselization` and `Singularity.hasLocalUniformization_of_hasPropertyM`. The corollary on value groups and residue fields in part 2 is not in Lean; only the statement that the extension is immediate is.

*Proof.* (1) The pair $(E, \nu|_E)$ is a valued function field over $k$ by Definition 3.45.1, part 3, and $\operatorname{trdeg}_k E = 3$. Theorem 3.48.7 allows each rank, so it gives M($E$). Now apply Proposition 3.59.25 with $L = E$ and $y = t$. Its hypotheses hold: $(F, \nu)$ is a valued function field of rank one, $k \subseteq E \subseteq F$, M($E$) holds, $t$ is a limit of a pCs in $E$ of transcendental type or is transcendental over $E$ and lies in the closure of $E$, and $F \subseteq h(E(t))$, which is a henselization of $E(t)$. So M($F$) holds. Lemma 3.45.6 gives local uniformization.

(2) If $t$ is a limit of a pCs in $E$ of transcendental type, then $E(t)/E$ is immediate by Theorem 3.58.7. If $t \in \bar E$, then $E(t) \subseteq \bar E$. So each element of $E(t)$ is a limit of elements of $E$, that is, $E$ is dense in $E(t)$, and $E(t)/E$ is immediate by Lemma 8.2.2, part 2. By Lemma 8.2.5, part 1, $F \subseteq h(E(t)) \subseteq \overline{E(t)}$. So $E(t)$ is dense in $F$ by the definition of the closure, and $F/E(t)$ is immediate by Lemma 8.2.2, part 2. A tower of immediate extensions is immediate.

(3) This is part 1 for the pairs of $\mathcal{K}_3(k)$. $\square$

Part 2 is a test. A witness $E$ must have the full value group $\Gamma$. In the examples below this excludes the obvious candidates for $E$ in some fields (Examples 14.9.20 and 14.9.22).

In rank one, each pCs has a cofinal subsequence indexed by $\mathbb{N}$ (`Singularity.T9Family.exists_cofinal_nat`). So the Lean forms of Theorem 3.58.7 for sequences indexed by $\mathbb{N}$ suffice for Lemma 14.9.4.

The second class collects the fields of part 3 for which Chapter 9 gives M through a T5 field below them.

**Definition 14.9.5 (a proved T5 field below).** Let $(F, \nu) \in \mathcal{C}(4, k)$ with $\Gamma \cong \mathbb{Z}^2$. The pair is in the class $\mathcal{T}_5$ if $F$ has a T5 field $K$ (Definition 11.31.9, part 2) with $F \subseteq h(K)$, such that the data of Target T5 of $K$ are not in the class (O) of Definition 9.10.15. The data of Target T5 lie in one of the cells 1 to 4 of Chapter 9, and the class (O) is a part of cell 4.

Status: a definition of this section.

Lean: this definition is not in Lean.

**Proposition 14.9.6 (the class $\mathcal{T}_5$).** Let $(F, \nu) \in \mathcal{T}_5$. Then M($F$) holds, and $\nu$ has local uniformization.

Status: a result of this project, given Theorem 9.7.2 and Theorem 9.10.16, part 1. These are results of this project with no outside reading.

Lean: not in Lean. Theorem 9.7.2 is not in Lean. Its case 2 is `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`. The step from $K$ to $F$ is `Singularity.T9Tower.hasPropertyM_of_le_henselization`.

*Proof.* Let $K$ be as in Definition 14.9.5. If its data are in cell 1, 2 or 3, Theorem 9.7.2, cases 1 to 3, gives M($K$). If they are in cell 4, they are not in (O), and Theorem 9.10.16, part 1, gives M($K$). The extension $F/K$ is finite by Definition 11.31.9, part 2, and $F \subseteq h(K)$. So Lemma 3.45.8 gives M($F$), and Lemma 3.45.6 gives local uniformization. $\square$

The next proposition shows that most of the proved cases of Targets T4 and T5 in transcendence degree 4 are in $\mathcal{D}_3$.

**Proposition 14.9.7 (fields one step over dimension three).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with $\operatorname{trdeg}_k F = 4$.

1. (Target T4.) If $(F, x, t_1)$ is in the setting of Target T4 (Definition 8.1.1) with $m = s = 2$, then $(F, \nu) \in \mathcal{D}_3$.
2. (Target T5.) Let $(x, t_1, t_2)$ be data of Target T5 for $F$ with $m = 2$. If the data are in cell 1, 2 or 3 of Chapter 9, or in case 4 or case 6 of Theorem 9.7.2, then $(F, \nu) \in \mathcal{D}_3$.
3. (Henselian step.) Let $K \subseteq F$ be a subfield with $F \subseteq h(K)$ and $(K, \nu) \in \mathcal{D}_3$. Then $(F, \nu) \in \mathcal{D}_3$, with the same witness.
4. So a pair of the class $\mathcal{T}_5$ whose T5 field $K$ is in case 1, 2, 3, 4 or 6 of Theorem 9.7.2 is in $\mathcal{D}_3$. Only a T5 field $K$ in cell 4, outside (O) and in neither case 4 nor case 6 of Theorem 9.7.2, can give pairs of $\mathcal{T}_5$ outside $\mathcal{D}_3$.

Status: elementary, given Theorem 8.1.2, part 2, Proposition 9.2.1, parts 1 and 4, and the definitions of the cells of Chapter 9. Theorem 8.1.2 and Proposition 9.2.1 are results of this project with no outside reading.

Lean: not in Lean.

*Proof.* (1) By Theorem 8.1.2, part 2, with $s = 2$, there are $z, s_2 \in F$ such that $y = (x_1, x_2, z, s_2)$ is a separating transcendence basis of $F/k$, the field $k(x_1, x_2, z)$ is dense in $F$, and $F^h = h(k(y))$. Put $E = k(x_1, x_2, z)$ and $t = s_2$. Then $\operatorname{trdeg}_k E = 3$, and $t$ is transcendental over $E$. Since $E$ is dense in $F$, we have $t \in F \subseteq \bar E$. And $F \subseteq F^h = h(E(t))$. So $(E, t)$ is a witness.

(2) Cell 1: by Proposition 9.2.1, parts 1 and 4, the field $K_0(t_2) = k(x_1, x_2, t_2)$ is dense in $F$, and $t_1$ is transcendental over it. Take $E = K_0(t_2)$ and $t = t_1$. Then $t \in \bar E$ and $F = E(t)$, and $\operatorname{trdeg}_k E = 3$ because $\operatorname{trdeg}_k F = 4$. Cell 2: the approximation type of $t_2$ over $E = k(x, t_1)$ is transcendental. Lemma 3.58.4, part 2, gives a pCs in $E$ of transcendental type with the limit $t_2$, and part 3 of the same lemma shows that $t_2$ is transcendental over $E$. Take $t = t_2$. Then $F = E(t)$. Cell 3: $F = k(x, u, v)$ for a good pair $(u, v)$. Take $E = k(x, u)$ and $t = v$. By the definition of a good pair, $t$ is transcendental over $E$, and it is in $\bar E$ or a limit of a pCs in $E$ of transcendental type. So $\operatorname{trdeg}_k E = 3$ and $F = E(t)$. Case 4 of Theorem 9.7.2: there are $u, v \in F$ with $(u, v)$ good and $F \subseteq h(k(x, u, v))$. Take $E = k(x, u)$ and $t = v$. Since $F$ is algebraic over $k(x, u, v)$, this field has transcendence degree 4, so $\operatorname{trdeg}_k E = 3$. Case 6 of Theorem 9.7.2: there is $V \in \hat F$ with $K_0(V)/K_0$ immediate and $F \subseteq \overline{K_0(V)}$. Then $(F, x, V)$ is in the setting of Target T4 with $m = 2$ and $s = 2$, and part 1 applies.

(3) Let $(E, t)$ be a witness for $K$. Then $E \subseteq K \subseteq F$, $t \in K \subseteq F$, and property 1 of Definition 14.9.3 does not depend on the field that contains $E$ and $t$. Since $K \subseteq h(E(t))$, Lemma 8.2.5, part 4, gives $h(K) = h(E(t))$. So $F \subseteq h(E(t))$.

(4) Cases 1, 2 and 3 of Theorem 9.7.2 are the cells 1, 2 and 3. By part 2, $(K, \nu) \in \mathcal{D}_3$ in cases 1, 2, 3, 4 and 6. Since $F \subseteq h(K)$, part 3 gives $(F, \nu) \in \mathcal{D}_3$. $\square$

### The case split and the open sub-statements

**Definition 14.9.8 (the open sub-statements of K3).** Let $k$ be an algebraically closed field of characteristic $p > 0$.

1. K3.a($k$): each pair of $\mathcal{K}_3(k)$ in part 1 ($r = 1$, $\Gamma$ not finitely generated, the cell $(1, 3)$) that is not in $\mathcal{D}_3$ has local uniformization.
2. K3.b($k$): each pair of $\mathcal{K}_3(k)$ in part 2 ($r = 2$, $\Gamma$ not finitely generated, the cell $(2, 2)$) that is not in $\mathcal{D}_3$ has local uniformization.
3. K3.c($k$): each pair of $\mathcal{K}_3(k)$ in part 3 ($r = 2$, $\Gamma \cong \mathbb{Z}^2$, not in the complete case, the cell $(2, 2)$) that is in neither $\mathcal{D}_3$ nor $\mathcal{T}_5$ has local uniformization.

Status: each of K3.a, K3.b and K3.c is open for each prime $p$. We know no pair for which one of them fails. Examples 14.9.20 and 14.9.22 give pairs of parts 1 and 2 for which we do not know whether they are in $\mathcal{D}_3$. For K3.c we know no pair at all: no valuation is known to lie in part 3, so we do not know whether the class of K3.c is empty. Section 14.14 splits each of the three statements into a defect half and a half with no step with the full group (Proposition 14.14.18). Section 14.25 shows that a step with the full group whose obstruction cannot sit in a polynomial of degree $p^e$, $e \ge 1$, is a witness of $\mathcal{D}_3$ (Theorem 14.25.3), so this tame condition proves no pair of the three classes. Section 14.26 shows that such a step of degree $p$ is dependent or independent (Theorem 14.26.5), and that an independent step moves to a finite extension of $F$ inside $h(F)$ (Corollary 14.26.11). It proves no pair of the three classes either (Question 14.26.18). Section 14.27 gives a pair of part 1 with a dependent step of algebraic type that lies in $\mathcal{D}_3$ (Theorem 14.27.4), and it does not decide whether the defect halves of the three classes are empty (Remark 14.27.8).

Lean: not in Lean. The class $\mathcal{D}_3$ is `Singularity.T0KernelThreeStep.IsOneStepOverDimThree k V`, and K3 on $\mathcal{D}_3$ is `Singularity.T0KernelThreeStep.localUniformizationNotCompleteCellOneStep_of_propertyM`, proved with Theorem 3.48.7 as a named hypothesis (tamnd/singularity-lean#1106). The statements K3.a and K3.b, on the pairs outside $\mathcal{D}_3$, are `Singularity.T0TestValuations.KernelThreeA p` and `Singularity.T0TestValuations.KernelThreeB p`, stated for all algebraically closed fields of characteristic $p$ (see Section 14.14). They are open. The statement K3.c has no Lean form yet, because the class $\mathcal{T}_5$ has no Lean form.

The following table lists the sub-cases. Sub-cases 1.D, 2.D, 3.D and 3.T are covered. The other three are open.

| Sub-case | Cell | $\Gamma$ | Condition | Covered by | Status | Lean |
|---|---|---|---|---|---|---|
| 1.D | $(1, 3)$ | $r = 1$, not finitely generated | in $\mathcal{D}_3$ | Lemma 14.9.4 | result of this project, with cited input [CP19], [CJS20] | the steps are on main; Theorem 3.48.7 is not in Lean |
| K3.a | $(1, 3)$ | $r = 1$, not finitely generated | not in $\mathcal{D}_3$ | none | open | not in Lean |
| 2.D | $(2, 2)$ | $r = 2$, not finitely generated | in $\mathcal{D}_3$ | Lemma 14.9.4 | as 1.D | as 1.D |
| K3.b | $(2, 2)$ | $r = 2$, not finitely generated | not in $\mathcal{D}_3$ | none | open | not in Lean |
| 3.D | $(2, 2)$ | $\mathbb{Z}^2$ | in $\mathcal{D}_3$; this contains the setting of T4 and cells 1 to 3 of T5 (Proposition 14.9.7) | Lemma 14.9.4; for the setting of T4 also Theorem 8.1.2 | as 1.D; Theorem 8.1.2 is a result of this project | the setting of T4: `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds`, proved |
| 3.T | $(2, 2)$ | $\mathbb{Z}^2$ | in $\mathcal{T}_5$, not in $\mathcal{D}_3$; the T5 field is in cell 4 outside (O) | Proposition 14.9.6, with Theorems 9.7.2 and 9.10.16 | result of this project, no outside reading | not in Lean |
| K3.c | $(2, 2)$ | $\mathbb{Z}^2$ | in neither | none | open | not in Lean |

**Theorem 14.9.9 (the sub-statements give K3).** Let $k$ be an algebraically closed field of characteristic $p > 0$. If K3.a($k$), K3.b($k$) and K3.c($k$) hold, then kernel K3 holds for $k$.

Status: a result of this project, given Lemma 14.9.4 and Proposition 14.9.6 and their inputs: Theorems 3.48.7, 3.58.7 and 9.7.2 and Lemma 3.45.8, with the cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. Its three hypotheses are open, so it does not prove K3.

Lean: not in Lean.

*Proof.* Let $(F, \nu) \in \mathcal{K}_3(k)$. By Lemma 14.9.2, it is in exactly one of parts 1, 2 and 3. If it is in $\mathcal{D}_3$, Lemma 14.9.4 gives local uniformization. If it is in part 3 and in $\mathcal{T}_5$, Proposition 14.9.6 gives it. The pairs of part 3 satisfy the hypothesis of Definition 14.9.5, because they are in $\mathcal{C}(4, k)$ and have $\Gamma \cong \mathbb{Z}^2$. In the remaining cases the pair is in the class of K3.a (part 1, not in $\mathcal{D}_3$), of K3.b (part 2, not in $\mathcal{D}_3$) or of K3.c (part 3, in neither class), and the hypothesis gives local uniformization. $\square$

**Proposition 14.9.10 (K3 gives each sub-statement).** If kernel K3 holds for $k$, then K3.a($k$), K3.b($k$) and K3.c($k$) hold.

Status: elementary.

Lean: not in Lean.

*Proof.* The class of each of K3.a, K3.b and K3.c is a subclass of $\mathcal{K}_3(k)$ by Definition 14.9.8, because it is defined inside part 1, part 2 or part 3 of K3, and each of these parts is a subclass of $\mathcal{K}_3(k)$ (Lemma 14.9.2). Kernel K3 gives local uniformization for each pair of $\mathcal{K}_3(k)$, so for each pair of the subclass. $\square$

**Corollary 14.9.11 (the two cells).** Given the inputs of Theorem 14.9.9, these hold.

1. Kernel K3 holds for $k$ if and only if K3.a($k$), K3.b($k$) and K3.c($k$) hold.
2. K3 in the cell $(1, 3)$ holds if and only if K3.a($k$) holds.
3. K3 in the cell $(2, 2)$ holds if and only if K3.b($k$) and K3.c($k$) hold.

Status: a result of this project, with the status of Theorem 14.9.9.

Lean: not in Lean. K3 in one cell is `Singularity.LocalUniformizationNotCompleteCell p r s` for this cell.

*Proof.* Part 1 is Theorem 14.9.9 with Proposition 14.9.10. For parts 2 and 3, Lemma 14.9.2 puts the pairs of the cell $(1, 3)$ in part 1, and the pairs of the cell $(2, 2)$ in parts 2 and 3. The proofs of Theorem 14.9.9 and Proposition 14.9.10 then work in one cell at a time. $\square$

### The four targets

For each target we say four things: which sub-cases it covers when it is complete, which it covers now, what glue it needs, and the shape of its statement.

**Proposition 14.9.12 (Target T9 and K3).**

1. Target T9 is proved: Theorem 10.1.1, which is Theorem 3.58.7. So it covers now what it covers when complete.
2. With the glue of Lemma 14.9.4, Target T9 covers the sub-cases 1.D, 2.D and 3.D, in each of the three parts of K3.
3. The pairs of $\mathcal{K}_3(k)$ for which T9 followed by Lemma 3.45.8 gives M are exactly the pairs of $\mathcal{D}_3$, given Theorem 3.48.7.
4. Target T9, followed by Lemma 3.45.8, gives M for no pair of the classes of K3.a, K3.b and K3.c.

Status: a result of this project, with the status of Lemma 14.9.4.

Lean: Target T9 is `Singularity.PropertyMPseudoLimitStep`, proved as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717), with the family form `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` (tamnd/singularity-lean#770). The glue is not in Lean as one statement; see Lemma 14.9.4.

*Proof.* Part 2 is Lemma 14.9.4, part 3, with the parts of Lemma 14.9.2. For part 3, let $(F, \nu) \in \mathcal{K}_3(k)$, and let M($F$) follow from T9 and Lemma 3.45.8: there are $E \subseteq F$ with M($E$) and $t \in F$, a limit of a pCs in $E$ of transcendental type, with $F \subseteq h(E(t))$. Then $t$ is transcendental over $E$ (Theorem 3.58.7), and $F$ is algebraic over $E(t)$. So $\operatorname{trdeg}_k E(t) = 4$ and $\operatorname{trdeg}_k E = 3$, and $(E, t)$ is a witness. The dense case is a case of T9 by Remark 3.58.8. Conversely, Lemma 14.9.4 gives M for each pair of $\mathcal{D}_3$. Part 4 follows from part 3, because the classes of K3.a, K3.b and K3.c contain no pair of $\mathcal{D}_3$. $\square$

T9 enters Chapter 9 also inside the descents of cases 5, 7 and 8 of Theorem 9.7.2 and in Theorem 9.10.16. Those uses are counted in the sub-case 3.T. Proposition 14.11.7, part 4, says that Target T9 gives local uniformization in no cell by itself. This agrees with Proposition 14.9.12: the base M($E$) comes from Theorem 3.48.7, which holds only in transcendence degree at most 3. So Lemma 14.9.4 is specific to dimension 4, and it does not give a part of $\mathrm{K3}_n(k)$ for $n \ge 5$.

**Proposition 14.9.13 (Target T4 and K3).**

1. Let $(F, x, t_1)$ be in the setting of Target T4 with $\operatorname{trdeg}_k F = 4$. If $m = 1$, the pair is in the complete case. If $m = 3$, it is in the cell $(3, 1)$. If $m = 2$, it is in the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$. So Target T4 can only cover pairs of part 3.
2. Target T4 is proved (Theorem 8.1.2). It covers, now and when complete, the pairs of part 3 in the setting of Target T4 with $m = s = 2$. We do not know whether such a pair exists. If $\lambda = \infty$ the pair is in the complete case (Remark 8.1.5), and if $\lambda < \infty$ we do not know (Remark 8.1.6).
3. These pairs are in $\mathcal{D}_3$ (Proposition 14.9.7, part 1). So for K3, Target T4 covers a part of the sub-case 3.D and no other sub-case. It needs no glue for local uniformization. It does not use Theorem 3.48.7 or [CP19], and it is proved in Lean.

Status: a result of this project, given Theorem 8.1.2, with no outside reading.

Lean: `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` (the closure form) and `Singularity.T4Final.localUniformizationCompleteFirstLevel_holds` (the form with $t_1 \in F$), proved (tamnd/singularity-lean#777). For $\operatorname{trdeg}_k F = 4$: `Singularity.T4Final.localUniformization_dimFour` (Corollary 8.10.5).

*Proof.* (1) By Theorem 8.1.2, part 1, $\Gamma_F = \Gamma \cong \mathbb{Z}^m$ and the residue field is $k$, so $r = m$ and $s = 4 - m$. For $m = 1$, $\Gamma \cong \mathbb{Z}$, and Proposition 13.8.3, part 3, puts the pair in the complete case, so not in $\mathcal{K}_3(k)$. For $m = 3$, the cell is $(3, 1)$, which is not a cell of K3. For $m = 2$, $\Gamma \cong \mathbb{Z}^2$ is finitely generated, so by Lemma 14.9.2 a pair of $\mathcal{K}_3(k)$ is in part 3. (2) Theorem 8.1.2, part 4, gives local uniformization. (3) This is Proposition 14.9.7, part 1. $\square$

**Proposition 14.9.14 (Target T5 and K3).**

1. Target T5 covers only pairs of part 3. A pair of $\mathcal{C}(4, k)$ with a T5 field has $\Gamma \cong \mathbb{Z}^2$. So T5 says nothing on K3.a and K3.b.
2. Now: T5-R is proved in cells 1 to 3 of Chapter 9 and in cell 4 outside the class (O) (Theorem 9.7.2 and Theorem 9.10.16, part 1). On (O) it is open, and we do not know whether (O) is empty (Question 9.10.17). With the glue of Lemma 3.45.8 (Proposition 14.9.6), it covers the sub-case 3.T and the part of 3.D of Proposition 14.9.7, parts 2 and 4.
3. When complete: assume T5-M(2) of Definition 11.31.9, part 3. By Theorem 9.10.16, part 1, what it adds to part 2 is M on the fields of (O) with $m = 2$. Then M($F$) holds for each pair $(F, \nu) \in \mathcal{C}(4, k)$ with a T5 field $K$ and $F \subseteq h(K)$. By Theorem 11.31.12, part 2, these are exactly the pairs with M($F$).
4. To cover all of part 3, and so K3.c, Target T5 needs the glue IGU(2) or GR(2) of Definition 11.31.9: T5-R for $m = 2$ together with IGU(2) or GR(2) gives M and local uniformization for each pair of $\mathcal{C}(4, k)$ with $\Gamma \cong \mathbb{Z}^2$ (Theorem 11.31.12, part 4), so it gives K3.c. GR(2) is Problem 11.31.13, and it is open. IGU(2) follows from T5-M(2), T5-HR and a positive answer to Question 3.59.15 (Proposition 11.31.11), and all three are open. For a pair with a basis $x$ such that $\tau_x(F) = 2$, (HR-R) and T5-R for the data with $\tau = 2$ give M and a full good ring with no use of Question 3.59.15 (Corollary 9.60.8). For a pair with a T5 field $K$ such that $F/K$ is separable and $\lambda_1 = \infty$ or $\lambda_2 = \infty$, no hypothesis is needed (Corollary 9.60.11).
5. We do not know whether K3.c gives T5-R in cell 4, IGU(2) or GR(2). Local uniformization does not give M, and it does not give a full good ring.

Status: a result of this project, given Theorem 9.7.2 and Theorem 11.31.12, with no outside reading. Parts 3 and 4 are conditional on open statements.

Lean: T5-R is `Singularity.PropertyMSecondLevel`, stated and open. The case of algebraic type, which contains cell 4, is `Singularity.PropertyMSecondLevelAlgebraic`, open. The case of transcendental type is proved: `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`. T5-R follows from SLE: `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange`. SLE is false (Corollary 9.79.6), and Lean refutes it under one named hypothesis, Theorem 9.4.10, part A4 (`Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange`). IGU(2), GR(2) and Theorem 11.31.12 are not in Lean.

*Proof.* (1) If $K$ is a T5 field of $F$, then $\Gamma_F = \Gamma_K \cong \mathbb{Z}^m$ (Definition 11.31.9, part 2, and Lemma 9.1.2), and $\operatorname{trdeg}_k K = m + 2 = 4$ gives $m = 2$. The pairs of parts 1 and 2 have a group that is not finitely generated. (2) This is Proposition 14.9.6 and Proposition 14.9.7. (3) T5-M(2) gives M($K$). Lemma 3.45.8 gives M($F$). The equivalence is Theorem 11.31.12, part 2. (4) This is Theorem 11.31.12, part 4, and Proposition 11.31.11. (5) This is a statement of what we know. $\square$

Target T7 is a step by a $p$-th root, and Temkin's theorem (Theorem 11.1.5) turns local uniformization into a tower of such steps. Theorem 11.1.8 does this cell by cell. The cell 5 of Definition 11.1.4 contains all of K3 and also the complete case, so Theorem 11.9.3, part 3, matches T7 only with all of K3. The next lemma does the same for smaller classes.

**Lemma 14.9.15 (Target T7 in a class fixed by the rational rank and the finite generation).** Let $n \ge 1$ and $0 \le r \le n$. Let $c$ be the class of the pairs $(F, \nu) \in \mathcal{C}(n, k)$ with $\operatorname{rr}\Gamma_F = r$ and $\Gamma_F$ finitely generated, or the class of those with $\operatorname{rr}\Gamma_F = r$ and $\Gamma_F$ not finitely generated. Then the parts 1, 2 and 3 of Theorem 11.1.8 hold for $c$. So T7$^{\mathrm{rc}}$ holds in $c$ if and only if each pair in $c$ has local uniformization, and then T7 holds in $c$.

Status: proved here, from a theorem of the literature (Theorem 11.1.5, [Tem13, Theorem 1.3.2]). It is elementary once Theorem 11.1.5 is given. The proof is that of Theorem 11.1.8, and we do not claim that it is new.

Lean: not in Lean in this form. The facts on the class are on main: `Singularity.IsInT7Class.exists_pthRoot_tower`, `Singularity.IsInT7Class.comap_of_finiteDimensional`, `Singularity.IsInT7Class.of_finiteDimensional` and `Singularity.IsInT7Class.rationalRank_eq_and_index_le` (tamnd/singularity-lean#827, #838).

*Proof.* The proof of Theorem 11.1.8 uses two facts on the class $c$. (i) For $(F, \nu) \in c$, each field $M_i$ of the tower of Proposition 11.1.6 gives a pair $(M_i, \nu)$ in $c$. (ii) For $(K, \nu) \in c$ and $a \in K \setminus K^p$, the pair $(K(a^{1/p}), w)$ is in $c$. We prove both for our $c$. (i) By Proposition 11.2.9, part 1, $(M_i, \nu) \in \mathcal{C}(n, k)$. By Proposition 11.1.6, part 3, $[F : K_0] = p^N$ is finite, and $K_0 \subseteq M_i \subseteq F$, so $[F : M_i]$ is finite. Proposition 11.2.5, parts 1 and 2, give $\operatorname{rr}\Gamma_{M_i} = \operatorname{rr}\Gamma_F$, and $\Gamma_{M_i}$ is finitely generated if and only if $\Gamma_F$ is. (ii) The extension $K(a^{1/p})/K$ is finite of degree $p$, and Proposition 11.2.6, parts 1 and 2, give the same conclusions.

Part 1. Let $(F, \nu) \in c$, let T7$^{\mathrm{rc}}$ hold in $c$, and let $S \subseteq \mathcal{O}_\nu$ be finite. Theorem 11.1.5 and Proposition 11.1.6 give $q$, the tower $K_0 = M_0 \subsetneq \dots \subsetneq M_N = F$ (we write $N$ for its length, since $r$ is the rational rank) and the affine model $B_0$ of $K_0/k$ with $S^q \subseteq B_0 \subseteq \mathcal{O}_\nu$ and a regular local ring at the center of $\nu$. By (i), each $(M_i, \nu)$ is in $c$. By induction on $i$, T7$^{\mathrm{rc}}$ in $c$ for the step $M_{i-1} \subseteq M_i = M_{i-1}(b_i)$ and the set $S^q$ gives a regular center of $\nu$ on an affine model of $M_i/k$ that contains $S^q$. For $i = N$, Lemma 11.1.7, with $m = q$ for each $s \in S$, turns the model into an affine model of $F/k$ that contains $S$, with a regular local ring at the center of $\nu$. So $\nu$ has local uniformization.

Part 2. Let each pair in $c$ have local uniformization. Let $(K, \nu) \in c$, $a \in K \setminus K^p$, $K' = K(a^{1/p})$ with the extension $w$, and let $S \subseteq K$ be finite such that $\nu$ has a regular center on an affine model $A$ of $K/k$ that contains $S$. Then $S \subseteq A \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_w$. By (ii), $(K', w) \in c$, so $w$ has local uniformization, and this gives an affine model of $K'/k$ that contains $S$, with a regular local ring at the center of $w$. This is T7$^{\mathrm{rc}}$ in $c$. Local uniformization of $w$ also gives T7 in $c$.

Part 3 is parts 1 and 2 together. $\square$

**Corollary 14.9.16 (Target T7 and K3).** Let $n = 4$. Write $c(r, \mathrm{fg})$ and $c(r, \mathrm{nfg})$ for the classes of Lemma 14.9.15 with $n = 4$.

1. The class $c(1, \mathrm{nfg})$ is part 1 of K3. T7$^{\mathrm{rc}}$ holds in it if and only if each pair of part 1 has local uniformization. Given Lemma 14.9.4, this holds if and only if K3.a($k$) holds.
2. The class $c(2, \mathrm{nfg})$ is part 2 of K3. T7$^{\mathrm{rc}}$ holds in it if and only if each pair of part 2 has local uniformization, and given Lemma 14.9.4, if and only if K3.b($k$) holds.
3. The class $c(2, \mathrm{fg})$ is the union of part 3 and of the pairs of $\mathcal{C}(4, k)$ in the complete case with $r = 2$. Given [KK09, Theorem 1.5] (Theorem 13.8.5), T7$^{\mathrm{rc}}$ holds in it if and only if each pair of part 3 has local uniformization. Given also Lemma 14.9.4 and Proposition 14.9.6, this holds if and only if K3.c($k$) holds.
4. Now, Target T7 covers no sub-case of K3: no case of T7$^{\mathrm{rc}}$ in these classes is proved (Problem 11.9.6). When complete in the cell 5, T7$^{\mathrm{rc}}$ is equivalent to K3 (Theorem 11.9.3, part 3). The glue is Lemma 14.9.15.

Status: proved here, from Theorem 11.1.5 and, in part 3, from [KK09, Theorem 1.5]. The last equivalences of parts 1 to 3 have the status of Lemma 14.9.4 and Proposition 14.9.6.

Lean: not in Lean in this form. `Singularity.T7Proof.regularCenterPthRootStepCellFive_of_cells` gives T7$^{\mathrm{rc}}$ in the cell 5 from local uniformization in all cells $(r, s)$ with $s \ge 2$, which asks more than K3.

*Proof.* (1) A pair of $c(1, \mathrm{nfg})$ is in $\mathcal{K}_3(k)$ by Lemma 14.9.2, part 3, and in part 1 by Proposition 13.11.5. Conversely, each pair of part 1 is in $\mathcal{C}(4, k)$ with $r = 1$ and a group that is not finitely generated. Lemma 14.9.15 gives the first equivalence. Lemma 14.9.4 covers the pairs of part 1 in $\mathcal{D}_3$, so local uniformization on part 1 is equivalent to K3.a($k$). (2) The same proof with $r = 2$. (3) A pair of $c(2, \mathrm{fg})$ is in the complete case or not. If it is not, it is in $\mathcal{K}_3(k)$, and by Lemma 14.9.2 it is in part 3, because part 2 has a group that is not finitely generated. The pairs in the complete case have local uniformization by Theorem 13.8.5. Lemma 14.9.15 and Theorem 14.9.9 for part 3 give the rest. (4) This is Problem 11.9.6 and Theorem 11.9.3, part 3. $\square$

**Remark 14.9.17 (the shapes of the statements).** The targets have five shapes. For each shape we name the glue that takes it to K3.

1. "$t_1 \in F$" (Corollary 8.1.3, Lean `Singularity.IsCompleteOverFirstLevel`). The field $k(x, t_1)$ with $t_1 \in F$ is dense in $F$. The proof of Corollary 8.1.3 shows that this is a case of the completion form.
2. The completion form (Theorem 8.1.2): $t_1 \in \hat F$ and $F \subseteq \overline{k(x, t_1)}$. For K3 this is the form that counts, because a field of part 3 need not contain a good $t_1$. The glue to $\mathcal{D}_3$ is Theorem 8.1.2, part 2, which gives a witness inside $F$ (Proposition 14.9.7, part 1).
3. The closure form (Lean `Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`): $t_1$ in a valued field $\Omega$ over $F$, with $t_1$ in the closure of $F$. For $\Omega = \hat F$ it is the completion form. So the three forms of T4 are nested, and the Lean proof covers all of them.
4. The second level (Target T5, Lean `Singularity.T5Data` and `Singularity.PropertyMSecondLevel`): $F = k(x, t_1, t_2)$, a rational function field. A field of part 3 need not be rational. Theorem 11.31.12, part 1, gives a T5 field $K \subseteq F$ with $F/K$ finite and separable. If $F \subseteq h(K)$, Lemma 3.45.8 is the glue. In general the glue is IGU(2) or GR(2), and it is open.
5. The pseudo limit step (Target T9, Lean `Singularity.PropertyMPseudoLimitStep`): $F = E(t)$ with a pCs indexed by $\mathbb{N}$. The glue to K3 is: the passage to $\mathbb{N}$ in rank one (`Singularity.T9Family.exists_cofinal_nat`), the dense case (Remark 3.58.8 and Proposition 9.2.3), the subfield form (`Singularity.T9Subfield.hasPropertyM_adjoin`), the step inside the henselization (Lemma 3.45.8, Lean `Singularity.T9Tower.hasPropertyM_of_le_henselization`), and M of the base (Theorem 3.48.7, not in Lean). This is Lemma 14.9.4.

The step by a $p$-th root of Target T7 is a sixth shape. Its glue is Lemma 14.9.15.

Status: a summary of the statements cited. It adds no claim beyond Lemma 14.9.4, Proposition 14.9.7 and Lemma 14.9.15.

Lean: the declarations are named in the items.

### Examples

In each example $F$ is generated over $k$ by four elements that are algebraically independent over $k$. So $F \cong k(x, y, z, w)$, and the valuation is an explicit valuation of $k(x, y, z, w)$: the value of a rational function is the least exponent of its image in a field of Hahn series. In Examples 14.9.19 to 14.9.22, $k = \bar{\mathbb{F}}_p$ and $\ell, \ell_1, \ell_2, \ell_3$ are primes different from $p$, with $\ell_1, \ell_2, \ell_3$ pairwise distinct. For a prime $\ell$ we put $y_\ell = \sum_{i \ge 1} u^{1 - \ell^{-i}}$, the series of Example 3.46.17. That example shows that $y_\ell$ is transcendental over $k(u)$ and $\nu(k(u, y_\ell)^\times) = \mathbb{Z}[1/\ell]$. For a subgroup $G \subseteq \mathbb{R}$, the Hahn series with exponents in $G$ and a well ordered support form a subfield $k((u^G))$ of $k((u^\mathbb{R}))$, with residue field $k$. So a subfield that is generated by series with exponents in $G$ has its values in $G$ and its residue field $k$.

**Example 14.9.18 (the complete case in both cells).** The valuation of Example 13.8.8 on $k(x, y, z, w)$, with $x \mapsto t$ and $y, z, w$ mapped to power series in $tk[[t]]$, is in the cell $(1, 3)$ with $\Gamma = \mathbb{Z}$. It is in the complete case, so it is not in $\mathcal{K}_3(k)$. The valuation of Example 13.8.9 on $k(x_1, x_2, y_1, y_2)$ is in the cell $(2, 2)$ with $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, and it is in the complete case. Both have local uniformization by [KK09, Theorem 1.5]. Both are also in $\mathcal{D}_3$ (Exercise 1). So $\mathcal{D}_3$ meets the complete case.

Status: elementary, given Examples 13.8.8 and 13.8.9.

Lean: this example is not in Lean.

**Example 14.9.19 (the cell $(1, 3)$, part 1, in $\mathcal{D}_3$).** Let $F = k(u, y_\ell, \varphi_1, \varphi_2)$ be the field of Example 13.10.9, with $\varphi_1, \varphi_2 \in k[[u]]$. Map $x \mapsto u$, $y \mapsto y_\ell$, $z \mapsto \varphi_1$, $w \mapsto \varphi_2$. Example 13.10.9 shows that $\operatorname{trdeg}_k F = 4$, $\mathbb{Z}[1/\ell] \subseteq \Gamma \subseteq \mathbb{Q}$, and $(F, \nu)$ is in part 1 of K3. Take $E = k(u, y_\ell, \varphi_1)$ and $t = \varphi_2$. Write $\varphi_2 = \sum_{j \ge 0} c_ju^j$. The partial sums lie in $k[u] \subseteq E$, and $\nu(\varphi_2 - \sum_{j < N} c_ju^j) \ge N$. So $t \in \bar E$. By the choice of $\varphi_2$, $t$ is transcendental over $E$, and $F = E(t)$. So $(E, t)$ is a witness, the pair is in the sub-case 1.D, and Lemma 14.9.4 gives M($F$) and local uniformization. Section 13.10 names no case of its table for this valuation. Lemma 14.9.4 covers it, with the status of Lemma 14.9.4.

Status: a result of this project, with the status of Lemma 14.9.4.

Lean: this example is not in Lean.

**Example 14.9.20 (the cell $(1, 3)$, part 1, not known to be in $\mathcal{D}_3$).** Let $F = k(u, y_{\ell_1}, y_{\ell_2}, y_{\ell_3}) \subseteq k((u^\mathbb{Q}))$. Put $F_0 = k(u)$ and $F_j = F_{j-1}(y_{\ell_j})$, and let $N_j = \ell_1 \cdots \ell_j$, with $N_0 = 1$.

We show that $y_{\ell_j}$ is transcendental over $F_{j-1}$ for $j = 1, 2, 3$. For $j = 1$ this is Example 3.46.17. Let $j \ge 2$. The field $F_{j-1}$ is generated by series with exponents in $\mathbb{Z}[1/N_{j-1}]$, so $\Gamma_{F_{j-1}} \subseteq \mathbb{Z}[1/N_{j-1}]$. The group $\Gamma_{F_j}$ contains $\nu(k(u, y_{\ell_j})^\times) = \mathbb{Z}[1/\ell_j]$. For $1 \le i < i'$ the difference $\ell_j^{-i} - \ell_j^{-i'} = (\ell_j^{i'-i} - 1)/\ell_j^{i'}$ has a numerator prime to $\ell_j$, so it is not in $\mathbb{Z}[1/N_{j-1}]$. So the classes of $\ell_j^{-i}$, $i \ge 1$, in $\Gamma_{F_j}/\Gamma_{F_{j-1}}$ are pairwise distinct, and $\Gamma_{F_j}/\Gamma_{F_{j-1}}$ is infinite. If $y_{\ell_j}$ were algebraic over $F_{j-1}$, then $F_j/F_{j-1}$ would be finite, and $(\Gamma_{F_j} : \Gamma_{F_{j-1}}) \le [F_j : F_{j-1}]$ (Proposition 11.2.6, part 1, or [Kuh-book]). This is false. So $\operatorname{trdeg}_k F = 4$.

The group $\Gamma$ lies in $\mathbb{Z}[1/N_3]$ and contains $\mathbb{Z}[1/\ell_1] + \mathbb{Z}[1/\ell_2] + \mathbb{Z}[1/\ell_3]$. For coprime integers $a, b \ge 1$, $\mathbb{Z}[1/a] + \mathbb{Z}[1/b] = \mathbb{Z}[1/(ab)]$ (Exercise 5). So $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$. Then $r = 1$, $\nu$ has rank one, $\Gamma$ is not finitely generated, and the residue field is $k$. By Lemma 14.9.2, part 3, $(F, \nu)$ is in $\mathcal{K}_3(k)$, in part 1.

We do not know whether $(F, \nu) \in \mathcal{D}_3$. The first candidate fails: for $E = F_2 = k(u, y_{\ell_1}, y_{\ell_2})$ and $t = y_{\ell_3}$ we have $\Gamma_E \subseteq \mathbb{Z}[1/N_2] \ne \Gamma$, so by Lemma 14.9.4, part 2, $(E, t)$ is not a witness. The same holds for each $E$ generated by $u$ and two of the three series. So this valuation is in the class of K3.a unless some other witness exists. It is a test case for K3.a. Section 14.14 shows that the value group is not the obstruction for all candidates: $E = k(u, y_{\ell_1}, y_{\ell_2} + y_{\ell_3})$ has $\Gamma_E = \Gamma$ and $F = E(y_{\ell_3})$ (Corollary 14.14.5). The pair is in $\mathcal{D}_3$ if the approximation type of $y_{\ell_3}$ over this $E$ is transcendental, and otherwise $E^h$ is not algebraically maximal (Theorem 14.14.7). We do not know which case holds.

Status: elementary, given Example 3.46.17 and Lemma 14.9.4, part 2.

Lean: this example is not in Lean.

**Example 14.9.21 (the cell $(2, 2)$, part 2, in $\mathcal{D}_3$).** Let $G = \mathbb{Q} + \mathbb{Q}\sqrt 2 \subseteq \mathbb{R}$, and work in $k((u^G))$. Put $v = u^{\sqrt 2}$ and $E = k(u, v, y_\ell)$. The monomials $u^av^b$ have the pairwise distinct values $a + b\sqrt 2$, so $u, v$ are algebraically independent over $k$ and $\nu(k(u, v)^\times) = \mathbb{Z} + \mathbb{Z}\sqrt 2$ (the paragraph after Definition 8.1.1). The group $\nu(E^\times)$ contains $\mathbb{Z}[1/\ell]$, and the numbers $\ell^{-i}$, $i \ge 1$, are pairwise distinct modulo $\mathbb{Z} + \mathbb{Z}\sqrt 2$. As in Example 14.9.20, $y_\ell$ is transcendental over $k(u, v)$. So $\operatorname{trdeg}_k E = 3$. The field $k$ is countable, so the algebraic closure of $E$ in $k((u^G))$ is countable, and $k[[u]]$ is not. Choose $\varphi \in k[[u]]$ transcendental over $E$, and let $F = E(\varphi)$. Map $x \mapsto u$, $y \mapsto v$, $z \mapsto y_\ell$, $w \mapsto \varphi$.

Then $\operatorname{trdeg}_k F = 4$, $\Gamma \subseteq G$, and $\Gamma \supseteq \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2$. So $r = 2$. The group $\Gamma$ is not finitely generated, because its subgroup $\mathbb{Z}[1/\ell]$ is not, and a subgroup of a finitely generated abelian group is finitely generated. The residue field is $k$, and the rank is one. By Lemma 14.9.2, part 3, $(F, \nu)$ is in part 2 of K3, in the cell $(2, 2)$. As in Example 14.9.19, $\varphi \in \overline{k(u)} \subseteq \bar E$, so $(E, \varphi)$ is a witness. The pair is in the sub-case 2.D, and Lemma 14.9.4 gives local uniformization.

Status: a result of this project, with the status of Lemma 14.9.4. The facts on the field are elementary, given Example 3.46.17.

Lean: this example is not in Lean.

**Example 14.9.22 (the cell $(2, 2)$, part 2, not known to be in $\mathcal{D}_3$).** In $k((u^G))$ as in Example 14.9.21, let $F = k(u, v, y_{\ell_1}, y_{\ell_2})$ with $v = u^{\sqrt 2}$. Map $x \mapsto u$, $y \mapsto v$, $z \mapsto y_{\ell_1}$, $w \mapsto y_{\ell_2}$. As in Example 14.9.20, with $\mathbb{Z}[1/N] + \mathbb{Z}\sqrt 2$ in place of $\mathbb{Z}[1/N]$: the field $k(u, v, y_{\ell_1})$ has values in $\mathbb{Z}[1/\ell_1] + \mathbb{Z}\sqrt 2$, and for $i < i'$ the rational number $\ell_2^{-i} - \ell_2^{-i'}$ is not in this group, because its rational part would have to lie in $\mathbb{Z}[1/\ell_1]$. So $y_{\ell_1}$ is transcendental over $k(u, v)$, $y_{\ell_2}$ is transcendental over $k(u, v, y_{\ell_1})$, and $\operatorname{trdeg}_k F = 4$. The group is $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$, with $r = 2$, and it is not finitely generated. The pair is in part 2 of K3.

The first candidate witness $E = k(u, v, y_{\ell_1})$ with $t = y_{\ell_2}$ fails, because $\Gamma_E \subseteq \mathbb{Z}[1/\ell_1] + \mathbb{Z}\sqrt 2 \ne \Gamma$ (Lemma 14.9.4, part 2). We do not know whether another witness exists. So this valuation is in the class of K3.b unless it is in $\mathcal{D}_3$. It is a test case for K3.b. As for Example 14.9.20, Section 14.14 gives the candidate $E = k(u, v, y_{\ell_1} + y_{\ell_2})$ with $\Gamma_E = \Gamma$ and $t = y_{\ell_2}$ (Corollary 14.14.5), and the question is again the approximation type of $t$ over $E$. Section 14.18 shows that this $E$ and the fields $E_n = k(u^{\ell_2^{-n}}, v, y_{\ell_1})$ satisfy the hypotheses of Theorem 5.1.1 (Proposition 14.18.8), and that DM for $F(u^{\ell_2^{-n}})$ would give local uniformization of this valuation (Corollary 14.18.7). It does not decide the approximation type.

Status: elementary, given Example 3.46.17 and Lemma 14.9.4, part 2.

Lean: this example is not in Lean.

**Example 14.9.23 (the cell $(2, 2)$ with $\Gamma \cong \mathbb{Z}^2$).** First, let $E_2 = k(x_1, x_2, t_1, t_2)$ be the field of Example 8.1.7, with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$, $\lambda = 1$ and $t_2 \in \bar E_1$, where $E_1 = k(x_1, x_2, t_1)$. Then $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2 \cong \mathbb{Z}^2$, and the pair is in the cell $(2, 2)$. Since $\lambda < \infty$, we do not know whether it is in the complete case (Remark 8.1.6). So it is in the complete case or in part 3, and we cannot say which. In both cases it has local uniformization: by Theorem 8.1.2, which is proved in Lean, and also by Lemma 14.9.4 with the witness $(E_1, t_2)$, since $t_2$ is transcendental over $E_1$ and $E_2 = E_1(t_2)$. If it is in part 3, it is in the sub-case 3.D.

Second, let $F = k(x_1, x_2, t_1, t_2)$ be a field of Example 13.11.13, with the data of Target T5, $m = 2$ and both distances finite. It is in the complete case or in part 3. If $t_2$ has the transcendental type over $k(x, t_1)$, the data are in cell 2, and the pair is in $\mathcal{D}_3$ (Proposition 14.9.7, part 2). If the data are in cell 3, the same holds. If the data are in cell 4 and not in the class (O), the pair is in $\mathcal{T}_5$ with $K = F$ (Theorem 9.10.16, part 1). If the data are in (O) and the pair is not in the complete case, it is in the class of K3.c, unless it is in $\mathcal{D}_3$ or has another T5 field. We do not know which case holds.

Status: elementary, given Examples 8.1.7 and 13.11.13, with the status of the cited results.

Lean: the first field is a case of `Singularity.T4Final.localUniformization_dimFour`. The second is not in Lean.

### Exercises

1. Show that the pairs of Examples 13.8.8 and 13.8.9 are in $\mathcal{D}_3$, and give a witness for each. Hint: the last generator maps to a power series in $tk[[t]]$, which lies in the closure of $k(x)$ or of $k(x_1)$, as in Example 14.9.19.
2. In Example 14.9.20, show that no subfield $E \subseteq k(u, y_{\ell_1}, y_{\ell_2})$ with $\operatorname{trdeg}_k E = 3$ is the first entry of a witness. Hint: Lemma 14.9.4, part 2, and the bound $\Gamma_E \subseteq \mathbb{Z}[1/(\ell_1\ell_2)]$.
3. Write the Lean statement of Lemma 14.9.4, part 1, for a pCs indexed by $\mathbb{N}$, with M($E$) as a hypothesis in place of Theorem 3.48.7. Name the declarations whose composite proves it. Hint: `Singularity.T9Tower.hasPropertyM_adjoin_insert` gives M($E(t)$) as an intermediate field, and `Singularity.T9Tower.hasPropertyM_of_le_henselization` gives M($F$) and local uniformization from $F \subseteq h(E(t))$.
4. Let $(F, x, t_1)$ be in the setting of Target T4 with $m = 3$ and $s = 1$. Show that $(F, \nu)$ is in the cell $(3, 1)$ with $\Gamma \cong \mathbb{Z}^3$, so it is outside both kernels K2 and K3. Hint: Theorem 8.1.2, part 1, and Target T1 (Theorem 4.1.1).
5. Let $a, b \ge 1$ be coprime integers. Prove that $\mathbb{Z}[1/a] + \mathbb{Z}[1/b] = \mathbb{Z}[1/(ab)]$. Hint: write $\alpha a + \beta b = 1$, so $1/(ab)^n = (\alpha a + \beta b)^{2n}/(ab)^n$, and expand.
6. Let $(E, t)$ be a witness for $(F, \nu)$. Show that $h(F) = h(E(t))$. Hint: Lemma 8.2.5, part 4.
7. Show that the class $\mathcal{D}_3$ is closed under the step $F \subseteq F'$ for each finite extension $F'$ of $F$ inside $h(F)$. Hint: Proposition 14.9.7, part 3.

### What this section does not prove

- It does not prove kernel K3, and it does not prove K3.a, K3.b or K3.c. It does not prove Target T0.
- It does not show that the class of K3.a, of K3.b or of K3.c is not empty. No valuation is known to lie in part 3 of K3, so the class of K3.c may be empty.
- It does not show that the pairs of Examples 14.9.20 and 14.9.22 lie outside $\mathcal{D}_3$.
- It does not prove that K3 gives T5-R in cell 4, IGU(2) or GR(2).
- It does not decide whether a pair in the setting of Target T4 lies outside the complete case (Remark 8.1.6).
- Lemma 14.9.4 rests on Theorems 3.48.7 and 3.58.7, which have no outside reading. The section does not put Lemma 14.9.4 into Lean, and Theorem 3.48.7 is not in Lean.
- It does not prove a case of T7$^{\mathrm{rc}}$ in a class that meets K3.

### Status

- Definitions 14.9.1, 14.9.3, 14.9.5 and 14.9.8: definitions. Definition 14.9.1 is the class of Conjecture 14.4.6 with its parameters.
- Lemma 14.9.2: elementary, given Propositions 13.11.5 and 13.8.3. Part 3 is in Lean.
- Lemma 14.9.4: a result of this project, with the cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] through Theorem 3.48.7. No outside reading. Not in Lean as one statement; the steps other than Theorem 3.48.7 are on main.
- Proposition 14.9.6: a result of this project, given Theorem 9.7.2 and Theorem 9.10.16, part 1. No outside reading. Not in Lean.
- Proposition 14.9.7: elementary, given Theorem 8.1.2 and Proposition 9.2.1. Not in Lean.
- K3.a, K3.b and K3.c: open for each prime $p$.
- Theorem 14.9.9 and Corollary 14.9.11: results of this project, given Lemma 14.9.4 and Proposition 14.9.6. They prove no case of K3 beyond those two results, because their hypotheses are open.
- Proposition 14.9.10: elementary.
- Propositions 14.9.12, 14.9.13 and 14.9.14: results of this project with the status of the results they cite. Parts 3 and 4 of Proposition 14.9.14 are conditional on open statements.
- Lemma 14.9.15 and Corollary 14.9.16: proved here, from Theorem 11.1.5 [Tem13] and, in Corollary 14.9.16, part 3, [KK09, Theorem 1.5]. Not in Lean in this form.
- Examples 14.9.18 to 14.9.23: elementary, given the cited examples; the claims of local uniformization have the status of Lemma 14.9.4 or Theorem 8.1.2.

### Notes and references

The step of transcendental type is the form, for the property M, of a known step in the work of Knaf and Kuhlmann on immediate transcendental extensions [KK09, Lemma 3.9]; see the status of Theorem 3.58.7. The property M in transcendence degree at most 3 rests on the resolution theorems of Cossart and Piltant and of Cossart, Jannsen and Saito (Theorem 3.48.7). Lemma 14.9.4 puts the two together. We did not search the literature for its cases of local uniformization. The reduction of Target T7 to local uniformization uses the theorem of Temkin. The obstacle of algebraic type goes back to Kaplansky's theorem on immediate algebraic extensions.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Cited: Theorem 1.5, the complete case, in Corollary 14.9.16 and Example 14.9.18; Lemma 3.9, for comparison in the notes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, in Lemma 14.9.4.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020, arXiv 0905.2191. Used: Corollary 0.4, through Theorem 3.48.7, in Lemma 14.9.4.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 11.1.5, in Lemma 14.9.15.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303 to 321. Cited: Theorem 3, through Remark 13.11.6, for the obstacle of algebraic type.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the bound of the index of value groups in a finite extension, in Example 14.9.20, as an alternative to Proposition 11.2.6.
- Handbook sections: Section 3.45 (the property M), Section 3.48 (Theorem 3.48.7), Sections 3.58 and 3.59 (the steps of transcendental and algebraic type, Proposition 3.59.25), Chapter 8 (Target T4), Chapter 9 (Target T5, Theorem 9.7.2), Chapter 10 (Target T9), Chapter 11 (Target T7, Sections 11.1, 11.2, 11.9 and 11.31), Chapter 13 (Sections 13.8, 13.10 and 13.11), and Sections 14.4 and 14.8.
