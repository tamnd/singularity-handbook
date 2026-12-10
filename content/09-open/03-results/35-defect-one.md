---
title: The open case with defect number one
nodes: [SG0000001H, SG0000001E, SG0000001G, SG00000010]
sources: [KK05, KK09, Cut20, Tem13, Tem23, NS14, CP08, CP09, Cos87, Pos24, Kuh-book, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The open case with defect number one

This section reports the thirty-fifth research result. It is a report, and it answers tamnd/singularity-handbook#363: it states the open problem of local uniformization in transcendence degree 4 in the form that is nearest to the methods of Volume 5, Sections 4.5 to 4.8, it states two conjectures, and it gives the test data for them. The valuations that are not Abhyankar valuations are the open case. We sort them by a number $n - r - d$, the *defect number*, and the first open case has defect number one. The section proves some small facts that the report needs (Proposition 3.35.3, Lemma 3.35.4, Propositions 3.35.5 and 3.35.8, Lemma 3.35.10). It does not prove local uniformization in transcendence degree 4, and it does not prove either conjecture. The last part says what it does not prove.

### Motivation

Volume 5, Sections 4.5, 4.7 and 4.8 prove local uniformization for some valuations of transcendence degree 4 that are not Abhyankar valuations: the field is an immediate extension of transcendence degree one of an Abhyankar base of rank one, and it is given by one equation. In Sections 4.5 and 4.7 the equation has a special form. In Section 4.8 the field is purely inseparable of degree $p$ over $K_0(x)$ for one element $x$, with no other condition on the equation (Volume 5, Theorem 4.8.6). An outside reader must see where these cases sit in the open problem, what they cover, and what they do not cover. A reader who wants to work on the problem must see the conjectures that the cases support, and the data that can refute them. This section gives both.

### The three numbers

In this section $p$ is a prime number and $k$ is an algebraically closed field of characteristic $p$. Let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$, with the value group $\Gamma$ and the residue field $F\nu$.

**Definition 3.35.1 (the defect number).** The *rational rank* of $\nu$ is $r = \dim_\mathbb{Q}(\Gamma \otimes \mathbb{Q})$, the *residue transcendence degree* is $d = \operatorname{trdeg}_k F\nu$, and the *defect number* is $\varepsilon = n - r - d$.

This statement is not in Lean.

By the Abhyankar inequality (Volume 3, Theorem 2.1.4, for $(F/k, \nu)$) we have $\varepsilon \ge 0$. The valuation is an Abhyankar valuation if and only if $\varepsilon = 0$. The rank of $\nu$ is at most $r$ (Volume 3, Proposition 1.2.5). The defect number is not the defect of an extension of valued fields (Volume 5, Chapter 3). A valuation with $\varepsilon \ge 1$ can have a projection with defect 1, and then it has no defect in that sense; Section 3.23 gives such valuations. The name says only that $\varepsilon$ is the gap in the Abhyankar inequality. For a finite extension $F'/F$ with an extension $\nu'$ of $\nu$, Volume 3, Theorem 2.1.4, for $(F'/F, \nu')$ gives $\operatorname{rr}(\Gamma'/\Gamma) = 0$ and $\operatorname{trdeg}(F'\nu'/F\nu) = 0$. So $r$, $d$ and $\varepsilon$ do not change under finite extensions and under passage to subfields $F_1 \subseteq F$ with $F/F_1$ finite.

### What is known

We collect the known results that bear on the problem. They are all cited, and the numbers are those of this handbook.

**Theorem 3.35.2 (the known cases).** Let $F/k$ and $\nu$ be as above.

1. If $\varepsilon = 0$, then $\nu$ has local uniformization. This is Knaf and Kuhlmann [KK05] (Volume 5, Theorem 2.2.1; Volume 9, Theorem 2.3.3) when $F\nu/k$ is separable, and Cutkosky [Cut20] in general. Here $k$ is perfect and $F\nu$ is finitely generated over $k$ (Volume 3, Corollary 2.2.4), so $F\nu/k$ is separable and [KK05] is enough.
2. If $n \le 3$, then $\nu$ has local uniformization. This is Cossart and Piltant [CP08, CP09] for $n = 3$ (Volume 3, Theorem 4.1.5), and the classical cases for $n \le 2$.
3. If $n = 4$ and $d \ge 1$, then $\nu$ has local uniformization. This is the Remark after Volume 5, Corollary 3.1.3: choose $y \in \mathcal{O}_\nu$ with a transcendental residue, apply Volume 3, Theorem 4.1.5, over $k(y)$, and use Volume 5, Lemma 1.4.2.
4. For each finite set $S \subseteq \mathcal{O}_\nu$ there is a finite purely inseparable extension of $F$ on which the extension of $\nu$ has a regular center on an affine model that contains $S$. This is Temkin [Tem13, Theorem 1.3.2] (Volume 5, Theorem 4.1.1; Volume 9, Theorem 2.3.4).
5. There is a finite extension $F'$ of $F$ and an extension of $\nu$ to $F'$ that has local uniformization. This is Knaf and Kuhlmann [KK09] (Volume 5, Theorem 5.1.2). If $F$ lies in the completion of a subfield on which $\nu$ is an Abhyankar valuation, then $\nu$ has local uniformization [KK09, Theorem 1.5] (Volume 9, Theorem 3.23.2). If $\nu$ has local uniformization and $F\nu = k$, then $F \subseteq k(T)^h$ for a transcendence basis $T$ of $F/k$ [KK09, Theorem 1.6], as cited in Volume 5, Section 4.5.
6. An immediate function field of transcendence degree one over a tame field is henselian rational (F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508, Theorem 1.2), and Theorem 1.3 of that paper is a form for separably tame fields.
7. Local uniformization for all valuations follows from the case of valuations of rank one [NS14, Tem23] (Volume 5, Section 5.1, the part "Reduction to rank one").

The Lean library states item 1 in the form of [KK05], with a separable residue field, item 2 for $n = 3$, and item 4 as `Singularity.localUniformization_abhyankar`, `Singularity.localUniformization_three` and `Singularity.localUniformization_inseparable`. It proves item 1 in this form, as `Singularity.localUniformization_abhyankar_holds`. Items 2 and 4 are statements only. The other items are not in Lean.

Item 6 does not apply to the fields of this section: by Volume 5, Section 4.5, the bases $K_0$ there are not perfect and their value groups are not divisible by $p$, so they are not tame and not separably tame. Item 7 changes the rank, and we do not claim that it keeps $r$ and $d$. For $n = 4$ each valuation of rank at least 2 has local uniformization by Section 3.43, Corollary 3.43.10, which does not use item 7. So the case that stays open after items 1 and 3 and Corollary 3.43.10 is the case of rank 1 with $d = 0$ and $r \le 3$, that is $\varepsilon = 4 - r \ge 1$. The value group is then of rational rank 1, 2 or 3, and the residue field is $k$, because $k$ is algebraically closed and $F\nu$ is algebraic over $k$.

The book proves two more cases with $d = 0$. The first case is the value group $\mathbb{Z}$. Section 3.23 states it with reference to Theorem 3.23.2, and we give the proof here.

**Proposition 3.35.3 (the value group $\mathbb{Z}$).** Let $F/k$ be a function field of transcendence degree $n \ge 1$, and let $\nu$ be a valuation of $F/k$ with $\Gamma = \mathbb{Z}$ and $F\nu = k$. Then $\nu$ has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Choose $t \in F$ with $\nu(t) = 1$, and let $F_0 = k(t)$. The restriction of $\nu$ to $F_0$ has the value group $\mathbb{Z}$ and the residue field $k$, so it has $r = 1$ and $d = 0$ on a field of transcendence degree 1, and it is an Abhyankar valuation. We show that $F_0$ is dense in $F$. Let $\phi \in F^\times$ and $a = \nu(\phi)$. The residue of $\phi t^{-a}$ lies in $F\nu = k$ and is not 0. Call it $c$. Then $\nu(\phi - ct^a) > a$. Repeat with $\phi - ct^a$ in place of $\phi$. This gives Laurent polynomials $P_j \in k[t, t^{-1}]$ such that the values $\nu(\phi - P_j)$ are integers and strictly increase, or $\phi = P_j$ for some $j$. So $\nu(\phi - P_j) \to \infty$. Thus $\phi$ lies in the closure of $F_0$ in the completion of $F$, and $F \subseteq F_0^c$. Since $k$ is perfect, [KK09, Theorem 1.5] (Volume 9, Theorem 3.23.2) gives local uniformization. $\square$

For $n = 4$ the valuations of Proposition 3.35.3 have $\varepsilon = 3$. The second case is Section 3.23: rank 2 with a finitely generated residue field of the coarsening (Theorem 3.23.5), and rank 1 with $\Gamma \cong \mathbb{Z}^2$ and the ball property at the two steps of a projection (Theorem 3.23.15 and Corollary 3.23.16). These have $\varepsilon = 2$.

### The base of Sections 4.5 to 4.8

The next lemma connects the valuations with defect number one to the setting of Volume 5, Sections 4.5 to 4.8. Section 4.8 uses the setting of Section 4.5 with no change.

**Lemma 3.35.4 (an Abhyankar base).** Let $F/k$ be a function field of transcendence degree $n \ge 2$, and let $\nu$ be a valuation of $F/k$ of rank 1, with $d = 0$, $r = n - 1$ and $\Gamma$ finitely generated. Then there are $u_1, \dots, u_{n-1} \in F$ with these properties.

1. The values $\nu(u_i)$ are positive and form a basis of $\Gamma \cong \mathbb{Z}^{n-1}$, and they are linearly independent over $\mathbb{Q}$.
2. The elements $u_i$ are algebraically independent over $k$, and the restriction of $\nu$ to $K_0 = k(u_1, \dots, u_{n-1})$ is the valuation of the setting of Volume 5, Section 4.5, with $m = n - 1$.
3. The extension $F/K_0$ is immediate and of transcendence degree one.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The group $\Gamma$ is torsion free, finitely generated and of rational rank $n - 1$, so $\Gamma \cong \mathbb{Z}^{n-1}$. Since $\nu$ has rank 1, $\Gamma$ embeds in $\mathbb{R}$ as an ordered group (Hölder's theorem, [Kuh-book]). The lattice lemma (Volume 5, Lemma 2.1.4), as in Step A of the proof of Volume 5, Proposition 4.5.15, gives a basis $\gamma_1, \dots, \gamma_{n-1}$ of $\Gamma$ of positive elements. A basis of a subgroup of $\mathbb{R}$ that is free of rank $n - 1$ is linearly independent over $\mathbb{Z}$, so also over $\mathbb{Q}$. Choose $u_i \in F$ with $\nu(u_i) = \gamma_i$. This is item 1. By Volume 3, Theorem 2.1.4, for $(F/k, \nu)$, elements with values that are linearly independent over $\mathbb{Z}$ are algebraically independent over $k$. Distinct Laurent monomials in the $u_i$ have distinct values, so $\nu(\sum_n a_nu^n) = \min\{\nu(u^n) : a_n \ne 0\}$ for $a_n \in k$, and the restriction of $\nu$ to $K_0$ is the monomial valuation with $\mathbb{Q}$-independent values of Volume 5, Section 4.5, with value group $\Gamma$ and residue field $k$. This is item 2. The value group of $K_0$ is $\Gamma$, and both residue fields are $k$, because $F\nu$ is algebraic over $k$ and $k$ is algebraically closed. So $F/K_0$ is immediate, and $\operatorname{trdeg}_{K_0}F = n - (n - 1) = 1$. $\square$

For $n = 4$ the lemma gives $m = 3$. So Theorems 4.5.16, 4.7.17 and 4.8.6 of Volume 5, which hold for each $m \ge 1$, apply to some valuations of transcendence degree 4 with $\varepsilon = 1$: those for which $F$, for such $u_i$, has the form that these theorems ask for. For $m \le 2$ the fields have transcendence degree at most 3, and Theorem 3.35.2, item 2, already gives local uniformization. The examples of Sections 4.5, 4.7 and 4.8 with $m \le 2$ test the method, not the open problem.

### The table for transcendence degree 4

Table 1 sorts the valuations of a function field of transcendence degree 4 over $k$. The column "rank" is the rank of $\nu$, and "f.g." says whether $\Gamma$ is finitely generated. The column "book" gives the results of this handbook that cover the row or a part of it, with their exact hypotheses.

| $(r, d)$ | $\varepsilon$ | rank | f.g. | literature | book | no method |
|---|---|---|---|---|---|---|
| $r + d = 4$ | 0 | any | yes | [KK05], [Cut20] | Theorem 3.35.2, item 1 | |
| $d \ge 1$, $r + d \le 3$ | $\ge 1$ | any | any | [CP08, CP09] over $k(y)$ | Theorem 3.35.2, item 3 | |
| $(3, 0)$ | 1 | 1 | yes | none for the row | only for a base as in Lemma 3.35.4. Volume 5, Theorem 4.8.6: each $F$ that is purely inseparable of degree 1 or $p$ over $K_0(x)$ for one $x \in F$, that is, $F = K_0(x)$ or $F = K_0(x, z)$ with $z^p = g(x)/h(x)$, $g, h \in K_0[X]$; by Proposition 4.8.7 these are the $F$ for which $K_0F^p$ is a rational function field over $K_0$, and Corollary 4.8.8 is the hypersurface form. The fields of Theorem 4.5.16 and Corollary 4.5.17 are of this kind. Volume 5, Theorem 4.7.17 and Corollaries 4.7.18 and 4.7.19: $F = K_0(x, z)$ with $\wp(z) = f(x)$, $f \in K_0[X] \cap \mathcal{A}$. Also each $F \subseteq K_0(y)^h$ (Proposition 3.35.8, item 1) | each other $F$, for example the equation of Example 4.7.24 |
| $(3, 0)$ | 1 | 1 | no | none | none | the whole row |
| $(3, 0)$ | 1 | 2 or 3 | any | [NS14, Tem23] reduce to rank 1 in general | Corollary 3.43.10: each valuation of the row | |
| $(2, 0)$ | 2 | 1 | yes | none for the row | Theorem 3.23.15 and Corollary 3.23.16: $\Gamma \cong \mathbb{Z}^2$, a projection with the ball property at both steps | the other valuations (Conjecture 3.23.17) |
| $(2, 0)$ | 2 | 2 | yes | none for the row | Theorem 3.23.5: $\Gamma \cong \mathbb{Z}^2$, the coarsening has a finitely generated residue field. Corollary 3.43.10: each valuation of the row | |
| $(2, 0)$ | 2 | 1 | no | none | none | the whole row |
| $(2, 0)$ | 2 | 2 | no | none | Corollary 3.43.10: each valuation of the row | |
| $(1, 0)$ | 3 | 1 | yes | [KK09, Theorem 1.5] | Proposition 3.35.3: $\Gamma = \mathbb{Z}$ | |
| $(1, 0)$ | 3 | 1 | no | none | none | the whole row, for example $\Gamma = \mathbb{Z}[1/p]$ |

Table 1. The valuations of a function field of transcendence degree 4 over $k$.

The row $(3, 0)$ with rank 1 and a finitely generated group is the first open row. The book covers only the fields of one step over a base as in Lemma 3.35.4: a purely inseparable step of degree $p$ over $K_0(x)$, or an Artin-Schreier step $\wp(z) = f(x)$ with $f \in \mathcal{A}$, and the fields with $F \subseteq K_0(y)^h$. Nothing in the book says that each valuation of the row has such a presentation. The rows of rank 2 or 3 are closed by Corollary 3.43.10, with no condition on the value group or on the residue field of the coarsening. So in transcendence degree 4 each valuation of rank at least 2 has local uniformization, and the open rows are of rank 1. In the rows of rank 1 with $\varepsilon \ge 2$ the book has the exceptions of Proposition 3.35.3 and Section 3.23, and no general method.

### Problem W

The method of Volume 5, Chapter 4 reduces local uniformization to a statement on one element $f$ on a regular model: $f$ is monomial modulo $p$-th powers (Definition 4.3.4), or $f$ is foliated monomial (Definition 4.4.6), which by Corollary 4.4.17 is the statement that a log Jacobian ideal $J_D(f)$ (Definition 4.4.2) is principal. The hypotheses $\mathrm{WLM}(n, k)$ (Definition 4.3.15) and $\mathrm{FLM}(n, k)$ (Definition 4.4.9) ask for this along all valuations. We first show that a class of valuations is enough for the valuations of that class.

**Proposition 3.35.5 (the reduction for a class).** Let $n \ge 1$, and let $\mathcal{C}$ be a class of pairs $(E, v)$, where $E/k$ is a function field of transcendence degree $n$ and $v$ is a valuation of $E/k$. Assume that $\mathcal{C}$ is closed under restriction: if $(E, v) \in \mathcal{C}$ and $E_1 \subseteq E$ is a subfield that contains $k$ with $E/E_1$ finite and purely inseparable, then $(E_1, v|_{E_1}) \in \mathcal{C}$. Assume that the condition of $\mathrm{WLM}(n, k)$, or of $\mathrm{FLM}(n, k)$, holds for each $(E, v) \in \mathcal{C}$, each affine model $A$ and each $f$ as in Definition 4.3.15 or 4.4.9. Then each $(E, v) \in \mathcal{C}$ has local uniformization. The classes given by fixed values of $r$ and $d$, with or without a fixed rank and with or without the condition that $\Gamma$ is finitely generated, are closed under restriction.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $(K, v) \in \mathcal{C}$. Follow the proof of Volume 5, Theorem 4.3.2. It builds a subfield $K_0 = \varphi(L) \subseteq K$ with $K/K_0$ finite and purely inseparable, and a tower $K_0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_r = K$ of purely inseparable steps of degree $p$. It uses the step of degree $p$ (Volume 5, Definition 4.3.1) only for $E = M_{i-1}$, $E' = M_i$, and the restrictions of $v$ to these fields. Each $M_{i-1}$ contains $K_0$, so $K/M_{i-1}$ is finite and purely inseparable, and $(M_{i-1}, v|_{M_{i-1}}) \in \mathcal{C}$. The proof of Volume 5, Theorem 4.3.16, uses $\mathrm{WLM}(n, k)$ only for the field $E$ and the valuation $v$ of the step, and the proof of Volume 5, Theorem 4.4.11, uses $\mathrm{FLM}(n, k)$ in the same way. So the step holds for each $i$, and the proof of Theorem 4.3.2 gives a regular center of $v$ on an affine model of $K/k$ that contains a given finite set $S$. Volume 3, Proposition 4.1.6, gives local uniformization. For the last claim, let $E/E_1$ be finite. By the remark after Definition 3.35.1, $r$ and $d$ are the same for $v$ and $v|_{E_1}$. The group $\Gamma_{v}/\Gamma_{v|_{E_1}}$ is finite [Kuh-book], so the two groups have the same convex subgroups up to this finite index, the same rank, and one is finitely generated if and only if the other is. $\square$

So a proof of the step for the valuations with $\varepsilon = 1$ needs a statement only along these valuations. This is Problem W.

**Problem 3.35.6 (Problem W).** Let $F/k$ be a function field of transcendence degree $n \ge 4$, and let $\nu$ be a valuation of $F/k$ with $\varepsilon = 1$. Let $A$ be an affine model of $F/k$ with $A \subseteq \mathcal{O}_\nu$ whose local ring at the center of $\nu$ is regular, and let $f \in A$ with $f \notin F^p$. Is there an affine model $A'$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$, whose local ring $R'$ at the center of $\nu$ is regular, and a normal crossings divisor $D$ of $R'$ such that $J_D(f)$ is principal? By Volume 5, Corollary 4.4.17, the question is the same as: is $f$ foliated monomial in $R'$ for some such $A'$?

Status: open.

This statement is not in Lean. The Lean library states $\mathrm{WLM}(n, k)$ as `Singularity.WeakLogMonomialization` and $\mathrm{FLM}(n, k)$ as `Singularity.FoliatedLogMonomialization`, for all valuations.

The relation to Volume 5, Section 4.3. If the condition of $\mathrm{WLM}(n, k)$ holds along $\nu$ for $A$ and $f$, then Problem W has a positive answer for $A$ and $f$, because an element that is monomial modulo $p$-th powers is foliated monomial (Volume 5, Proposition 4.4.7, part 2). A positive answer to Problem W for all valuations with $\varepsilon = 1$ of a fixed rank and with a finitely generated group gives local uniformization of these valuations by Proposition 3.35.5. It does not give local uniformization in transcendence degree 4: the rows with $\varepsilon \ge 2$ stay.

The relation to Cossart and Piltant. Cossart and Piltant prove local uniformization in transcendence degree 3 [CP08, CP09], so the step of degree $p$ holds for $n = 3$. Their theorem does not give Problem W or $\mathrm{WLM}(3, k)$ as stated, because these ask for a special form of $f$ and not only for a regular center (Volume 5, Section 4.3, the part "What is known and what is open"). In the language of Section 3.31, a principal $J_D(f)$ with all coordinates as parameters is the statement $\Theta_{x,E}(f) = (x^\gamma)$ with $E$ the boundary of $D$ (Volume 5, Lemma 4.4.3, part 1, gives the basis $x_i\partial_{x_i}$, $\partial_{y_j}$ of the log derivations), and Corollary 3.31.5 shows that this is $\rho = 0$. Section 3.36 reads Cossart's theorem on a base of dimension 3 in the thesis [Cos87]: it gives $\Theta$ good at every point after blowups of regular centers, with no condition on the multiplicity (Theorem 3.36.3). So, granted that theorem, the analogue of Problem W holds in dimension 3 for each valuation with residue field $k$, for $k$ algebraically closed (Theorem 3.36.6). The proof of the thesis has not been checked by the project. In dimension 4 the analogue is Conjecture 2.5.3, which is open.

### Conjecture (a): one dependent variable

In the row $(3, 0)$ with rank 1 and a finitely generated group, Lemma 3.35.4 gives $n - 1$ variables $u_i$ whose values are independent, and one more variable that is dependent: $F/K_0$ is immediate. The first conjecture says that the one dependent variable can be chosen well.

**Conjecture 3.35.7 (Conjecture (a)).** Let $F/k$ be a function field of transcendence degree $n \ge 4$, and let $\nu$ be a valuation of $F/k$ with $r = n - 1$ and $d = 0$.

1. (a-W) For each affine model $A$ of $F/k$ with $A \subseteq \mathcal{O}_\nu$ whose local ring at the center of $\nu$ is regular, and each $f \in A$ with $f \notin F^p$, there is an affine model $A'$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$ whose local ring $R'$ at the center of $\nu$ is regular, such that $f$ is monomial modulo $p$-th powers in $R'$. That is, the condition of $\mathrm{WLM}(n, k)$ holds along $\nu$.
2. (a-H) Assume also that $\nu$ has rank 1 and that $\Gamma$ is finitely generated. Then there are $u_1, \dots, u_{n-1}$ as in Lemma 3.35.4 and $y \in F$ such that $F \subseteq K_0(y)^h$, with $K_0 = k(u_1, \dots, u_{n-1})$. That is, $(F/K_0, \nu)$ is henselian rational, as in Volume 5, Section 4.5.

Status: open. Both forms are open.

This statement is not in Lean.

**Proposition 3.35.8 (what the forms give).** Let $F$ and $\nu$ be as in Conjecture 3.35.7.

1. Let $\nu$ have rank 1 and $\Gamma$ be finitely generated, and let $u_i$ and $K_0$ be as in Lemma 3.35.4. If $y \in F$ is transcendental over $K_0$ and $F \subseteq K_0(y)^h$, then $\nu$ has local uniformization. So (a-H) for $\nu$ gives local uniformization of $\nu$.
2. In item 1, $F$ is finite and separable over $K = K_0(y) = k(u_1, \dots, u_{n-1}, y)$, and the defect of $(F/K, \nu)$ is 1. For $n = 4$ this says that $K$ is a projection of $F$ with zero defect in the sense of Volume 9, Definition 2.5.7.
3. If (a-W) holds for all valuations with $r = n - 1$ and $d = 0$, of transcendence degree $n$ over $k$, then all these valuations have local uniformization.
4. (a-W) for $\nu$ gives a positive answer to Problem W for $\nu$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Item 1. By Lemma 3.35.4, item 3, $F/K_0$ is immediate, so a henselization $F^h$ of $F$ is an immediate extension of $K_0$, and $y \in F^h$ is transcendental over $K_0$. The field $F$ is finitely generated over $k$ and algebraic over $K_0(y)$, so $F/K_0(y)$ is finite, and $F \subseteq K_0(y)^h$ by hypothesis. The part "Local uniformization" of the proof of Volume 5, Theorem 4.8.6, uses only these facts, and not the form of $y$. With the first two facts, the argument of the proof of Volume 5, Theorem 4.5.16, item 2 (Volume 5, Lemma 4.5.7 and Corollary 4.5.6, and Volume 9, Lemma 3.23.13), shows that $y$ has the ball property over $K_0$. Volume 5, Proposition 4.5.15, for $M = F^h$ and $y$, shows that $K_0(y)$ has local uniformization. If $F = K_0(y)$, this is the claim. In the other case Volume 9, Theorem 3.23.11, for $K = K_0(y)$, shows that $F$ has local uniformization. Item 2. The field $K = K_0(y)$ is generated over $k$ by $n$ algebraically independent elements. Since $F \subseteq K^h$ and $K^h/K$ is separable algebraic, $F/K$ is finite and separable. Also $K \subseteq F \subseteq K^h$ gives $F^h = K^h$, so the extension has ramification index, residue degree and defect equal to 1. Item 3 is Proposition 3.35.5 for the class $r = n - 1$, $d = 0$. Item 4 is Volume 5, Proposition 4.4.7, part 2, and Corollary 4.4.17. $\square$

The book does not prove an implication between (a-W) and (a-H) in either direction. The relation is not proved. By item 3, (a-W) for the class gives local uniformization, and then [KK09, Theorem 1.6] (Theorem 3.35.2, item 5) gives $F \subseteq k(T)^h$ for a transcendence basis $T$ of $F/k$. This is weaker than (a-H): (a-H) asks that $T$ contains $n - 1$ elements $u_i$ whose values are a basis of $\Gamma$. For $n = 4$, by item 2, (a-H) gives the hypothesis of Conjecture 2.5.8 (V7), and item 1 gives its conclusion directly for these valuations.

The evidence for Conjecture (a) is the set of cases of (a-H) that the book proves. Volume 5, Theorem 4.8.6, proves (a-H) for each $F$ that is purely inseparable of degree 1 or $p$ over $K_0(x)$ for one $x \in F$, with $y = x$ or $y = zh(x) - R(x)$, where $z^p = g(x)/h(x)$ and $R \in K_0[X]$ is the polynomial of Volume 5, Corollary 4.8.4, for $f = gh^{p-1}$. By Volume 5, Proposition 4.8.7, these are the $F$ for which $K_0F^p$ is a rational function field over $K_0$, and Volume 5, Corollary 4.8.8, states the result for the hypersurface $z^p = f$ with $f \in k(u_1, \dots, u_m, x)$. Volume 5, Theorem 4.5.16, and Corollary 4.5.17 are an earlier case: $F = K_0(x, z)$ with $z^p = g(x^p) + Gx + b$, $G \ne 0$, coefficients in $K_0$, and $y = z'$. Volume 5, Theorem 4.7.17, and Corollaries 4.7.18 and 4.7.19 prove (a-H) for $F = K_0(x, \theta)$ with $\wp(\theta) = f(x)$, $f \in K_0[X] \cap \mathcal{A}$, and $y = x$ or $y = \theta^\natural$. All of them hold for each $m \ge 1$, so for $m = 3$, which is transcendence degree 4 by Lemma 3.35.4. The weight of these proofs is in the cone theorems, Volume 5, Theorems 4.5.14 and 4.7.11, and for Theorem 4.8.6 also in the full normalization, Volume 5, Theorem 4.8.3. The book has no evidence for (a-W) in the open row beyond these cases, through Proposition 3.35.8: it does not prove (a-W) for any valuation with $\varepsilon = 1$ and $n \ge 4$.

Table 2 gives the test data. The column "index" is the dominant index $k_*$ of Volume 5, Sections 4.5, 4.7 and 4.8, when the example computes it. In Examples 4.5.19, 4.8.9, 4.8.10 and 4.8.11 the coefficients lie in the henselization $K$ of $K_0$, and the result is over $K$.

| example | $p$ | $m$ | equation | index | what the book gives |
|---|---|---|---|---|---|
| Volume 5, Example 4.5.18, items 1 to 3 | 2 | 1 | $z^2 = ux^2 + x + b$ | linear term wins for $\lambda > -1$; $\Lambda = \infty$ | $F \subseteq K_0(z)^h$; such fields exist |
| Volume 5, Example 4.5.18, item 4 | 2 | 1 | $z^2 = u^2x^2 + x + b$ | not needed | $z' = z - ux$, $F = K_0(z')$ is rational |
| Volume 5, Example 4.5.18, item 5 | 2 | 2 | $z^2 = u_1x^2 + x + b$, $\nu(u_2) = \sqrt 2$ | $k_* = 1$ | $\Lambda > -1$ for each such $F$ with $\Lambda < \infty$ |
| Volume 5, Example 4.5.19 | any | any | $z^p = x(x + G_1)^p$, $G_1 \in K$ | $p$ for finitely many peeling steps, then 1; the number of steps depends on $x$ | $F_2 = K(z')$ with $z' = z/(x + G_1)$; also Example 4.8.9 |
| Volume 5, Example 4.7.21 | 2 | 1 | $\wp(\theta) = u^{-3}x^2 + x$ | $\Lambda = \infty$ | $K(x)^h = K(\theta)^h$ |
| Volume 5, Example 4.7.22, item 1 | 2 | $\ge 1$ | $\wp(\theta) = u_1^{-2}x^2 + u_1^{-1}x + b$ | the pass kills the linear term | $F \subseteq K(x)$ |
| Volume 5, Example 4.7.23 | 2 | 2 | $\wp(\theta) = u_1^{-1}x^2 + x$ | $k_* = 2$ for $1/2 < \Lambda < 1$ | $\Lambda \le 1/2$ is impossible; $\Lambda > 1/2$ gives $M_* > 0$ and $\theta \in K(x)^h$; the case $1/2 < \Lambda < 1$ exists in the Hahn field |
| Volume 5, Example 4.7.24 | 2 | $\ge 2$ | $\wp(\theta) = u_1^{-2}x^6 + Gx$ | not known | outside $\mathcal{A}$; the peeling is not known; open |
| Volume 5, Example 4.8.9 | any | any | $z^p = x(x + G_1)^p$, $G_1 \in K$, $\Lambda < \infty$ | at the center 0 the index $p$ can be dominant (no such $x$ is constructed); after $z' = z - c_0(x - c)$ with $c$ near $x$, $k_* = 1$ | one change gives $x \in K(z')^h$, here without the cone theorem |
| Volume 5, Example 4.8.10 | 2 | $\ge 2$ | $z^2 = x^7 + dx^6 + w^6x + b$ | $k_* = 2$ at the center 0 for some $x$; such $x$ exists for $m = 2$ | the normalization at the center 0 does nothing; at a center near $x$, $z' = z - c_0(x^3 - c^3)$; the center matters |
| Volume 5, Example 4.8.11 | 2 | any | $z^2 = ax^3 + dx^2 + Gx + b$ | 1 after $z' = z - r(x - c)$ with $\nu(x - c) \ge \lambda_1$ | the threshold $\lambda_1$ and a check of Step 1 of Theorem 4.8.3 |
| Volume 5, Example 4.8.12 | 3 | 2 | $z^3 = x^4 + (u_1 - 1)x$ | 3 is possible at the center 0; 1 at the center 1 for each $x$ with $\Lambda < \infty$ | $K_0(x, z) \subseteq K_0(z - x)^h$ |

Table 2. Test data for Conjecture (a).

Only the examples with $m \ge 3$ are in transcendence degree 4 or more. Of the rows of Table 2, Example 4.5.19, Example 4.7.22, item 1, Example 4.7.24 and Examples 4.8.9, 4.8.10 and 4.8.11 allow $m = 3$. Example 4.7.24 is open. For the other rows of this list the book gives henselian rationality over $K$: Example 4.7.22, item 1, gives $F \subseteq K(x)$, and for the examples with $z^p = f(x)$ and $f \in K[X]$, Example 4.5.19 or Volume 5, Corollary 4.8.4, gives $x \in K(z')^h$ for one $z' = z - R(x)$. When the coefficients lie in $K_0$, Theorem 4.8.6 gives (a-H). None of the rows is a counterexample.

Decision: continue. The reason is that each tested equation that the book can decide gives henselian rationality, over $K_0$ or over its henselization $K$, the first open equation (Example 4.7.24) is explicit and small, and a negative answer for it would be a concrete counterexample. The open items at the end of Volume 5, Section 4.8, give the next tests: the separable step for a general polynomial (Question 4.7.25 stays open), a tower of steps, also a mixed tower with purely inseparable and Artin-Schreier steps, an equation $z^p = f$ with $f \in K(x)^h \setminus K(x)$, and a base that is not $k(u_1, \dots, u_m)$ with the monomial valuation.

What would be a counterexample. To (a-H): a field $F$ of transcendence degree $n \ge 4$ with a valuation of rank 1, $\Gamma \cong \mathbb{Z}^{n-1}$, $d = 0$, such that no choice of $u_1, \dots, u_{n-1}$ and $y$ gives $F \subseteq K_0(y)^h$. Such a field contradicts Conjecture 2.3.1 for $n = 4$ only if it also has $F \not\subseteq k(T)^h$ for each transcendence basis $T$ of $F/k$, by [KK09, Theorem 1.6]. To (a-W): a valuation with $r = n - 1$ and $d = 0$, a model $A$ and an element $f$ such that no $R'$ makes $f$ monomial modulo $p$-th powers. Such a counterexample does not contradict local uniformization.

### Conjecture (b): the truncated form

Conjecture (a-W) asks for an exact equation $f = h^p + g^pux^a$. Along a valuation with defect the values $v(f - h^p)$ have no maximum (Volume 5, Section 4.3, the part "What is known and what is open", and Theorem 4.6.6), and the methods of Sections 4.5 to 4.7 control the terms of $f$ only below a given value. The second conjecture asks for the monomial form only up to a value.

**Definition 3.35.9 (monomial up to $\gamma$).** Let $R$ be a regular local ring of characteristic $p$ with fraction field $E$, let $v$ be a valuation of $E$ that dominates $R$, with value group $\Gamma$, and let $\gamma \in \Gamma$. An element $f \in R$ is *monomial modulo $p$-th powers up to $\gamma$ in $R$* if there are $h, g, u, e \in R$, a regular system of parameters $x_1, \dots, x_d$ of $R$ and integers $a_1, \dots, a_d \ge 0$, with $u$ a unit and $g \ne 0$, such that
$$f = h^p + g^p\,u\,x_1^{a_1} \cdots x_d^{a_d} + e, \qquad v(e) > \max(\gamma, v(g^pux^a)),$$
and the condition of the ramified type or of the residual type of Volume 5, Definition 4.3.4, holds for $u$ and $a$.

This statement is not in Lean.

**Lemma 3.35.10.** Let $R$, $v$ and $f$ be as in Definition 3.35.9, and let $\gamma' \le \gamma$ in $\Gamma$.

1. If $f$ is monomial modulo $p$-th powers in $R$, then $f$ is monomial modulo $p$-th powers up to $\gamma$ for each $\gamma \in \Gamma$.
2. If $f$ is monomial modulo $p$-th powers up to $\gamma$, then it is so up to $\gamma'$.
3. Let $\theta$ be a $p$-th root of $f$, let $w$ be an extension of $v$ to $E(\theta)$, and assume that $E(\theta)/E$ is immediate for $w$. Then $v(f - h^p) \in p\Gamma$ for each $h \in E$ with $h^p \ne f$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Item 1: take $e = 0$. Item 2: the condition on $v(e)$ is weaker for $\gamma'$. Item 3: $f - h^p = (\theta - h)^p$, so $v(f - h^p) = pw(\theta - h)$, and $w(\theta - h)$ lies in the value group of $w$, which is $\Gamma$. $\square$

Item 3 shows one restriction on the truncated form in the defect case. If the step is immediate and the truncated form holds with $f - h^p = g^pux^a + e$, then $v(f - h^p) = v(g^pux^a)$, so $v(ux^a) \in p\Gamma$. In the ramified type some $a_i$ is prime to $p$, so the values of the parameters $x_i$ must be linearly dependent modulo $p\Gamma$. This is possible, for example when one parameter has a value that is a combination of the values of the others.

**Conjecture 3.35.11 (Conjecture (b)).** Let $F/k$ be a function field of transcendence degree $n \ge 4$, and let $\nu$ be a valuation of $F/k$ with $r = n - 1$ and $d = 0$. Let $A$ be an affine model of $F/k$ with $A \subseteq \mathcal{O}_\nu$ whose local ring at the center of $\nu$ is regular, and let $f \in A$ with $f \notin F^p$. Then for each $\gamma \in \Gamma$ there is an affine model $A'_\gamma$ with $A \subseteq A'_\gamma \subseteq \mathcal{O}_\nu$, whose local ring $R'_\gamma$ at the center of $\nu$ is regular, such that $f$ is monomial modulo $p$-th powers up to $\gamma$ in $R'_\gamma$.

Status: open.

This statement is not in Lean.

By Lemma 3.35.10, item 1, Conjecture (a-W) implies Conjecture (b), and so a counterexample to (b) is a counterexample to (a-W). For $\gamma$ below the values $v(f - h^p)$ that occur, the condition is a condition on the leading term of $f - h^p$ on $R'_\gamma$. The content is at large $\gamma$, above $\delta(f) = \sup_h v(f - h^p)$ of Volume 5, Definition 4.6.2, when this supremum is finite. The book does not prove that Conjecture (b) gives local uniformization. The monomial step, Volume 5, Theorem 4.3.14, needs the exact form, and we do not know how to pass from the truncated form for all $\gamma$, with models that depend on $\gamma$, to the exact form or to a regular center upstairs.

The evidence for Conjecture (b) is weak, and we say so. It consists of statements on leading terms and on approximation up to a value.

1. Proposition 3.31.19 gives (D) for value group $\mathbb{Z}$, with or without defect, in dimension 4. By Theorem 3.31.2 and Corollary 3.31.5, (D) is an exact principal form of $\Theta_{x,E}$. This is evidence for the exact form when $\Gamma = \mathbb{Z}$, which has $\varepsilon = 3$ and not $\varepsilon = 1$.
2. Section 3.33, Theorem 3.33.4, gives (D) for the instances of $\mathrm{PILU}_4$ under the hypothesis (H1) of Definition 3.33.3: the valuation is formally monomial on some model, with weights $\gamma_1, \dots, \gamma_r$ that are linearly independent over $\mathbb{Q}$, so that its restriction to $L$ has rank 1 and the value group $\bigoplus_i\mathbb{Z}\gamma_i$. For $r = 3$ this restriction has $\varepsilon = 1$, and by Remark 3.33.5, item 3, the extension can have defect. This is evidence for the exact form along some valuations with $\varepsilon = 1$. It needs (H1), which the book does not prove for these valuations, and it does not give local uniformization.
3. Volume 5, Theorems 4.5.14 and 4.7.11 and Corollary 4.7.12 say that, in the setting of Sections 4.5 and 4.7, the leading term of the dominant Hasse derivative is a $p$-th power or the linear term is dominant. This is a statement on one leading term.
4. Volume 5, Proposition 4.7.6 gives the exact condition for approximation by $\wp$ up to a value $\sigma$. This is a truncated statement of the kind that Conjecture (b) asks for, for the Artin-Schreier step.
5. Volume 5, Theorem 4.6.6 says that in the defect case $\delta(f)$ is not a maximum, so the exact form with $e = 0$ cannot come from one best $h$. This is why (b) is stated with a truncation.

| test | $p$ | $\Gamma$ | data | what the book gives | decides (b)? |
|---|---|---|---|---|---|
| Proposition 3.31.19 | any | $\mathbb{Z}$ | any instance in dimension 4 | (D) on a model after point blowups | no: $\varepsilon = 3$ |
| Section 3.33, Theorem 3.33.4 | any | $\bigoplus_i\mathbb{Z}\gamma_i$, rank 1 | an instance in dimension 4 under (H1) | (D) on a model after a toric chart and blowups | no: (H1) is an extra hypothesis |
| Volume 5, Example 4.6.8 | any | $\mathbb{Z}$ | $K = k(t, s)$ with $s \in k[[t^p]]$ transcendental, $\delta = \infty$ | the type of F. K. Schmidt: the values of $f - h^p$ are not bounded | no: transcendence degree 2 |
| Volume 5, Example 4.6.9 | any | $\mathbb{Z}$ | two cases with a maximum | ramified step, exact form | no: no defect |
| Volume 5, Example 4.6.10 | any | $\mathbb{Z}[1/p]$ | perfect hull of $k((t))$ | each extension of degree $p$ is immediate | no: not a function field |
| Volume 5, Theorem 4.5.14 | any | $\mathbb{Z}^m$ | $z^p = f(x)$, $\Lambda < \infty$ | leading term of $f_{k_*}(x)$ is a $p$-th power if $k_* = p^a$, $a \ge 1$ | no: one leading term |
| Volume 5, Corollary 4.7.12 | any | $\mathbb{Z}^m$ | $\wp(\theta) = f(x)$, $\Lambda < \infty$ | three cases | no: one leading term |

Table 3. Test data for Conjecture (b).

No row of Table 3 decides Conjecture (b), and no row is a counterexample.

Decision: continue. The reason is that Conjecture (b) is weaker than (a-W), each instance for a fixed $\gamma$ is a finite question on a model, and the truncations of Lemma 4.5.8 and the orbit condition of Proposition 4.7.6 of Volume 5 give a way to compute such instances. A counterexample to (b) would refute (a-W) as well.

What would be a counterexample: a valuation $\nu$ with $r = n - 1$ and $d = 0$, a model $A$, an element $f$ and a value $\gamma$ such that no regular model $A'_\gamma$ that dominates $A$ makes $f$ monomial modulo $p$-th powers up to $\gamma$.

### A list for an outside expert

The new statements of Volume 5, Sections 4.5 to 4.8 that the report uses, with the step that carries the weight of each proof. Section 4.6 has no new statements: Statements 4.6.1 to 4.6.10 are classical.

- Volume 5, Lemma 4.5.13 (the cone lemma). A finite set of cone relations bounds a set of lattice points. Weight: the bound. Lean: `Singularity.finite_of_cone_relations`.
- Volume 5, Theorem 4.5.14 (the cone theorem). If $\Lambda < \infty$ and $k_* = p^a$ with $a \ge 1$, then $\mu_{k_*} \in p\mathbb{Z}^m$. Weight: Step 2, the class of the coefficient through the $p$-basis (Lemma 4.5.2), and Steps 3 and 4, the relation between the exponents of successive truncations and the cone lemma.
- Volume 5, Theorem 4.5.16. For $z^p = g(x^p) + Gx + b$, the element $z'$ gives $F \subseteq K_0(z')^h$ and local uniformization. Weight: after the change $z'$, no coefficient has a term of the class 0, so a dominant index $p^a$ contradicts Theorem 4.5.14; then Proposition 4.5.12 (Hensel). Item 2 rests on the ball property, from Lemma 4.5.7, Corollary 4.5.6 and Volume 9, Lemma 3.23.13.
- Volume 5, Corollary 4.5.17. The additive case. Weight: Theorem 4.5.16.
- Volume 5, Proposition 4.7.6. The orbit condition $N_e(b) = 0$ for approximation by $\wp$ up to $\sigma$. Weight: the orbits $e, pe, p^2e, \dots$ of the exponents.
- Volume 5, Theorem 4.7.11 (the cone theorem for $M_* \le 0$). Weight: the orbit relation of Step 2, where $j \ge 1$ is excluded unless $M_* = 0$, and then the cone lemma.
- Volume 5, Corollary 4.7.12. The three cases. Weight: Theorem 4.7.11 and Corollary 4.7.9.
- Volume 5, Theorem 4.7.17. For $f \in \mathcal{A}$, henselian rationality and local uniformization. Weight: Lemma 4.7.16 shows that after the pass the leading term is not a $p$-th power, which contradicts Theorem 4.7.11.
- Volume 5, Corollaries 4.7.18 and 4.7.19. Two terms and the additive case. Weight: Theorem 4.7.17.
- Volume 5, Theorem 4.8.3 (the full normalization). If $\Lambda < \infty$ and $f' \ne 0$, then one change $z' = z - R_c(x)$ at a center $c$ with $\nu(x - c) \ge \lambda_1$ makes the linear term dominant, and $\lambda_1$ depends only on $f$ and $x$. Weight: Step 1, the terms of $B_q(x)$ with $p \nmid j$ have a large value, by Lemma 4.5.10 and the choice of $\lambda_1$; Step 2, $A_q(x)$ has no part of the class 0, by (V); Step 3, a dominant index $p^a$ with $a \ge 1$ then contradicts Theorem 4.5.14.
- Volume 5, Theorem 4.8.6 (the step of degree $p$ over $K_0(x)$). Each $F$ that is purely inseparable of degree 1 or $p$ over $K_0(x)$ has $F \subseteq K_0(y)^h$ and local uniformization. Weight: Corollary 4.8.4, that is, Theorem 4.8.3 and then Proposition 4.5.12 (Hensel), and Lemma 4.8.5 for $f' = 0$; then the ball property of $y$, Proposition 4.5.15 and Volume 9, Theorem 3.23.11.

The new statements of this section are Proposition 3.35.3, Lemma 3.35.4, Proposition 3.35.5, Proposition 3.35.8 and Lemma 3.35.10. Their proofs are short. The step that needs the most care is the claim in Proposition 3.35.5 that the proofs of Volume 5, Theorems 4.3.2, 4.3.16 and 4.4.11 use the hypothesis only for the fields of the tower.

The cited theorems, where they are published, and the hypotheses that the book uses.

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used with: an Abhyankar valuation, a residue field separable over $k$.
- [Cut20] S. D. Cutkosky, published in Michigan Math. J. 71 (2022), 859-891. Used with: an Abhyankar valuation, no condition on the residue field.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: the main theorem (Volume 5, Theorem 5.1.2); Theorem 1.5 with $k$ perfect and $F \subseteq F_0^c$ for an Abhyankar subfield $F_0$ (Volume 9, Theorem 3.23.2); Theorem 1.6 with residue field $k$.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2 (Volume 5, Theorem 4.1.1), for a finitely generated extension $K/k$, through Volume 5, Proposition 4.1.2.
- [CP08, CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II, J. Algebra 320 (2008), 1051-1082, and 321 (2009), 1836-1976. Used: local uniformization in transcendence degree 3 over each field of characteristic $p$ (Volume 3, Theorem 4.1.5), as a cited theorem.
- [Cos87, Pos24] Cossart's theorem on a base of dimension 3, in the form of Section 3.36. Used only in the remark on dimension 3 after Problem 3.35.6.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160, and [NS14] J. Novacoski and M. Spivakovsky. Used only in Theorem 3.35.2, item 7, and in the column "literature" of Table 1. This report does not use them in a proof.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508, Theorems 1.2 and 1.3. Used only in Theorem 3.35.2, item 6. The theorems need a tame or separably tame base, and the bases of this report are neither.
- [Kuh-book] F.-V. Kuhlmann, the book on valuation theory. Used for Hölder's theorem in Lemma 3.35.4, for the finite index of the value groups in Proposition 3.35.5, and, through Volume 5, Section 4.5, for henselizations and Hahn fields.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used through Volume 5, Lemma 4.6.5 and Section 3.23, for pseudo Cauchy sequences.

### What this report does not prove

- It does not prove the open case. Conjecture (a), in both forms, and Conjecture (b) are open, and Problem W is open.
- Local uniformization and resolution of singularities in characteristic $p$ and in dimension 4 or more are open (Volume 9, Conjecture 2.3.1). Nothing in this report changes that.
- For the row $\varepsilon = 1$ the book has a method only for the fields of one step over a base as in Lemma 3.35.4 (Table 1): a purely inseparable step of degree $p$ over $K_0(x)$ (Volume 5, Theorem 4.8.6), an Artin-Schreier step $\wp(z) = f(x)$ with $f \in \mathcal{A}$ (Volume 5, Theorem 4.7.17), and the fields with $F \subseteq K_0(y)^h$. It does not prove that each such valuation has such a presentation. Volume 5, Section 4.8, does not treat a tower of steps or the separable step for a general polynomial.
- For defect number 2 or more and rank 1 the book has no general method. It has two exceptions: the value group $\mathbb{Z}$ (Proposition 3.35.3), and $\Gamma \cong \mathbb{Z}^2$ with the ball property at both steps of a projection (Theorem 3.23.15 and Corollary 3.23.16). Each valuation of rank at least 2 has local uniformization by Corollary 3.43.10.
- It does not prove an implication between (a-W) and (a-H), and it does not prove that Conjecture (b) gives local uniformization.
- It does not prove that the reduction to rank one [Tem23, NS14] keeps the numbers $r$ and $d$.

### Exercises

1. Let $n = 4$ and let $\nu$ be the monomial valuation of $k(x_1, \dots, x_4)$ with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$, $\nu(x_3) = \sqrt 3$, and $\nu(x_4) = \sqrt 5$. Compute $r$, $d$ and $\varepsilon$.
2. Let $\phi \in k[[x]]$ be transcendental over $k(x)$, and let $\nu$ be the valuation of $k(x, y)$ given by the embedding $y \mapsto \phi$ into $k((x))$, with $\nu(x) = 1$. Show that $\Gamma = \mathbb{Z}$ and that the residue field is $k$, and follow the proof of Proposition 3.35.3 for $y$ and $t = x$.
3. In the proof of Lemma 3.35.4, let $n = 3$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$. Show that $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt 2 - 1$ is a basis of positive elements.
4. Check that the class of the valuations with $r = 3$, $d = 0$, rank 1 and $\Gamma$ finitely generated is closed under restriction in the sense of Proposition 3.35.5.
5. Let $p = 2$, $R = k[x_1, x_2]_{(x_1, x_2)}$ and $f = x_1^2 + x_1^3x_2 + x_2^5$. Find $h$, $g$, $u$ and $a$ that show that $f$ is monomial modulo squares up to $\gamma$ for a monomial valuation with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$ and $\gamma = 4$.
6. In Example 4.5.18, item 5, of Volume 5, with $m = 3$ and $\nu(u_3) = \sqrt 3$, show that the same argument gives $\Lambda > -1$ for each such $F$ with $\Lambda < \infty$.

### Status

This section is a report. Theorem 3.35.2 is cited. Proposition 3.35.3, Lemma 3.35.4, Propositions 3.35.5 and 3.35.8 and Lemma 3.35.10 are proved here, with short proofs from cited theorems and from Volume 5, Chapter 4. Problem 3.35.6 and Conjectures 3.35.7 and 3.35.11 are open. Definitions 3.35.1 and 3.35.9 are new names. None of the statements of this section is in Lean, and the map has no nodes for them yet. An outside expert has not yet read the result.

### Notes and references

The report answers tamnd/singularity-handbook#363. It uses only statements of this handbook and published theorems. The defect number is the gap in the Abhyankar inequality of Volume 3, Chapter 2. The setting of Sections 4.5 to 4.8 of Volume 5 is the base of Lemma 3.35.4. The dependent and the independent defect of Kuhlmann [Kuh10b] are not used here; Volume 5, Section 4.7, lists them as an open item. The part on dimension 3 after Problem 3.35.6 follows Section 3.31, and the steps of [CP08, CP09] were not read for it [U].
