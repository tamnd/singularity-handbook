---
title: The theorem and the plan
nodes: []
sources: [Kap42, KK05, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This chapter proves one theorem, Theorem 10.1.1. The theorem is Theorem 3.58.7 of Section 3.58. Section 3.58 is a research record, and its proof cites steps of other proofs, mainly the proof of Proposition 3.45.10. This chapter writes the theorem and its proof again as one text for graduate students. Each step of the proof is written in full, and each fact from commutative algebra that the proof uses is proved or quoted with a precise reference. This section states the theorem, explains why it matters, and gives the plan of the proof.

### Setting

In this chapter $k$ is a field. We do not fix its characteristic, and we do not assume that $k$ is perfect or algebraically closed. A valued function field over $k$ is a finitely generated field extension $F$ of $k$ with a valuation $\nu$ that is trivial on $k$. Section 10.2 recalls this notion, the states, the monomials and the property M in full. For a valued field $E$ and an element $t$ of a valued field extension of $E$, a pseudo Cauchy sequence (pCs) in $E$ with the limit $t$ is a family $(c_\rho)$ in $E$ that comes nearer and nearer to $t$, and it is of transcendental type if the value of each polynomial over $E$ is constant along the sequence from some index on. Section 10.3 gives the precise definitions.

### The theorem

**Theorem 10.1.1 (M goes up along a step of transcendental type).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$, and let $t \in F$ be a limit of a pCs in $E$ of transcendental type. If M($E$) holds, then M($E(t)$) holds. In addition, $t$ is transcendental over $E$, the extension $E(t)|E$ is immediate, and a pCs in $E$ with the limit $t$ is of transcendental type over $E$ if and only if it is of transcendental type over the henselization $E^h$ inside $F^h$.

This is Theorem 3.58.7.

Status: a result of this project. It is the form, for the property M, of a known step: [KK09, Lemma 3.9] treats immediate transcendental steps of transcendental approximation type in the language of smooth uniformization. The proof is new in this form, and it is not yet in a journal. The proof does not use [KK09, Lemma 3.9]. The proof of Theorem 3.58.7 was read line by line inside the project (research notes, full-reading-2-chapter3), and the reading found no false step. The proof in this chapter was read line by line inside the project (research notes, full-reading-1-chapter10). That reading found no mathematical gap, and it corrected local errors in the remarks and exercises. An outside expert has not read it.

Lean: the statement is `Singularity.PropertyMPseudoLimitStep` in the module `Singularity.Valuation.PropertyM` of tamnd/singularity-lean (issue tamnd/singularity-lean#677). For $F = E(t)$ and a pCs indexed by $\mathbb{N}$, the main claim M($E(t)$) is proved in Lean with no hypothesis, as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (PR #717). The transcendence of $t$ is `Singularity.IsTranscendentalPseudoLimit.transcendental` (PR #517). For a pCs indexed by $\mathbb{N}$, the other claims are also proved in Lean, each as a separate theorem (PR #730). The claim M($E(t)$) for a subfield $E(t) \subseteq F$ is `Singularity.T9Subfield.hasPropertyM_adjoin`. The claim that $E(t)|E$ is immediate is `Singularity.T9Immediate.isImmediateWithin_adjoin`. The claim on $E^h$ is `Singularity.T9Henselization.isTranscendentalType_henselization_iff`, with an algebraic closure of $F^h$ in place of $F^h$. For a pCs indexed by any totally ordered set $\Lambda$ with no largest element, the theorem is proved in Lean as well (PR #770). The statement for $F = E(t)$ is `Singularity.PropertyMPseudoLimitStepFamily`, and its proof is `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds`. The claims M($E(t)$) for a subfield, $t$ transcendental and $E(t)|E$ immediate are `Singularity.T9Family.stepOfTranscendentalType`, and the claim on $E^h$ is `Singularity.T9Family.isTranscendentalTypeFamily_henselization_iff`. These forms ask that $W$ have rank one, because they pass to a cofinal subsequence indexed by $\mathbb{N}$. Section 10.8 describes the Lean proofs.

The proof is in Section 10.6. The theorem has two parts of a different nature. The last three claims ($t$ is transcendental, $E(t)|E$ is immediate, and the comparison with $E^h$) are facts on pseudo Cauchy sequences. Section 10.3 proves them. The first claim, M($E(t)$), is the main claim, and Sections 10.4 to 10.6 prove it.

**Remark 10.1.2 (the form in Lean).** In tamnd/singularity-lean, `Singularity.PropertyMPseudoLimitStep` is a proposition, not an axiom. It takes a field $E$ over $k$, a field $F$ over $E$ with `IsFunctionField k F`, a valuation subring $W$ of $F$ that contains $k$ and has `ringKrullDim W = 1`, and an element $t$ with $F = E(t)$. The pCs is indexed by $\mathbb{N}$. The hypothesis is M for the valuation of $E$, and the conclusion is M for $W$. So the Lean form is the main claim of Theorem 10.1.1, M($E(t)$), in the case where $F = E(t)$ and the index set of the pCs is $\mathbb{N}$. A valuation ring of Krull dimension one is a valuation ring of rank one, so Theorem 10.1.1 implies the Lean form. The converse needs two facts: a pCs in a field of rank one has a cofinal subsequence indexed by $\mathbb{N}$, and the theorem for $F = E(t)$ gives the theorem for a larger $F$. Both facts are easy on paper (Lemma 10.3.8, part 2, and Lemma 10.2.2). The first fact is in Lean for a pCs with a limit (`Singularity.T9Family.exists_cofinal_nat`, PR #770, Section 10.8, Proposition 10.8.18). With it, Lean proves the form `Singularity.PropertyMPseudoLimitStepFamily`, in which the pCs is indexed by any totally ordered set $\Lambda$ with no largest element (`Singularity.T9Family.propertyMPseudoLimitStepFamily_holds`, Theorem 10.8.23). Lean does not use the second fact: `Singularity.T9Subfield.hasPropertyM_adjoin` (PR #730) proves M($E(t)$) for a subfield $E(t) \subseteq F$ directly, for a pCs indexed by $\mathbb{N}$. Section 10.8 describes the Lean proof `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` of the Lean form (PR #717). It compares each hypothesis of the Lean form with Theorem 10.1.1, and it shows that the Lean proof does not use `IsFunctionField k F`, `ringKrullDim W = 1` or the hypothesis that $W$ contains $k$ (Remark 10.8.2).

Status: a comparison of two statements. It is a result of this project.

This statement is not yet in Lean.

### Why the step matters

Let $(F, \nu)$ be a valued function field over $k$, with value group $\Gamma_F$ and residue field $\kappa_F$. The *transcendence defect* of $F$ is
$$\operatorname{trdeg}_kF - \operatorname{rr}\Gamma_F - \operatorname{trdeg}_k\kappa_F,$$
where $\operatorname{rr}$ is the rational rank. By the Abhyankar inequality it is at least $0$. The valuations with transcendence defect $0$ are the Abhyankar valuations, and for them local uniformization is known in every characteristic [KK05]. So an induction on the transcendence defect is a natural route to local uniformization. A finite extension does not change the transcendence defect. An immediate transcendental step $E \subseteq E(t)$ raises it by one, because it raises the transcendence degree by one and keeps the values and the residues. So an induction on the transcendence defect has to cross immediate transcendental steps.

Each immediate transcendental step is of one of two kinds (Lemma 10.3.9), by the theory of Kaplansky [Kap42]. Either $t$ is a limit of a pCs in $E$ of transcendental type, or the approximation type of $t$ over $E$ is algebraic. Theorem 10.1.1 crosses the steps of the first kind, for the property M. It does not cross the steps of the second kind. Section 10.7 gives an explicit step of the second kind over a base with M (Proposition 10.7.4), and it shows the line where the proof stops.

The project plan has the targets T5 and T9 for this question. Target T5 asks for M($k(x, t_1, t_2)$), where $k(x)$ has a monomial valuation, $t_1$ is immediate over $k(x)$, and $t_2$ is immediate over $k(x, t_1)$ at a finite distance. This is a case of transcendence defect 2. Target T9 is the first case of Target T5: the step from $k(x, t_1)$ to $k(x, t_1, t_2)$ when $t_2$ is a limit of a pCs of transcendental type. Theorem 10.1.1 is the statement of Target T9. The other cases are studied in Section 3.59 (the step of algebraic type) and Section 3.60 (a purely inseparable step at the second level). They are open.

The property M matters because it gives local uniformization. If M($F$) holds, then for each finite set $Z$ in the valuation ring of $F$ there is a regular local ring, essentially of finite type over $k$, that contains $Z$ and is dominated by $\nu$ (Lemma 3.45.6). So Theorem 10.1.1 and Lemma 3.45.6 give local uniformization for each valued function field that is reached from a field with M by steps of transcendental type (Corollary 10.7.7).

### The idea of the proof

The proof is a variant of the proof of Proposition 3.45.10, the dense case. In the dense case, $E$ is dense in $E(t)$, and there are elements $c \in E$ as near to $t$ as we like. Take a finite set $Z$ of nonzero polynomials over $E$. Choose $c$ very near to $t$ and $\mu \in E$ with a positive value, and put $t' = (t - c)/\mu$. The Taylor formula gives
$$g(t) = g(c) + \sum_{i \ge 1}g^{[i]}(c)\mu^it'^i \quad (g \in Z),$$
with coefficients in $E$. If $c$ is near enough to $t$, the constant term $g(c)$ has the smallest value. By M($E$) the finitely many coefficients are monomials in a regular local ring $R_E$ of $E$, and they are totally ordered by divisibility. Then $g(t)$ is $g(c)$ times a unit of the ring $R_E[t']$ localized at $(\mathfrak{m}, t')$, and so $g(t)$ is a monomial there.

Density is used at one place only: to find a center $c$ such that the constant term $g(c)$ has the smallest value for each $g \in Z$. If $t$ is a limit of a pCs of transcendental type, the lemma of Kaplansky gives such a center, far out in the sequence (Lemma 10.3.7). The new parameter is $t' = (t - c_\sigma)/\mu$, where $\nu(\mu) = \nu(t - c_\rho)$ for two indices $\rho < \sigma$ far out in the sequence (Lemma 10.4.1). Then the rest of the proof of the dense case works with no change.

### The plan

The proof has five steps. Section 10.6 gives them in full.

1. Step 1. For a finite set $Z$ of nonzero polynomials, choose a center $c$ and a scale $\mu$ by the Taylor bound (Lemma 10.4.1). Then use M($E$) once, to make the coefficients of the Taylor expansions monomials of one state $(R_E, D_E)$ of $E$, totally ordered by divisibility. Put $R' = R_E[t']_{(\mathfrak{m}, t')}$.
2. Step 2. The pair $(R', D_E)$ is a state of $E(t)$. This is the regularity of a polynomial extension of a regular local ring (Theorem 10.5.2), together with the domination by $\nu$ (Lemma 10.5.4).
3. Step 3. Each $g(t)$ with $g \in Z$ is $g(c)$ times a unit of $R'$. So it is a monomial of $(R', D_E)$.
4. Step 4. The elements $g(t)$, $g \in Z$, are totally ordered by divisibility in $R'$.
5. Step 5. Given a state $(A_0, D_0)$ of $E(t)$ and a finite set $\Sigma \subseteq E(t)^\times$, choose $Z$ from the numerators and denominators of the generators of $A_0$, of the elements of $D_0$ and of $\Sigma$. Steps 1 to 4 for this $Z$ give a state that is later than $(A_0, D_0)$ and in which $\Sigma$ is a totally ordered set of monomials.

### The dependence of the sections

Section 10.2 recalls the definitions of Section 3.45 and proves the rules (U), (C) and (D). Section 10.3 proves the lemma of Kaplansky in the Hasse form and the facts on approximation types. Section 10.4 proves the Taylor bound from the lemma of Kaplansky. Section 10.5 proves the regularity of the polynomial extension. It does not depend on Sections 10.3 and 10.4. Section 10.6 puts the parts together. Section 10.7 checks each step on explicit examples with $p = 2$, and it shows where the proof stops for a step of algebraic type.

### What the proof uses, and what it does not use

The proof uses these results.

- M($E$), once, in Step 1.
- The lemma of Kaplansky (Lemma 10.3.7). We prove it in full.
- The Taylor formula for the Hasse derivatives (Lemma 10.3.2). We prove it in full.
- Krull's height theorem, in the form "the dimension of a Noetherian local ring is at most the number of generators of its maximal ideal", and the Hilbert basis theorem. We quote them from [Mat] and [AM69] in Section 10.5.
- For the claim on the henselization only: a valued field of rank one is dense in its henselization. Section 10.9 proves this (Theorem 10.9.5).

The proof does not use these hypotheses.

- It does not use that $k$ is algebraically closed or perfect.
- It does not use the characteristic of $k$. It has no condition of separability and no $p$-basis. The extension $E(t)|E$ is purely transcendental, so it is separable.
- It does not use density. The dense case is a special case (Remark 10.3.10).
- The proof of M($E(t)$) does not use that the rank is one. Rank one enters only through the setting of Section 3.45 and through the claim on the henselization (Remark 10.6.3).

### What this section does not prove

- It does not prove Theorem 10.1.1. Section 10.6 proves it.
- It does not treat the step of algebraic type. For a base $E$ with M and an element $t$ with an algebraic approximation type over $E$, we do not know in general whether M($E(t)$) holds (Section 3.59).
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. That problem is open.
- It gives no new case of local uniformization. The steps of transcendental type are handled in another language in [KK09].

### Status

- Theorem 10.1.1 is Theorem 3.58.7. It is a result of this project. The proof is new in this form, and it is not yet in a journal. It was read inside the project only (research notes, full-reading-2-chapter3 and full-reading-1-chapter10).
- Remark 10.1.2 compares the handbook form with the Lean form. `Singularity.PropertyMPseudoLimitStep` is proved in Lean with no hypothesis (`Singularity.T9Assembly.propertyMPseudoLimitStep_holds`, PR #717). For a pCs indexed by $\mathbb{N}$, the claims of Theorem 10.1.1 that $E(t)|E$ is immediate and on $E^h$, and the form for a subfield $E(t) \subseteq F$, are proved in Lean (PR #730). For a pCs indexed by any $\Lambda$, all claims of Theorem 10.1.1 are proved in Lean through the passage to a cofinal subsequence indexed by $\mathbb{N}$ (`Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` and `Singularity.T9Family.stepOfTranscendentalType`, PR #770). Section 10.8 gives the status of each part.

### Notes and references

The method is the method of Knaf and Kuhlmann [KK09], with the lemma of Kaplansky in place of density. The division of immediate transcendental steps into steps of transcendental type and of algebraic type is due to Kaplansky [Kap42].

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: pseudo Cauchy sequences, their type, and the lemma on the values of a polynomial.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS (4) 38 (2005), 833-846. Used: the case of transcendence defect $0$, for the motivation only.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Lemma 3.9, for comparison only.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used: through Volume 5, Corollary 4.5.6, in the examples of Section 10.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hölder's theorem, henselizations, and the density of a field of rank one in its henselization.
