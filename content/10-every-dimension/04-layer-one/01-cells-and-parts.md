---
title: "Cells and parts"
nodes: []
sources: [Abh56, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Cells and parts

This section sets up the bookkeeping of Layer I in each dimension $m$. A valuation of rank one with residue field $k$ lies in a cell $(r, s)$, given by its rational rank $r$ and the number $s = m - r$. Each cell splits into parts by two properties of the value group and of the field: the group is finitely generated or not, and the valued field is in the complete case or not. The main statement is the trichotomy (Theorem 4.1.8): for $s \ge 2$ each valuation lies in exactly one of three parts, the complete part, the part $\mathrm{Z}(r, s)$ and the part $\mathrm{N}(r, s)$. The material is Volume 9, Sections 13.1, 13.8, 13.9 and 14.11, written here for each dimension $m$ and in one place. Section 4.2 counts the parts, Section 4.3 gives the parts that are proved, and Section 4.4 treats the parts that are open.

### Setting

In this chapter $p$ is a prime and $k$ is an algebraically closed field of characteristic $p$. A function field $F/k$ is a finitely generated field extension of $k$, and $m = \operatorname{trdeg}_k F$ is its dimension. A valuation $\nu$ of $F/k$ is a valuation of $F$ that is trivial on $k$. We write $\Gamma = \nu(F^\times)$ for its value group, $\kappa_\nu$ for its residue field, $d = \operatorname{trdeg}_k \kappa_\nu$, and $r = \dim_{\mathbb{Q}} (\Gamma \otimes_{\mathbb{Z}} \mathbb{Q})$ for its rational rank. If $\nu$ has rank one, we take $\Gamma \subseteq \mathbb{R}$, and we write $\mathbb{Q}\Gamma$ for the $\mathbb{Q}$-linear span of $\Gamma$ in $\mathbb{R}$. "Local uniformization" for $\nu$ is Volume 9, Definition 13.1.1: there is a model of $F/k$ on which the center of $\nu$ is a regular point. The Abhyankar inequality says $r + d \le m$, and the rank of $\nu$ is at most $r$ [Abh56, Theorem 1] (Volume 9, Proposition 13.1.3). The valuation is an *Abhyankar valuation* if $r + d = m$.

### Cells

**Definition 4.1.1 (the cells).** Let $F/k$ be a function field of dimension $m$. For integers $r, s \ge 0$, the *cell* $(r, s)$ of $F/k$ is the class of the valuations $\nu$ of $F/k$ of rank one with $d = 0$, rational rank $r$ and $s = m - r$.

Status: a definition. It is Volume 9, Definition 13.1.4, for each dimension $m$.

Lean: a cell is the data of the Lean statement `Singularity.LocalUniformizationCellAlgClosed p r s`, which asks for local uniformization of each valuation of rank one with residue field $k$ and rational rank $r$ on a function field of transcendence degree $r + s$ over an algebraically closed field $k$ of characteristic $p$.

**Lemma 4.1.2 (the cells of dimension $m$).** Let $F/k$ be a function field of dimension $m \ge 1$, and let $\nu$ be a valuation of $F/k$ of rank one with $d = 0$.

1. The residue field $\kappa_\nu$ is $k$.
2. The rational rank satisfies $1 \le r \le m$, and $\nu$ lies in the cell $(r, m - r)$ and in no other cell.
3. The cell $(m, 0)$ is the class of the Abhyankar valuations of rank one with $d = 0$.

So the cells of dimension $m$ are the $m$ cells $(m, 0), (m - 1, 1), \dots, (1, m - 1)$.

Status: proved, elementary given the Abhyankar inequality (cited). It is Volume 9, Lemma 13.1.5 and Remark 13.1.6.

Lean: this statement is not in Lean as one statement.

*Proof.* 1. Since $d = 0$, each element of $\kappa_\nu$ is algebraic over the image of $k$. The residue map is injective on $k$, because $\nu$ is trivial on $k$. So the image of $k$ is an algebraically closed subfield of $\kappa_\nu$ over which $\kappa_\nu$ is algebraic. So $\kappa_\nu = k$.

2. Since $\nu$ has rank one, $\Gamma \ne 0$. The group $\Gamma$ is torsion free, so $\Gamma \otimes \mathbb{Q} \ne 0$ and $r \ge 1$. The Abhyankar inequality with $d = 0$ gives $r \le m$. The pair $(r, s)$ of the cell of $\nu$ is fixed by $\nu$ and $m$, so $\nu$ lies in exactly one cell.

3. With $d = 0$ the equation $r + d = m$ is $r = m$. $\square$

### The invariant e and groups of finite rational rank

**Definition 4.1.3 (the invariant $e$).** Let $G$ be a torsion free abelian group. We write $e(G) = \dim_{\mathbb{F}_p} G/pG$, an element of $\{0, 1, 2, \dots\} \cup \{\infty\}$.

Status: a definition, as in Volume 9, Section 13.9.

**Lemma 4.1.4 (groups of finite rational rank).** Let $G$ be a torsion free abelian group of finite rational rank $r$.

1. $e(G) \le r$.
2. $G$ is finitely generated if and only if $G \cong \mathbb{Z}^r$.
3. If $G \cong \mathbb{Z}^r$, then $e(G) = r$.

Status: proved, elementary. It is Volume 9, Lemma 13.9.1.

Lean: this statement is not in Lean as one statement.

*Proof.* 1. Let $g_1, \dots, g_{r + 1} \in G$. Their images in the $\mathbb{Q}$-vector space $G \otimes \mathbb{Q}$ of dimension $r$ are linearly dependent. Clear the denominators of a relation: there are integers $n_1, \dots, n_{r + 1}$, not all 0, with $\sum_i n_i (g_i \otimes 1) = 0$. Since $G$ is torsion free, the map $G \to G \otimes \mathbb{Q}$ is injective, so $\sum_i n_i g_i = 0$ in $G$. Divide the $n_i$ by their greatest common divisor, so that not all $n_i$ are divisible by $p$. Then the images of the $n_i$ in $\mathbb{F}_p$ give a nontrivial relation among the images of the $g_i$ in $G/pG$. So any $r + 1$ elements of $G/pG$ are linearly dependent over $\mathbb{F}_p$, and $e(G) \le r$.

2. A finitely generated torsion free abelian group is free, by the structure theorem for finitely generated abelian groups. A free group $\mathbb{Z}^a$ has rational rank $a$, so $a = r$. The converse is clear.

3. $\mathbb{Z}^r / p\mathbb{Z}^r \cong \mathbb{F}_p^r$. $\square$

For a group that is not finitely generated, $e(G)$ can take each value from $0$ to $r$. For example $e(\mathbb{Z}[1/p]) = 0$, because $p$ is a unit in $\mathbb{Z}[1/p]$, and $e(\mathbb{Z}[1/\ell]) = 1$ for a prime $\ell \ne p$, because $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell] \cong \mathbb{Z}/p\mathbb{Z}$.

### The complete case

**Definition 4.1.5 (the complete case).** Let $\nu$ be a valuation of $F/k$. The valued field $(F, \nu)$ is in the *complete case* if there is a subfield $F_0$ of $F$ that contains $k$, such that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$ and $F_0$ is dense in $F$ for the topology of $\nu$.

Status: a definition. It is Volume 9, Definition 13.8.1. A subfield of $F$ that contains $k$ is finitely generated over $k$, so $F_0$ is a function field.

Lean: `Singularity.IsCompleteCase`, a definition in the module `T6Statements`.

Dense means: for each $a \in F$ and each $\gamma \in \Gamma$ there is $b \in F_0$ with $\nu(a - b) > \gamma$. The name comes from the case of discrete valuations: then $F$ lies in the completion of $F_0$.

**Proposition 4.1.6 (the value group in the complete case).** Let $\nu$ be a valuation of $F/k$ of rank one with $d = 0$ and rational rank $r$.

1. If $(F, \nu)$ is in the complete case with the subfield $F_0$, then $\nu(F_0^\times) = \Gamma$, and $\Gamma \cong \mathbb{Z}^r$.
2. If $r = 1$ and $\Gamma \cong \mathbb{Z}$, then $(F, \nu)$ is in the complete case, with $F_0 = k(t)$ for each $t \in F$ with $\nu(t)$ a generator of $\Gamma$.

Status: proved here. It is Volume 9, Proposition 13.8.3, parts 1 and 3, a result of this project that is elementary and that we do not claim as new. Part 1 uses that an Abhyankar valuation of a function field has a finitely generated value group (Volume 3, Corollary 2.2.4).

Lean: in `Singularity/Valuation/T6CompleteCase.lean`. Part 1 is `Singularity.IsCompleteCase.finite_free` and `Singularity.IsCompleteCase.exists_valueGroup_linearEquiv`. Part 2 is `Singularity.T6CompleteCase.isCompleteCase_of_rationalRank_eq_one_of_finite`, and `Singularity.T6CompleteCase.isCompleteCase_iff_finite_of_rationalRank_eq_one` joins the two parts for $r = 1$ (tamnd/singularity-lean#716).

*Proof.* 1. Let $a \in F^\times$. Since $F_0$ is dense, there is $b \in F_0$ with $\nu(a - b) > \nu(a)$. Then $b \ne 0$ and $\nu(b) = \nu(a)$. So $\nu(F_0^\times) = \Gamma$. The valuation $\nu|_{F_0}$ is an Abhyankar valuation of the function field $F_0/k$, so its value group is finitely generated (Volume 3, Corollary 2.2.4). So $\Gamma$ is finitely generated, and $\Gamma \cong \mathbb{Z}^r$ by Lemma 4.1.4, part 2.

2. Normalize $\nu(t) = 1$, so $\Gamma = \mathbb{Z}$. On $k(t)$ the valuation is the $t$-adic valuation: it has the value group $\mathbb{Z}$ and $d = 0$, so it is an Abhyankar valuation of $k(t)/k$. It remains to show that $k(t)$ is dense in $F$. Let $\phi \in F^\times$ with $\nu(\phi) = a$. The element $\phi t^{-a}$ has value 0, and its residue is some $c \in k^\times$, by Lemma 4.1.2, part 1. So $\nu(\phi - ct^a) > a$, and so $\nu(\phi - ct^a) \ge a + 1$, since $\Gamma = \mathbb{Z}$. Repeat with $\phi - ct^a$ in place of $\phi$. After $N$ steps we get a Laurent polynomial $P_N \in k[t, t^{-1}]$ with $\phi = P_N$ or $\nu(\phi - P_N) \ge a + N$. So $k(t)$ is dense in $F$. $\square$

The proof of part 2 uses $\Gamma = \mathbb{Z}$ in one place: a value larger than $a$ is at least $a + 1$. For $\Gamma \cong \mathbb{Z}^r$ with $r \ge 2$ the values above $a$ have no smallest element, the same process can stop at a finite limit, and the complete case can fail. Volume 9, Proposition 13.8.3, part 2, makes this precise with the distance of an element to the monomial subfield $k(x_1, \dots, x_r)$.

### The parts of a cell

**Definition 4.1.7 (the parts of a cell).** Let $F/k$ be a function field of dimension $m \ge 2$, and let $\nu$ be in the cell $(r, s)$, so $s = m - r$.

1. If $s = 0$, then $\nu$ is in the *Abhyankar part*. It is the whole cell $(m, 0)$.
2. If $s = 1$, then $\nu$ is in the *finitely generated part* if $\Gamma$ is finitely generated, in the *tame part* if $\Gamma$ is not finitely generated and $e(\Gamma) = m - 1$, and in the *wild part* if $\Gamma$ is not finitely generated and $e(\Gamma) < m - 1$.
3. If $s \ge 2$, then $\nu$ is in the *complete part* if $(F, \nu)$ is in the complete case, in the part $\mathrm{Z}(r, s)$ if $\Gamma \cong \mathbb{Z}^r$ and $(F, \nu)$ is not in the complete case, and in the part $\mathrm{N}(r, s)$ if $\Gamma$ is not finitely generated.

Status: a definition. It is Volume 9, Definition 14.11.1. The letter Z stands for $\mathbb{Z}^r$, and the letter N for "not finitely generated".

Lean: the parts of a cell with $s \ge 2$ are `Singularity.General.IsCompletePart`, `Singularity.General.IsPartZ` and `Singularity.General.IsPartN`, in `Singularity/General/G4LayerI/Parts.lean` (issue G4-2, tamnd/singularity-lean#1262, merged in tamnd/singularity-lean#1264, in Release 0.10.31 of singularity-lean). Local uniformization on them is `Singularity.General.LocalUniformizationPartZ p r s` and `Singularity.General.LocalUniformizationPartN p r s`. The parts with $s \le 1$ have no names. Local uniformization on them is stated as follows: the finitely generated, tame and wild parts of $(m - 1, 1)$ are `Singularity.LocalUniformizationDefectOneFinitelyGenerated p (m - 1)`, `Singularity.LocalUniformizationTameCorankOne p (m - 1)` and `Singularity.LocalUniformizationWildCorankOne p (m - 1)`. The parts $\mathrm{Z}(r, s)$ and $\mathrm{N}(r, s)$ together are `Singularity.LocalUniformizationNotCompleteCell p r s`. The complete parts are in `Singularity.LocalUniformizationCompleteCase p`.

**Theorem 4.1.8 (the trichotomy).** Let $F/k$ be a function field of dimension $m \ge 2$, and let $\nu$ be in the cell $(r, s)$.

1. The valuation $\nu$ lies in exactly one part of its cell.
2. Let $s \ge 2$. Exactly one of these holds: $(F, \nu)$ is in the complete case; $\Gamma \cong \mathbb{Z}^r$ and $(F, \nu)$ is not in the complete case; $\Gamma$ is not finitely generated.
3. The part $\mathrm{Z}(1, m - 1)$ is empty. So for $m \ge 3$ the cell $(1, m - 1)$ is the union of its complete part and $\mathrm{N}(1, m - 1)$.
4. A valuation of $\mathrm{N}(r, s)$ is not in the complete case.

Status: proved, elementary given Lemma 4.1.4 and Proposition 4.1.6. It is Volume 9, Lemma 14.11.2, parts 1 and 2.

Lean: part 1 is `Singularity.General.trichotomy_of_inCell` and part 2 is `Singularity.General.not_isPartZ_one`, in `Singularity/General/G4LayerI/Parts.lean` (issue G4-2, tamnd/singularity-lean#1262, merged in tamnd/singularity-lean#1264, in Release 0.10.31 of singularity-lean). Part 4 is `Singularity.General.IsPartN.not_isCompleteCase`. For $r = 1$, part 3 is `Singularity.T6CompleteCase.isCompleteCase_iff_finite_of_rationalRank_eq_one`.

*Proof.* 4. If $(F, \nu)$ is in the complete case, then $\Gamma \cong \mathbb{Z}^r$ by Proposition 4.1.6, part 1, so $\Gamma$ is finitely generated. A valuation of $\mathrm{N}(r, s)$ has a group that is not finitely generated, so it is not in the complete case.

2. By Lemma 4.1.4, part 2, $\Gamma$ is finitely generated if and only if $\Gamma \cong \mathbb{Z}^r$. So either $\Gamma \cong \mathbb{Z}^r$ or $\Gamma$ is not finitely generated, and not both. In the first case, $(F, \nu)$ is in the complete case or not. In the second case, $(F, \nu)$ is not in the complete case, by part 4. So exactly one of the three statements holds.

1. For $s = 0$ the cell has one part. For $s = 1$, $r = m - 1$. If $\Gamma$ is finitely generated, $\nu$ is in the finitely generated part and in no other. If not, $e(\Gamma) \le m - 1$ by Lemma 4.1.4, part 1, so either $e(\Gamma) = m - 1$ or $e(\Gamma) < m - 1$, and $\nu$ lies in exactly one of the tame part and the wild part. For $s \ge 2$ the three statements of part 2 are the definitions of the three parts.

3. Let $r = 1$ and $\Gamma \cong \mathbb{Z}$. Proposition 4.1.6, part 2, puts $(F, \nu)$ in the complete case. So no valuation lies in $\mathrm{Z}(1, m - 1)$. For $m \ge 3$, $s = m - 1 \ge 2$, and part 2 gives the second claim. $\square$

The trichotomy needs both facts on the complete case. Part 1 of Proposition 4.1.6 separates the complete part from the parts $\mathrm{N}$. Part 2 empties $\mathrm{Z}(1, m - 1)$. Nothing of this kind is known for $r \ge 2$: for $r \ge 2$ and $s \ge 2$ we know no valuation in $\mathrm{Z}(r, s)$, and we know no test that decides whether a valued field with $\Gamma \cong \mathbb{Z}^r$ is in the complete case (Volume 9, Section 14.11, the paragraph after Proposition 14.11.4).

### Examples

**Example 4.1.9 (a monomial valuation in the cell $(m, 0)$).** Let $F = k(x_1, \dots, x_m)$, and let $\gamma_1, \dots, \gamma_m \in \mathbb{R}$ be linearly independent over $\mathbb{Q}$, for example $\gamma_i = 2^{(i - 1)/m}$. The monomial valuation $\nu(\sum_a c_a x^a) = \min \{ \sum_i a_i \gamma_i : c_a \ne 0 \}$ is a valuation of $F/k$ (Volume 3, Lemma 1.6.1). Distinct exponents $a$ give distinct values, so the residue of a quotient of two polynomials of the same value is a quotient of two coefficients, and $\kappa_\nu = k$. The value group is $\mathbb{Z}\gamma_1 \oplus \dots \oplus \mathbb{Z}\gamma_m$, of rational rank $m$. So $\nu$ is in the cell $(m, 0)$. It is in the complete case with $F_0 = F$.

**Example 4.1.10 (a discrete valuation in the cell $(1, m - 1)$).** Let $m \ge 2$ and $F = k(x, y_1, \dots, y_{m - 1})$. Choose $\varphi_1, \dots, \varphi_{m - 1} \in tk[[t]]$ such that $t, \varphi_1, \dots, \varphi_{m - 1}$ are algebraically independent over $k$ (Exercise 4). The map $x \mapsto t$, $y_j \mapsto \varphi_j$ gives a field embedding $\iota \colon F \to k((t))$, and $\nu = \operatorname{ord}_t \circ \iota$ is a valuation of $F/k$ with $\Gamma = \mathbb{Z}$ and $\kappa_\nu = k$. So $\nu$ is in the cell $(1, m - 1)$. By Proposition 4.1.6, part 2, $(F, \nu)$ is in the complete case with $F_0 = k(x)$. Here the approximations are visible: if $\iota(\phi) = \sum_{j \ge a} c_j t^j$, then $P_N = \sum_{a \le j < N} c_j x^j$ has $\nu(\phi - P_N) \ge N$. For $m = 4$ this is Volume 9, Example 13.8.8. For $m \ge 3$, $\nu$ is in the complete part of the cell $(1, m - 1)$.

**Example 4.1.11 (the complete case in the cell $(2, m - 2)$).** Let $m \ge 4$. Let $L = k((t))$, let $u$ be transcendental over $L$, and give $L(u)$ the monomial valuation $\nu(\sum_j a_j u^j) = \min_j (\operatorname{ord}_t(a_j) + j\sqrt 2)$. Its value group is $G = \mathbb{Z} + \mathbb{Z}\sqrt 2$, and its residue field is $k$. Choose $\varphi_1, \dots, \varphi_{m - 2} \in tk[[t]]$ with $t, \varphi_1, \dots, \varphi_{m - 2}$ algebraically independent over $k$, and let $F = k(x_1, x_2, y_1, \dots, y_{m - 2})$ embed in $L(u)$ by $x_1 \mapsto t$, $x_2 \mapsto u$ and $y_j \mapsto \varphi_j$. Then $\nu(F^\times) = G \cong \mathbb{Z}^2$, the rank is one, $\kappa_\nu = k$, and $\nu$ is in the cell $(2, m - 2)$. Each $y_j$ is a limit of polynomials in $x_1$, as in Example 4.1.10, and the limits of elements of $k(x_1, x_2)$ form a subfield of $F$. So $k(x_1, x_2)$ is dense in $F$, and $\nu$ is in the complete part. For $m = 4$ this is Volume 9, Example 13.8.9.

These examples are in complete parts. Section 4.4 gives examples in the parts $\mathrm{N}$. For the parts $\mathrm{Z}(r, s)$ with $r \ge 2$ we have no example.

### Exercises

1. Let $m = 3$. List the cells and the parts of Definition 4.1.7. Show that the parts of the cell $(1, 2)$ are its complete part and $\mathrm{N}(1, 2)$. Hint: Theorem 4.1.8, part 3.
2. Let $G = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2 \subseteq \mathbb{R}$. Compute the rational rank of $G$ and $e(G)$. In which part of the cell $(2, 1)$ is a valuation with this value group? Hint: $e(\mathbb{Z}[1/p]) = 0$.
3. Give a torsion free abelian group $G$ of rational rank $r$ that is not finitely generated and has $e(G) = r$. Hint: take $\mathbb{Z}[1/\ell]^r$ with $\ell \ne p$ a prime.
4. Show that there are $\varphi_1, \dots, \varphi_{m - 1} \in tk[[t]]$ such that $t, \varphi_1, \dots, \varphi_{m - 1}$ are algebraically independent over $k$. Hint: for $k$ countable, the algebraic closure in $k((t))$ of a countable field is countable, and $tk[[t]]$ is not countable. In general, use that $k((t))$ has infinite transcendence degree over $k$ (Volume 9, Section 13.8, Exercise 1).
5. In Example 4.1.10, show that $\nu$ is not an Abhyankar valuation for $m \ge 2$, and that $F/k(x)$ is an immediate extension.
6. In Theorem 4.1.8, part 1, for $s = 1$, why is the case $e(\Gamma) > m - 1$ not needed?

### What this section does not prove

- It does not prove local uniformization for any valuation. Sections 4.3 and 4.4 give the state of each part.
- It does not show that any part $\mathrm{Z}(r, s)$ with $r \ge 2$ and $s \ge 2$ is not empty.
- It gives no test that decides whether a valued field with $\Gamma \cong \mathbb{Z}^r$ and $r \ge 2$ is in the complete case.

### Status

- Definitions 4.1.1, 4.1.3, 4.1.5 and 4.1.7 are definitions.
- Lemmas 4.1.2 and 4.1.4 and Theorem 4.1.8 are proved here, given the Abhyankar inequality [Abh56, Theorem 1] and Proposition 4.1.6.
- Proposition 4.1.6 is proved in Volume 9, Proposition 13.8.3, and in Lean (tamnd/singularity-lean#716). The proof here of part 1 uses that an Abhyankar valuation of a function field has a finitely generated value group (Volume 3, Corollary 2.2.4).
- Examples 4.1.9 to 4.1.11 add no claim beyond the statements that they cite.
- Lean: the parts and the trichotomy are in `Singularity/General/G4LayerI/Parts.lean` (issue G4-2, tamnd/singularity-lean#1262, merged in tamnd/singularity-lean#1264, in Release 0.10.31 of singularity-lean).

### Notes and references

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: Theorem 1, the Abhyankar inequality, in the Setting and in Lemma 4.1.2.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). The complete case of Definition 4.1.5 is the hypothesis of Theorem 1.5 there, as in Volume 9, Section 13.8. Section 4.3 uses it.
- The other inputs are sections of this handbook: Volume 3, Corollary 2.2.4 and Lemma 1.6.1, and Volume 9, Sections 13.1, 13.8, 13.9 and 14.11.
