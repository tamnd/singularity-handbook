---
title: "The Abhyankar cell (n, 0)"
nodes: [SG0000001E, SG0000004D]
sources: [KK05, KK09, Cut20, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Abhyankar cell (n, 0)

The cell $(n, 0)$ is the class of the valuations of rank one with $d = 0$ and rational rank $n = \operatorname{trdeg}_k F$ (Definition 13.1.4). For these valuations the Abhyankar inequality (Proposition 13.1.3) is an equality, so they are Abhyankar valuations. Knaf and Kuhlmann proved local uniformization of Abhyankar valuations when the residue field is separable over $k$ [KK05, Theorem 1.1], and Cutkosky removed this condition [Cut20]. Theorem 13.1.7, case 1, cites [KK05] for the cell $(4, 0)$.

This section gives a proof for the cell $(n, 0)$ over an algebraically closed field that uses only results with written proofs in the handbook. The value group is $\mathbb{Z}^n$ and the residue field is $k$. Choose $x_1, \dots, x_n \in F$ whose values are a basis of the value group. Then $K = k(x)$ carries a monomial valuation, and it has local uniformization (Volume 5, Theorem 2.1.5). The extension $F/K$ is finite and immediate. The henselization of $K$ is algebraically maximal, by the fact (M1) of Section 3.55. So $F$ lies in the henselization of $K$, and local uniformization goes up from $K$ to $F$ along an étale generator (Theorem 3.23.11). This is the plan of Remark 13.1.8 for the Lean proof of the cell $(4, 0)$. The section then states the cases over a perfect field and over each field, with their references, and it shows where the separability of the residue field enters.

### Setting

In this section $k$ is a field of characteristic $p \ge 0$, $F/k$ is a function field of transcendence degree $n \ge 1$, and $\nu$ is a valuation of $F/k$ in the cell $(n, 0)$. So $\nu$ has rank one, $d = \operatorname{trdeg}_k \kappa_\nu = 0$, and the rational rank of $\Gamma = \nu(F^\times)$ is $r = n$. The cell $(0, 0)$ is empty (Lemma 13.1.5), so $n \ge 1$ is no restriction. Rank one means that $\Gamma$ is archimedean, and we fix an embedding of $\Gamma$ in $(\mathbb{R}, +)$ (Definition 3.45.1). Local uniformization is the affine form of Section 13.4. For a subfield $E$ of a henselian valued field $H$ we write $h_H(E)$ for the henselization of $E$ inside $H$ (Lemma 3.52.1). We use the facts (a), (b) and (c) of Section 3.45 on the henselization.

### The invariants of the cell

**Lemma 13.7.1 (the invariants of the cell $(n, 0)$).** Let $\nu$ be in the cell $(n, 0)$. Then $\nu$ is an Abhyankar valuation of $F/k$, $\Gamma \cong \mathbb{Z}^n$ as a group, and $\kappa_\nu$ is a finite extension of $k$. If $k$ is algebraically closed, then $\kappa_\nu = k$.

Status: elementary.

Lean: `Singularity.isAbhyankarValuation_iff_of_cell` (Abhyankar), `Singularity.IsAbhyankarValuation.free_valueGroup` and `Singularity.IsAbhyankarValuation.exists_basis_valueGroup` ($\Gamma \cong \mathbb{Z}^n$), `Singularity.IsAbhyankarValuation.finiteDimensional_residueField` ($\kappa_\nu/k$ finite), `Singularity.surjective_algebraMap_residueField_iff` ($\kappa_\nu = k$).

*Proof.* We have $r + d = n + 0 = n = \operatorname{trdeg}_k F$, so $\nu$ is an Abhyankar valuation. By Volume 3, Corollary 2.2.4, $\Gamma \cong \mathbb{Z}^n$, and $\kappa_\nu$ is finitely generated over $k$. Since $d = 0$, $\kappa_\nu$ is algebraic over $k$. A finitely generated algebraic extension is finite. If $k$ is algebraically closed, then $\kappa_\nu = k$ by Remark 13.1.6. $\square$

### The monomial subfield

**Lemma 13.7.2 (the monomial subfield).** Let $\nu$ be in the cell $(n, 0)$, and let $x_1, \dots, x_n \in F$ be elements whose values $\gamma_i = \nu(x_i)$ are a basis of $\Gamma$. Let $K = k(x_1, \dots, x_n)$. Then:

1. The elements $x_1, \dots, x_n$ are algebraically independent over $k$, and for a nonzero polynomial $f = \sum_\alpha c_\alpha x^\alpha$ with $c_\alpha \in k$ we have $\nu(f) = \min\{\alpha \cdot \gamma : c_\alpha \ne 0\}$. So the restriction of $\nu$ to $K$ is the monomial valuation of $K$ with the weights $\gamma_1, \dots, \gamma_n$ (Volume 5, Definition 2.1.1).
2. The value group of $K$ is $\Gamma$, and the residue field of $K$ is $k$.
3. The extension $F/K$ is finite, with ramification index 1 and residue extension $\kappa_\nu/k$. If $k$ is algebraically closed, then $F/K$ is immediate.
4. The restriction of $\nu$ to $K$ has local uniformization.

Such elements $x_i$ exist, by Lemma 13.7.1.

Node: SG0000004D · Lean: `Singularity.hasLocalUniformization_of_isMonomialValuation`

Status: elementary, with Volume 5, Theorem 2.1.5 for part 4. Part 4 holds over each field $k$.

Lean: `Singularity.IsAbhyankarValuation.exists_isMonomialValuation_comap` (the choice of the monomial subfield with $F/K$ finite), `Singularity.IsMonomialValuation.isAbhyankarValuation`, and `Singularity.hasLocalUniformization_of_isMonomialValuation` (part 4).

*Proof.* 1. For $\alpha \in \mathbb{Z}^n$ put $\alpha \cdot \gamma = \sum_i \alpha_i\gamma_i$. The $\gamma_i$ are a basis of $\Gamma$, so the map $\alpha \mapsto \alpha \cdot \gamma$ is injective. So distinct monomials $x^\alpha$ have distinct values $\nu(x^\alpha) = \alpha \cdot \gamma$, because $\nu(c) = 0$ for $c \in k^\times$. In a finite sum of terms with pairwise distinct values, the value of the sum is the least value of a term. So $\nu(f) = \min\{\alpha \cdot \gamma : c_\alpha \ne 0\}$, which is finite when some $c_\alpha \ne 0$. Then $f \ne 0$ in $F$, so the $x_i$ are algebraically independent. A valuation of $K$ is fixed by its values on polynomials, so $\nu|_K$ is the monomial valuation of Volume 3, Lemma 1.6.1, with the weights $\gamma_i$.

2. By part 1 each value of $K^\times$ lies in $\bigoplus_i \mathbb{Z}\gamma_i = \Gamma$, and each $\gamma_i$ is a value of $K$. For the residue field, let $b = f/g \in K$ with $\nu(b) = 0$, where $f, g$ are nonzero polynomials. Then $\nu(f) = \nu(g) = \beta$. Exactly one monomial $x^\alpha$ has the value $\beta$, so $f = cx^\alpha + f_1$ and $g = c'x^\alpha + g_1$ with $c, c' \in k^\times$ and all terms of $f_1$ and $g_1$ of value greater than $\beta$. Then $b - c/c' = (c'f - cg)/(c'g)$, and $c'f - cg = c'f_1 - cg_1$ has a value greater than $\beta$. So $\nu(b - c/c') > 0$, and the residue of $b$ is $c/c' \in k$.

3. The field $F$ is finitely generated over $k$, so it is finitely generated over $K$. Both $F$ and $K$ have transcendence degree $n$ over $k$, so $F/K$ is algebraic, and hence finite. By part 2 the value groups of $K$ and $F$ are both $\Gamma$, so the ramification index is 1, and the residue extension is $\kappa_\nu/k$. If $k$ is algebraically closed, then $\kappa_\nu = k$ by Lemma 13.7.1, so $F/K$ is immediate.

4. This is Volume 5, Theorem 2.1.5, for the monomial valuation of part 1. Its proof uses the lattice lemma (Volume 5, Lemma 2.1.4), and in rank one the Perron algorithm of Volume 5, Section 2.3, gives the charts explicitly. $\square$

### The fact (M1) in transcendence degree n

The fact (M1) of Section 3.55 says that the henselization of a rational function field with a monomial valuation of rank one is algebraically maximal. Chapter 4 uses it inside a function field of transcendence degree $r + 1$ (the setting of Target T1), with $r$ monomial variables. Here the monomial variables already have the full transcendence degree $n$. The next proposition states (M1) in a form that does not refer to a function field around the monomial field. Its proof checks that no step uses a variable outside $k(z)$.

A valued field $H$ is *algebraically maximal* if it has no proper immediate algebraic extension.

**Proposition 13.7.3 ((M1) with no extra variable).** Let $k$ be an algebraically closed field of characteristic $p \ge 0$. Let $\Omega$ be an algebraically closed field that contains $k$, with a valuation $\nu$ of rank one that is trivial on $k$, with values in $\mathbb{R}$. Let $m \ge 1$, and let $z_1, \dots, z_m \in \Omega^\times$ have values $\nu(z_1), \dots, \nu(z_m)$ that are linearly independent over $\mathbb{Q}$. Let $K_0 = k(z_1, \dots, z_m)$ and $B = h_\Omega(K_0)$. Then $z_1, \dots, z_m$ are algebraically independent over $k$, and $B$ is algebraically maximal. In particular, if $\beta \in \Omega$ is algebraic over $B$ and $B(\beta)/B$ is immediate, then $\beta \in B$.

Status: the statement is known. For $p > 0$ it is Volume 5, Corollary 4.5.6, which uses [Kuh10, Theorem 1.1]. Volume 5, Theorem 4.5.24, gives a second proof of the algebraic maximality without [Kuh10]. That proof is a result of this project, and an outside expert has not read it. The proof below only checks that these results apply with no extra variable.

Lean: `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, for $p$ prime. This is the general form of `Singularity.monomialAlgebraicallyMaximal_holds` (Proposition 4.8.8), and it has no hypothesis on a function field of transcendence degree $r + 1$. The form for a valuation of rank one with a value basis $x$, which the cell $(n, 0)$ uses with $z = x$, is `Singularity.isAlgebraicallyMaximalIn_henselization_of_comap_eq` (tamnd/singularity-lean#728).

*Proof.* Step 1: the model. The values of the $z_i$ are linearly independent over $\mathbb{Q}$, so the proof of Lemma 13.7.2, part 1, applies to them: distinct monomials in the $z_i$ have distinct values. So the $z_i$ are algebraically independent over $k$, and $\nu|_{K_0}$ is the monomial valuation with the weights $\nu(z_i)$, its value group is $\bigoplus_i \mathbb{Z}\nu(z_i)$, and its residue field is $k$. This is the setting of Volume 5, Section 4.5, with $u_i = z_i$. That setting asks for: $k$ algebraically closed, $K_0 = k(u_1, \dots, u_m)$ a rational function field, and a valuation of $K_0$ that is trivial on $k$, with real values $\nu(u_i)$ that are linearly independent over $\mathbb{Q}$. It makes no assumption on a field that contains $K_0$, and $m \ge 1$ is arbitrary.

Step 2: the henselization inside $\Omega$. The field $\Omega$ is algebraically closed, so it is henselian (fact (b), or directly: each polynomial splits). By fact (a) and Lemma 3.52.1, part 3, there is an isomorphism of valued fields $\sigma \colon B \to K_0^h$ over $K_0$, where $K_0^h$ is the henselization of Volume 5, Section 4.5.

Step 3: algebraic maximality of the model. Let $p > 0$. By Volume 5, Corollary 4.5.6, $K_0^h$ is algebraically maximal. Volume 5, Theorem 4.5.24, proves the same claim without [Kuh10]. Let $p = 0$. Then the residue field $k$ has characteristic 0, so each finite extension $L$ of the henselian field $K_0^h$ has defect 1 (Volume 3, Corollary 3.2.2). Since $K_0^h$ is henselian, $\nu$ has exactly one extension to $L$, and $[L : K_0^h] = ef$. If $L/K_0^h$ is immediate, then $e = f = 1$, so $L = K_0^h$. An algebraic extension is the union of its finite subextensions. So in both cases $K_0^h$ is algebraically maximal.

Step 4: the transfer. Let $L/B$ be an immediate algebraic extension of valued fields. Extend $\sigma$ to a field isomorphism $\sigma' \colon L \to L'$ onto a field $L' \supseteq K_0^h$, and give $L'$ the valuation $\nu \circ \sigma'^{-1}$. Then $L'/K_0^h$ is algebraic and immediate, with the same degree as $L/B$. By Step 3, $L' = K_0^h$, so $L = B$. For the last claim take $L = B(\beta)$ with the restriction of the valuation of $\Omega$. $\square$

*Remark (the Lean proof).* The Lean proof of Proposition 4.8.8 transports algebraic maximality from a model in Hahn series. Its four steps use only these facts: $\Omega$ is algebraically closed with a valuation of rank one, $k$ is algebraically closed, and $z$ is algebraically independent over $k$ with free values. None of them uses the function field $K$ of transcendence degree $r + 1$. So the Lean proof gives Proposition 13.7.3 for $p$ prime, in the general form named above. In the cell $(n, 0)$ we apply it with $\Omega$ an algebraic closure of $F$ and $z = x$, so $m = n$. The Lean statement `Singularity.monomialAlgebraicallyMaximal_holds` is stated in the setting of Target T1. The form for the cell $(n, 0)$ is `Singularity.isAlgebraicallyMaximalIn_henselization_of_comap_eq` in `Singularity/Valuation/T1MonomialAlgMax.lean`, proved for $p$ prime (tamnd/singularity-lean#728).

### The field lies in the henselization

**Proposition 13.7.4 (the cell $(n, 0)$ is henselian rational).** Let $k$ be algebraically closed, let $\nu$ be in the cell $(n, 0)$, and let $x_1, \dots, x_n$ and $K = k(x)$ be as in Lemma 13.7.2. Let $\Omega$ be an algebraic closure of $F$ with an extension of $\nu$, and let $K^h = h_\Omega(K)$. Then:

1. $F \subseteq K^h$, and $h_\Omega(F) = K^h$;
2. the extension $F/K$ is finite and separable;
3. $K$ is dense in $F$ (Definition 3.45.4).

Status: a result of this project, from (M1) (Proposition 13.7.3) and (M2) of Section 3.55. The proof is new, and it is not yet in a journal. The statement is close to the known results on henselian rational fields (see the notes), and we do not claim that it is new. An outside expert has not read the proof. For $p > 0$, the inclusion $F \subseteq K^h$ and parts 2 and 3 are proved in Lean as steps of the proof of Theorem 13.7.5 (tamnd/singularity-lean#728, box B6). The equality $h_\Omega(F) = K^h$ is not in Lean.

Lean: `Singularity.T6AbhyankarCell.le_henselization_adjoin` in `Singularity/Valuation/T6AbhyankarCell.lean` (the inclusion $F \subseteq K^h$ of part 1). It takes (M1) and (M2) as hypotheses. `Singularity.T1DescentAssembly.isSeparable_of_le_henselization` (part 2) and `Singularity.T1DescentAssembly.denseSubfield_of_le_henselization` (part 3) derive the other parts from the inclusion. The proof of `Singularity.T6AbhyankarCell.hasLocalUniformization_abhyankar_algClosed` proves the two hypotheses for the cell $(n, 0)$: (M1) is `Singularity.isAlgebraicallyMaximalIn_henselization_of_comap_eq`, for $p$ prime, and (M2) comes from the rank one. So the three parts are proved there with no hypothesis. The T1 forms are `Singularity.T1CompleteCase.completeCase_of_algebraicallyMaximal` (the inclusion in the henselization) and `Singularity.T1HenselizationDense.henselizationDense_holds` ((M2)).

*Proof.* The value group of $\Omega$ is the divisible hull of $\Gamma$, because $\Omega/F$ is algebraic. Each of its elements has a positive multiple in $\Gamma$, so it is archimedean, and $\nu$ has rank one on $\Omega$. So Proposition 13.7.3 applies to $\Omega$ and $z = x$, with $m = n$, and $K^h$ is algebraically maximal.

1. Let $H = h_\Omega(F)$. It is a henselian subfield of $\Omega$ that contains $K$, so $K^h \subseteq H$ by Lemma 3.52.1, part 1. The extension $H/F$ is immediate, by fact (a) and Lemma 3.52.1, part 3. The extension $F/K$ is immediate, by Lemma 13.7.2, part 3. So $\nu(H^\times) = \Gamma$ and the residue field of $H$ is $k$. Let $\alpha \in F$. Then $\alpha$ is algebraic over $K$, and $K^h \subseteq K^h(\alpha) \subseteq H$. The value group of $K^h(\alpha)$ lies between $\Gamma = \nu((K^h)^\times)$ and $\nu(H^\times) = \Gamma$, and its residue field lies between $k$ and $k$. So $K^h(\alpha)/K^h$ is algebraic and immediate. By Proposition 13.7.3, $\alpha \in K^h$. So $F \subseteq K^h$. Then $K^h$ is a henselian subfield of $\Omega$ that contains $F$, so $H \subseteq K^h$ by Lemma 3.52.1, part 1, and $H = K^h$.

2. The extension $F/K$ is finite by Lemma 13.7.2, part 3. By fact (a), $K^h/K$ is separable algebraic. By part 1, $F \subseteq K^h$, so $F/K$ is separable.

3. The valuation of $K$ has rank one, because $\nu(K^\times) = \Gamma \subseteq \mathbb{R}$. By (M2) of Section 3.55, $K$ is dense in $K^h$. By part 1 and Lemma 3.45.5, part 3, $K$ is dense in $F$. $\square$

The proof does not use Krasner's lemma, and it does not use that $F/K$ is separable. Separability comes out of the inclusion $F \subseteq K^h$. Compare the proof of Proposition 3.55.3, part 2, where $F$ has one more variable $t$ over $K_0$, and Krasner's lemma is needed to reach $F$ from $k(x, t)$.

### Local uniformization over an algebraically closed field

**Theorem 13.7.5 (the cell $(n, 0)$ over an algebraically closed field).** Let $k$ be an algebraically closed field of characteristic $p \ge 0$, let $F/k$ be a function field of transcendence degree $n \ge 1$, and let $\nu$ be a valuation of $F/k$ in the cell $(n, 0)$. Then $\nu$ has local uniformization. So $\mathrm{LU}_{\mathrm{cell}}(p, n, 0)$ holds over algebraically closed fields.

Status: the statement is known: it is a case of [KK05, Theorem 1.1]. The proof here is a result of this project, and it is not yet in a journal. Its inputs are Volume 5, Theorem 2.1.5, Proposition 13.7.3, (M2) of Section 3.55, and Theorem 3.23.11. Proposition 13.7.3 rests on [Kuh10, Theorem 1.1] through Volume 5, Corollary 4.5.6, or on Volume 5, Theorem 4.5.24, which is a result of this project with no outside reading. An outside expert has not read the proof. For $p > 0$ the theorem is proved in Lean with no hypothesis (tamnd/singularity-lean#728, boxes B6 and A3). The case $p = 0$ is not in Lean.

Lean: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` in `Singularity/Valuation/T6AbhyankarCell.lean`. It proves the statement `Singularity.LocalUniformizationCellAlgClosed p n 0` for each $p$ and each $n$, with no hypothesis (box A3). For a prime $p$, its proof applies `Singularity.T6AbhyankarCell.hasLocalUniformization_abhyankar_algClosed` (box B6) to each valuation of the cell. For $p$ not prime, the field has characteristic 0, and the proof uses the theorem of Knaf and Kuhlmann, which the library proves (`Singularity.localUniformization_abhyankar_holds`, #3028). That theorem follows the proof above, with the second form of the last step that the paragraph after the proof describes. The last step is `Singularity.T1EtaleLift.hasLocalUniformization_of_denseSubfield`, which is proved and needs no setting of Target T1. For a prime $p$, the Lean proof does not use the theorem of Knaf and Kuhlmann [KK05] or the cited complete case [KK09]. An older theorem derives the same statement from a cited statement, and it stays on the main branch: `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase` from `Singularity.LocalUniformizationCompleteCase` (Theorem 13.8.2). The form with the hypothesis `Singularity.localUniformization_abhyankar` is removed in #3028, because the theorem above covers it.

*Proof.* By Lemma 13.7.1 there are $x_1, \dots, x_n \in F$ whose values are a basis of $\Gamma$. Let $K = k(x)$. By Lemma 13.7.2, part 4, the restriction of $\nu$ to $K$ has local uniformization. By Lemma 13.7.2, part 3, $F/K$ is finite, and by Proposition 13.7.4, part 1, $F \subseteq K^h$. The valuation $\nu|_K$ is not trivial, because $n \ge 1$. So Theorem 3.23.11 applies, and $\nu$ has local uniformization on $F$. We recall its argument here. The extension $F/K$ has $e = f = 1$, and the residue extension $k/k$ is separable. Its defect is $[F^h : K^h]/(ef) = 1$, because $F^h = K^h$ (Proposition 13.7.4, part 1). By Volume 5, Lemma 1.3.3, second part, there is an étale generator of $F/K$ at $\nu$, and Volume 5, Theorem 1.3.4, lifts local uniformization from $K$ to $F$. $\square$

The Lean proof uses a second form of the last step. By Proposition 13.7.4, parts 2 and 3, $K$ is dense in $F$ and $F/K$ is finite and separable. Then `Singularity.T1EtaleLift.hasLocalUniformization_of_denseSubfield` lifts local uniformization from $K$ to $F$.

**Remark 13.7.6 (the inputs, compared with [KK05]).** The proof of [KK05] in the form of Volume 5, Theorem 2.2.1, uses the generalized stability theorem [Kuh10, Theorem 1.1] (Volume 5, Theorem 2.2.2): the monomial field $K$ is defectless. The proof of Theorem 13.7.5 uses a weaker property, the algebraic maximality of $K^h$. Over an algebraically closed field this property has a proof in the handbook that does not use [Kuh10] (Volume 5, Theorem 4.5.24), and it is proved in Lean. Volume 5, Section 2.2, says after the proof of Theorem 2.2.1 that a short direct proof that $K$ is defectless is not known to us. The proof of Theorem 13.7.5 does not need it, because $F/K$ is immediate, and for an immediate extension algebraic maximality is enough. Two hypotheses make $F/K$ immediate: $d = 0$, and $\kappa_\nu = k$. The second needs $k$ to be algebraically closed, or at least $\kappa_\nu = k$.

Status: a remark.

Lean: this remark is not in Lean. The algebraic maximality that it names is `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, proved.

### Over a perfect field and over each field

Over a field $k$ that is not algebraically closed, the residue field $\kappa_\nu$ can be a proper finite extension of $k$. Then $F/K$ in Lemma 13.7.2 is not immediate, its residue degree is $[\kappa_\nu : k]$, and Proposition 13.7.4 fails. For these fields we cite the theorems of the literature.

**Corollary 13.7.7 (the cell $(n, 0)$ over a perfect field).** Let $k$ be a perfect field, and let $\nu$ be in the cell $(n, 0)$ of a function field $F/k$. Then $\nu$ has local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

Status: a theorem of the literature [KK05, Theorem 1.1]. It is Volume 5, Corollary 2.2.3, for the cell $(n, 0)$.

Lean: `Singularity.hasLocalUniformization_of_isAbhyankarValuation_of_perfectField`, with no hypothesis, from the Lean proof of the theorem of Knaf and Kuhlmann, `Singularity.localUniformization_abhyankar_holds` (tamnd/singularity-lean#2977), and `Singularity.IsAbhyankarValuation.finiteDimensional_residueField` for the residue field. The cell form is in `Singularity/Valuation/T6PerfectCell.lean` (boxes B7 and A4, tamnd/singularity-lean#738). The step on the residue field, `Singularity.isSeparablyGenerated_residueField_of_residueTrdeg_eq_zero`, is proved with no hypothesis: over a perfect field, the residue field of a valuation with $d = 0$ is separable and separably generated over $k$. Then `Singularity.hasLocalUniformization_of_cell_of_perfectField` and `Singularity.localUniformizationCellPerfect_abhyankar_of_localUniformization_abhyankar` give the cell $(n, 0)$ over each perfect field of characteristic $p$. Since tamnd/singularity-lean#2898 they take no hypothesis: they use `Singularity.localUniformization_abhyankar_holds`.

*Proof.* By Lemma 13.7.1, $\nu$ is an Abhyankar valuation, and $\kappa_\nu$ is a finite extension of $k$. Each finite extension of a perfect field is separable. So $\kappa_\nu/k$ is separable, and [KK05, Theorem 1.1] (Volume 5, Theorem 2.2.1) gives local uniformization. $\square$

**Theorem 13.7.8 (the cell $(n, 0)$ over each field, Knaf and Kuhlmann [KK05], Cutkosky [Cut20]).** Let $k$ be a field of characteristic $p \ge 0$, and let $\nu$ be in the cell $(n, 0)$ of a function field $F/k$.

1. If $\kappa_\nu/k$ is separable, then $\nu$ has local uniformization [KK05, Theorem 1.1].
2. In general, $\nu$ has local uniformization [Cut20, Theorem 1.1].

So $\mathrm{LU}_{\mathrm{cell}}(p, n, 0)$ holds for each $p$ and each $n \ge 1$.

Status: a theorem of the literature. Part 1 is Volume 5, Theorem 2.2.1, with a proof in Volume 5 up to [Kuh10, Theorem 1.1]. Part 2 is cited. Its proof is not in the handbook.

Lean: the conclusion is `Singularity.LocalUniformizationAbhyankarCell`. Part 1 is the statement `Singularity.localUniformization_abhyankar` ([KK05]), and the library proves it, as `Singularity.localUniformization_abhyankar_holds`. Part 2 is the cited statement `Singularity.LocalUniformizationAbhyankarInseparable` ([Cut20]). It is a definition of type `Prop`, not an axiom. The theorem `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable` is proved: it derives `Singularity.LocalUniformizationAbhyankarCell` from the statement of [Cut20]. The theorem `Singularity.localUniformization_abhyankar_of_abhyankarInseparable` is proved: the statement of [Cut20] gives the statement of [KK05]. The finiteness of $\kappa_\nu/k$ in the cell $(n, 0)$ over each field is `Singularity.finiteDimensional_residueField_of_cell`, proved with no hypothesis (tamnd/singularity-lean#738).

*Proof.* By Lemma 13.7.1, $\nu$ is an Abhyankar valuation of $F/k$. [KK05, Theorem 1.1] gives local uniformization of each Abhyankar valuation with $\kappa_\nu/k$ separable. [Cut20, Theorem 1.1] gives local uniformization of each Abhyankar valuation of a function field over any field, with a regular center and with no condition on the residue field. $\square$

**Remark 13.7.9 (where the separability enters).** In the proof of Volume 5, Theorem 2.2.1, the separability of $\kappa_\nu/k$ is used in two places. First, the proof chooses a separating transcendence basis $\bar y_1, \dots, \bar y_t$ of $\kappa_\nu/k$ and lifts it to $F$. In the cell $(n, 0)$ we have $t = d = 0$, so this step is empty. Second, the proof applies Volume 5, Lemma 1.3.3, second part, to $F/K_0$ with $K_0 = k(x)$, and this lemma asks that the residue extension $\kappa_\nu/k$ of $F/K_0$ be separable. In the cell $(n, 0)$ this is the only place where the separability enters. If $\kappa_\nu/k$ is not separable, then for each choice of $x$ the field $K_0 = k(x)$ has residue field $k$ (Lemma 13.7.2, part 2), so the residue extension of $F/K_0$ is $\kappa_\nu/k$. The residue extension of an étale extension of local rings is separable, so $F/K_0$ has no étale generator at $\nu$ for any choice of $x$. This is the case that needs [Cut20]. Example 13.7.13 is such a valuation. Over an algebraically closed field $\kappa_\nu = k$, and the question does not arise. Over a perfect field $\kappa_\nu/k$ is finite and so separable (Corollary 13.7.7).

Status: a remark.

Lean: this remark is not in Lean.

### Examples

**Example 13.7.10 (a monomial valuation of $k(x_1, \dots, x_4)$ with $\Gamma = \mathbb{Z}^4$).** Let $k$ be algebraically closed, let $F = k(x_1, x_2, x_3, x_4)$, and let $\gamma = (\gamma_1, \gamma_2, \gamma_3, \gamma_4) = (1, \sqrt 2, \sqrt 3, \sqrt 5)$. Let $\nu$ be the monomial valuation with these weights (Volume 3, Lemma 1.6.1): for a nonzero polynomial $f = \sum_\alpha c_\alpha x^\alpha$,
$$\nu(f) = \min\{\alpha \cdot \gamma : c_\alpha \ne 0\}, \qquad \alpha \cdot \gamma = \alpha_1 + \alpha_2\sqrt 2 + \alpha_3\sqrt 3 + \alpha_4\sqrt 5,$$
and $\nu(f/g) = \nu(f) - \nu(g)$. We compute the invariants, and then we give a regular model for a set $Z$ that does not lie in $k[x_1, \dots, x_4]$.

1. The value group. The four numbers $1, \sqrt 2, \sqrt 3, \sqrt 5$ are linearly independent over $\mathbb{Q}$ (Exercise 1). So the map $\alpha \mapsto \alpha \cdot \gamma$ is injective on $\mathbb{Z}^4$, and distinct monomials have distinct values. Each value $\nu(f/g) = \nu(f) - \nu(g)$ lies in $\mathbb{Z}\gamma_1 + \dots + \mathbb{Z}\gamma_4$, and $\gamma_i = \nu(x_i)$. So $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3 + \mathbb{Z}\sqrt 5$, and the map $\alpha \mapsto \alpha \cdot \gamma$ is an isomorphism $\mathbb{Z}^4 \to \Gamma$ of groups. So $\Gamma \cong \mathbb{Z}^4$, and the rational rank is $r = 4$.
2. The rank. The group $\Gamma$ lies in $\mathbb{R}$, so it is archimedean: for $0 < \beta \le \beta'$ in $\Gamma$ there is $N \ge 1$ with $N\beta > \beta'$. A nonzero convex subgroup of $\Gamma$ contains some $\beta > 0$, so it contains each $\beta' \in \Gamma$ with $0 \le \beta' < N\beta$ for some $N$, and so it is $\Gamma$. So $\nu$ has rank one.
3. The residue field. The values $\gamma_i = \nu(x_i)$ are a basis of $\Gamma$. By Lemma 13.7.2, part 2, with these $x_i$, the residue field is $k$. So $d = 0$.
4. The cell. We have rank one, $d = 0$ and $r = 4 = \operatorname{trdeg}_k F$, so $\nu$ is in the cell $(4, 0)$ (Definition 13.1.4). It is an Abhyankar valuation, because $r + d = 4$. In Lemma 13.7.2 we can take the given $x_i$. Then $K = F$, the extension $F/K$ is trivial, and Theorem 13.7.5 is Lemma 13.7.2, part 4, that is, Volume 5, Theorem 2.1.5.
5. The center on $k[x]$. Each $x_i$ has a positive value, so $k[x_1, \dots, x_4] \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap k[x]$ contains the maximal ideal $(x_1, \dots, x_4)$. The ideal $\mathfrak{m}_\nu \cap k[x]$ does not contain 1, so it is $(x_1, \dots, x_4)$. The local ring $k[x]_{(x_1, \dots, x_4)}$ is regular of dimension 4. So $A = k[x]$ is a good model for each finite set $Z \subseteq k[x]$.
6. A set outside $k[x]$. Let $Z = \{x_2/x_1, x_1^2/x_2\}$. The values are $\sqrt 2 - 1 > 0$ and $2 - \sqrt 2 > 0$, so $Z \subseteq \mathcal{O}_\nu$, but $Z \not\subseteq k[x]$. Put
$$u_1 = \frac{x_2}{x_1}, \qquad u_2 = \frac{x_1^2}{x_2}, \qquad u_3 = x_3, \qquad u_4 = x_4.$$
The exponent vectors of $u_1$ and $u_2$ in $(x_1, x_2)$ are $(-1, 1)$ and $(2, -1)$. The matrix with these rows has determinant $(-1)(-1) - 1 \cdot 2 = -1$, so it is invertible over $\mathbb{Z}$. Its inverse gives
$$x_1 = u_1u_2, \qquad x_2 = u_1^2u_2.$$
Indeed $u_1u_2 = (x_2/x_1)(x_1^2/x_2) = x_1$ and $u_1^2u_2 = (x_2^2/x_1^2)(x_1^2/x_2) = x_2$. So $k(u_1, \dots, u_4) = F$. The field $F$ has transcendence degree 4 over $k$, so $u_1, \dots, u_4$ are algebraically independent over $k$, and $A = k[u_1, u_2, u_3, u_4]$ is a polynomial ring in four variables with fraction field $F$. It contains $Z$, and it contains $x_1, \dots, x_4$.
7. The center on $A$. The values of the $u_i$ are $\delta = (\sqrt 2 - 1, 2 - \sqrt 2, \sqrt 3, \sqrt 5)$. They are positive, so $A \subseteq \mathcal{O}_\nu$. They are a basis of $\Gamma$, because the change of exponents is invertible over $\mathbb{Z}$. So, by Lemma 13.7.2, part 1, for the $u_i$, the valuation $\nu$ is also the monomial valuation in $u$ with the weights $\delta$. As in item 5, $\mathfrak{m}_\nu \cap A = (u_1, u_2, u_3, u_4)$, and $A_{(u_1, \dots, u_4)}$ is regular of dimension 4. So $A$ is an affine model with $Z \subseteq A \subseteq \mathcal{O}_\nu$ that is regular at the center of $\nu$, as the definition of local uniformization asks.
8. The Perron algorithm. The chart of item 6 is two steps of the Perron algorithm of Volume 5, Section 2.3, for the weights $1$ and $\sqrt 2$ of $x_1$ and $x_2$. In each step the variable with the larger weight is divided by the other variable, and its weight goes down by the smaller weight. First $\sqrt 2 > 1$, so $x_2$ becomes $u_1 = x_2/x_1$, with the weight $\sqrt 2 - 1$. Then $1 > \sqrt 2 - 1$, so $x_1$ becomes $u_2 = x_1/u_1 = x_1^2/x_2$, with the weight $2 - \sqrt 2$. This is the Euclidean algorithm on $(\sqrt 2, 1)$. Its quotients are the partial quotients of the continued fraction $\sqrt 2 = [1; 2, 2, 2, \dots]$: one subtraction of $1$ from $\sqrt 2$, then two subtractions of $\sqrt 2 - 1$ from $1$, and so on. Item 6 makes the first of these two subtractions. The continued fraction does not end, because $\sqrt 2$ is irrational, so the algorithm does not stop. A larger set $Z$ needs more steps (Exercise 8).

With the lexicographic order on $\mathbb{Z}^4$ and $\nu(x_i) = e_i$ in place of real weights, the value group is again $\mathbb{Z}^4$, but the rank is 4. That valuation is in no cell, and arrow (a) treats it (Exercise 4).

Status: elementary.

Lean: this example is not in Lean. The local uniformization in item 7 is a case of `Singularity.hasLocalUniformization_of_isMonomialValuation`, proved.

**Example 13.7.11 (a finite immediate extension inside the henselization).** Let $k$ and $K = k(x_1, x_2, x_3, x_4)$ with $\nu$ be as in Example 13.7.10, in any characteristic. Let $F = K(y)$ with $y^2 + y = x_1$. The polynomial $Y^2 + Y - x_1$ is irreducible over $K$. Indeed, it has degree 2, so it is reducible only if it has a root $g \in K$. Such a root is algebraic over $k(x_1)$, and $k(x_1)$ is algebraically closed in $K = k(x_1)(x_2, x_3, x_4)$, because $K$ is purely transcendental over $k(x_1)$. So $g \in k(x_1)$. The element $g$ is a root of a monic polynomial with coefficients in $k[x_1]$, so it is integral over $k[x_1]$. The ring $k[x_1]$ is a unique factorization domain, so it is integrally closed, and $g \in k[x_1]$. If $g \in k$, then $g^2 + g \in k$, and $g^2 + g \ne x_1$. If $g$ has degree $e \ge 1$ in $x_1$, then $g^2 + g$ has degree $2e \ge 2$, because the leading coefficient of $g^2$ is the square of a nonzero element and $\deg g < 2e$. So $g^2 + g \ne x_1$ again. So no root exists, and $[F : K] = 2$. The residue polynomial of $Y^2 + Y - x_1$ is $Y(Y + 1)$, with the two simple roots $0$ and $-1$. By Hensel's lemma the polynomial has two roots $y_0$ and $-1 - y_0$ in $K^h$, with $\nu(y_0) > 0$. So $\nu$ has two extensions to $F$, one with $\nu(y) > 0$ and one with $\nu(y + 1) > 0$. Take the first. Then $y \mapsto y_0$ embeds $F$ in $K^h$, as Proposition 13.7.4 says. Here $\nu(y) = \nu(x_1) - \nu(y + 1) = 1$. So the values of $y, x_2, x_3, x_4$ are again a basis of $\Gamma$, and Lemma 13.7.2 applies to them. Since $x_1 = y^2 + y$, we get $k(y, x_2, x_3, x_4) = F$. With this choice the monomial subfield is $F$ itself, and the restriction of $\nu$ to $F$ is monomial. The choice of $x$ in Lemma 13.7.2 changes the degree $[F : K]$, but not the result. Compare Volume 5, Example 2.2.4.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.7.12 (a field that is not rational).** Let $k$ be algebraically closed of characteristic $p \ne 2$, and let $F = k(x, y)$ with $y^2 = x^3 + x$. The polynomial $x^3 + x$ has the three distinct roots $0$ and $\pm\sqrt{-1}$, so it is not a square in $k(x)$, and $F$ is the function field of a plane curve $C$ of genus 1. Let $P = (0, 0)$. The partial derivative of $y^2 - x^3 - x$ in $x$ at $P$ is $-1$, so $C$ is smooth at $P$, and its local ring $\mathcal{O}_{C, P}$ is a discrete valuation ring. Let $\nu$ be its valuation. Then $\Gamma = \mathbb{Z}$ and $\kappa_\nu = k$, so $\nu$ is in the cell $(1, 0)$. From $x(x^2 + 1) = y^2$, with $x^2 + 1$ a unit at $P$, we get $\nu(y) = 1$ and $\nu(x) = 2$. Take $x_1 = y$ and $K = k(y)$. Then $x$ is a root of $G(X) = X^3 + X - y^2$, and $[F : K] = 3$, because $[F : k(y^2)] = [F : k(x)] \cdot [k(x) : k(y^2)] = 2 \cdot 3$ and $[k(y) : k(y^2)] = 2$. Put $X = y^2(1 + Z)$. Then $G = y^2 H(Z)$ with $H(Z) = Z + y^4(1 + Z)^3$. The residue polynomial of $H$ is $Z$, with the simple root $0$. Hensel's lemma gives a root $Z_0 \in K^h$ with $\nu(Z_0) > 0$, and $x \mapsto y^2(1 + Z_0)$ embeds $F$ in $K^h$. This is Proposition 13.7.4 for a curve of genus 1. Here local uniformization needs no theorem. Let $Z \subseteq \mathcal{O}_\nu$ be finite, let $A = k[x, y][Z] \subseteq F$, and let $Q = \mathfrak{m}_\nu \cap A$. By the choice of $\nu$, $\mathcal{O}_\nu = \mathcal{O}_{C, P} = k[x, y]_{(x, y)}$. The elements of $k[x, y] \setminus (x, y)$ lie in $A \setminus Q$, so $\mathcal{O}_{C, P} \subseteq A_Q$. The elements of $A \setminus Q$ are units of $\mathcal{O}_\nu$, so $A_Q \subseteq \mathcal{O}_\nu$. So $A_Q = \mathcal{O}_{C, P}$, and this ring is regular.

Status: elementary.

Lean: this example is not in Lean.

**Example 13.7.13 (an inseparable residue field).** Let $k = \mathbb{F}_p(t)$, let $F = k(x)$, and let $\nu$ be the order of vanishing at the prime element $\pi = x^p - t$ of $k[x]$. By Exercise 5 of Section 13.1, $\nu$ is in the cell $(1, 0)$, and $\kappa_\nu = k(t^{1/p})$ is purely inseparable of degree $p$ over $k$. Let $x_1 \in F$ with $\nu(x_1) = 1$, for example $x_1 = \pi$, and let $K = k(x_1)$. The residue field of $K$ is $k$, so the residue extension of $F/K$ is $\kappa_\nu/k$, of degree $p$ and not separable. So $F/K$ is not immediate, and $F$ does not lie in $K^h$, whose residue field is $k$. By Remark 13.7.9, $F/K$ has no étale generator at $\nu$. For $x_1 = \pi$ the extension $F/K = k(x)/k(x^p)$ is purely inseparable of degree $p$. Local uniformization still holds, by Theorem 13.7.8, part 2. Here it is also direct: the local ring $k[x]_{(\pi)}$ is a discrete valuation ring, so it is regular. Compare Volume 5, Example 2.2.6.

Status: elementary.

Lean: this example is not in Lean.

### Exercises

1. Show that $1$, $\sqrt 2$, $\sqrt 3$ and $\sqrt 5$ are linearly independent over $\mathbb{Q}$. Hint: the field $\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$ has degree 8 over $\mathbb{Q}$, and the products of distinct elements of $\{\sqrt 2, \sqrt 3, \sqrt 5\}$ form a basis.
2. Let $z_1, \dots, z_m$ be elements of a valued field that contains $k$, with $\nu$ trivial on $k$ and with values that are linearly independent over $\mathbb{Q}$. Show that they are algebraically independent over $k$, and that $k(z)$ has the residue field $k$. Hint: the proof of Lemma 13.7.2, parts 1 and 2.
3. In Example 13.7.11 take the extension of $\nu$ to $F$ with $\nu(y + 1) > 0$. Show that it is also in the cell $(4, 0)$, and find $x'$ with $k(x') = F$ as in Lemma 13.7.2. Hint: put $y' = y + 1$, so $x_1 = y'^2 - y'$.
4. Let $\nu$ be the monomial valuation of $k(x_1, \dots, x_4)$ with values in $\mathbb{Z}^4$ with the lexicographic order and $\nu(x_i) = e_i$. Show that $\nu$ has rank 4, so it is in no cell, and that it has local uniformization by Volume 5, Theorem 2.1.5. Hint: the theorem holds for weights in any ordered group, and Section 13.1, Exercise 1(b), gives the rank.
5. Let $k$ be algebraically closed and $\nu$ in the cell $(n, 0)$. Show the converse of Proposition 13.7.4, part 1, in this form: if $x_1, \dots, x_n \in F$ have values that are linearly independent over $\mathbb{Q}$ and $F \subseteq k(x)^h$, then the values of the $x_i$ are a basis of $\Gamma$. Hint: $k(x)^h/k(x)$ is immediate.
6. Let $k$ be perfect but not algebraically closed. Give a valuation in the cell $(1, 0)$ with $\kappa_\nu \ne k$, and show that $F$ does not lie in $k(x_1)^h$ for any $x_1$ with $\nu(x_1)$ a generator of $\Gamma$. Hint: $k = \mathbb{R}$, $F = \mathbb{R}(x)$ and the order of vanishing at $x^2 + 1$.
7. Write out the proof of Proposition 13.7.3, Step 3, for $p = 0$ in the case $m = 1$ with $\nu(z_1) = 1$, and compare it with the statement that $k((z_1))$ is henselian and $k(z_1)^h$ is the set of the elements of $k((z_1))$ that are algebraic over $k(z_1)$. Hint: Lemma 3.45.11.
8. In Example 13.7.10, let $Z' = \{x_1^3/x_2^2\}$. Show that $\nu(x_1^3/x_2^2) = 3 - 2\sqrt 2 > 0$, and that $x_1^3/x_2^2 = u_2/u_1$ does not lie in the ring $A$ of item 6. Make one more step of the Perron algorithm: put $u_2' = u_2/u_1$, and show that $A' = k[u_1, u_2', x_3, x_4]$ is a polynomial ring that contains $Z$, $Z'$ and $A$, and that it is regular at the center of $\nu$. Hint: $u_2 = u_1u_2'$, $x_1 = u_1^2u_2'$ and $x_2 = u_1^3u_2'$, and the weight of $u_2'$ is $(2 - \sqrt 2) - (\sqrt 2 - 1)$.

### What this section does not prove

- It does not prove the algebraic maximality of $K^h$ from first principles. Proposition 13.7.3 rests on Volume 5, Corollary 4.5.6, with [Kuh10], or on Volume 5, Theorem 4.5.24, which an outside expert has not read.
- It does not prove the cell $(n, 0)$ over a field that is not algebraically closed. Corollary 13.7.7 and Theorem 13.7.8 cite [KK05] and [Cut20].
- It does not prove that the monomial field $K$ is defectless. That claim is [Kuh10, Theorem 1.1], and the proof of Theorem 13.7.5 does not need it.
- It does not treat the cells $(r, s)$ with $s \ge 1$. Section 13.8 treats their complete case, and Section 13.9 the cell $(3, 1)$.

### Status

- Lemmas 13.7.1 and 13.7.2 are elementary, with Volume 3, Corollary 2.2.4, and Volume 5, Theorem 2.1.5. They are proved in Lean.
- Proposition 13.7.3 is known. Its paper proof cites Volume 5, Corollary 4.5.6, or Volume 5, Theorem 4.5.24. It is proved in Lean for $p$ prime, in the general form `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`.
- Proposition 13.7.4 and Theorem 13.7.5 are proved here, from Proposition 13.7.3, (M2) and Theorem 3.23.11. For $p > 0$, Theorem 13.7.5 is proved in Lean with no hypothesis, as `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` (tamnd/singularity-lean#728). Parts 1 to 3 of Proposition 13.7.4 are steps of this Lean proof, except the equality $h_\Omega(F) = K^h$. So the cited theorem [KK05] is not needed for the cell $(n, 0)$ over an algebraically closed field of characteristic $p > 0$. Over a perfect field, Corollary 13.7.7 now uses the Lean proof of [KK05] (tamnd/singularity-lean#2977).
- Corollary 13.7.7 and Theorem 13.7.8 are theorems of the literature [KK05], [Cut20]. In Lean both theorems are stated as definitions of type `Prop`, and the steps from them to the cell are proved: `Singularity.hasLocalUniformization_of_isAbhyankarValuation_of_perfectField`, `Singularity.localUniformizationCellPerfect_abhyankar_of_localUniformization_abhyankar` (tamnd/singularity-lean#738) and `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable`. The theorem of [KK05] is proved in Lean, as `Singularity.localUniformization_abhyankar_holds`, and since tamnd/singularity-lean#2898 and tamnd/singularity-lean#2977 the first two of these steps use it with no hypothesis. The theorem of [Cut20] is not proved in Lean.
- Examples 13.7.10 to 13.7.13 are elementary.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 1.1, in Corollary 13.7.7 and Theorem 13.7.8, part 1.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859-891, arXiv 2003.06374. Used: Theorem 1.1, in Theorem 13.7.8, part 2, for a residue field that is not separable over $k$.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6, in one of the two proofs of Proposition 13.7.3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Kuhlmann calls a function field $F$ henselian rational if $F$ lies in the henselization of $k(T)$ for a transcendence basis $T$. Proposition 13.7.4 says that the cell $(n, 0)$ over an algebraically closed field is henselian rational, with $T = x$. [KK09, Theorem 1.6] gives a converse (Volume 5, Section 4.5).
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts on the henselization, through Section 3.45.
