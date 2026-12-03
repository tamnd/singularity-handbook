# The step of transcendental type

This chapter gives one theorem, with its proof, as one text for students. Let $(F, \nu)$ be a valued function field over a field $k$, of rank one, let $E$ be a field with $k \subseteq E \subseteq F$, and let $t \in F$ be a limit of a pseudo Cauchy sequence (pCs) in $E$ of transcendental type. Theorem 10.1.1 says: if $E$ has the property M of Section 3.45, then $E(t)$ has the property M. In addition, $t$ is transcendental over $E$ and $E(t)|E$ is immediate. This is Theorem 3.58.7, the statement of Target T9.

Section 3.58 is a research record, and its proof cites steps of other proofs, mainly the proof of Proposition 3.45.10. This chapter writes each step in full. It proves the lemma of Kaplansky in the form with Hasse derivatives, the Taylor bound, and the regularity of the polynomial extension $R[X]_{(\mathfrak{m}, X)}$ of a regular local ring. It quotes only Krull's height theorem, the Hilbert basis theorem and the primes of a localization from [AM69] and [Mat]. Section 10.9 proves the density of a field of rank one in its henselization, from Volume 3, Section 3.4, and the Galois theory of [Lan02]. Where the proofs of Sections 3.45 and 3.58 are short, the chapter fills them in and says so in a remark.

### What the chapter proves, and what it does not prove

The chapter proves Theorem 10.1.1. It is a result of this project with a written proof. It is the form, for the property M, of a step of Knaf and Kuhlmann [KK09, Lemma 3.9], and the proof is new in this form. A reading inside the project (research notes, full-reading-1-chapter10) checked the chapter line by line and found no mathematical gap. An outside expert has not read it.

The chapter does not cross the steps of algebraic type. An immediate transcendental step is either a limit of a pCs of transcendental type, or its approximation type is algebraic (Lemma 10.3.9). Section 10.7 gives an explicit step of the second kind over a base with M, and it shows the line where the proof stops (Proposition 10.7.4 and Remark 10.7.5). This step is the defect case, and it is open. The chapter does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more, and it does not prove the open problem $\mathrm{Res}(p, 4)$ of this volume.

The Lean statement of Theorem 10.1.1 is the proposition `Singularity.PropertyMPseudoLimitStep` (tamnd/singularity-lean#677). Remark 10.1.2 compares it with Theorem 10.1.1. Kaplansky's lemma (Lemma 10.3.7) and the Taylor bound (Lemma 10.4.1) are proved in Lean (PR #694). The Lean form of Theorem 10.1.1 is proved in Lean with no hypothesis, as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (PR #717). It covers the main claim M($E(t)$) for $F = E(t)$ and a pCs indexed by $\mathbb{N}$, and the transcendence of $t$. For a pCs indexed by $\mathbb{N}$, the other claims are also proved in Lean (PR #730): the claim that $E(t)|E$ is immediate, the claim on the henselization, and the form for a subfield $E(t) \subsetneq F$. The towers of Corollary 10.7.7, parts 1 and 2, are proved in Lean too. Section 10.8 describes the Lean proof and gives the status of each part.

### The sections

Section 10.1 states Theorem 10.1.1 and its form in Lean. It explains why steps of transcendental type matter for an induction on the transcendence defect, and it gives the idea and the five steps of the proof.

Section 10.2 recalls valued function fields, states, monomials, later states and the property M. It proves the rules (U), (C) and (D) for monomials (Lemma 10.2.4), with exercises.

Section 10.3 treats pseudo Cauchy sequences. It proves the Taylor formula for the Hasse derivatives (Lemma 10.3.2), the lemma of Kaplansky in the Hasse form (Lemma 10.3.7), the link between pCs and approximation types (Lemma 10.3.8), the two kinds of immediate transcendental steps (Lemma 10.3.9), and the comparison with the henselization (Lemma 10.3.11).

Section 10.4 proves the Taylor bound (Lemma 10.4.1). For a finite set of polynomials it gives a center $c$ and a scale $\mu$ such that the constant term of each Taylor expansion has the least value. It explains the choice of two indices, and it gives a variant with a free choice of the center and the scale (Lemma 10.4.3).

Section 10.5 proves that $R[X]_{(\mathfrak{m}, X)}$ is a regular local ring of dimension $d + 1$ with the regular system of parameters $(x, X)$, when $R$ is regular of dimension $d$ with the regular system of parameters $x$ (Theorem 10.5.2). The lower bound comes from a chain of extended primes, and the upper bound from Krull's height theorem. It then proves all the properties of the state $R' = R_E[t']_{(\mathfrak{m}, t')}$ (Lemma 10.5.4).

Section 10.6 puts the parts together. It proves Steps 1 to 4 as Lemma 10.6.1, then Step 5 and Theorem 10.1.1. Remark 10.6.2 says where each hypothesis is used, and Remark 10.6.3 notes that the proof of M does not use the rank.

Section 10.7 checks each step on explicit examples in characteristic $2$, with all the numbers: Test 1, three polynomials at once, Test 2 with the line where the proof stops, the other order of the tower, and towers of steps of transcendental type (Corollary 10.7.7).

Section 10.8 is for the reader who wants to read the Lean proof. It states the Lean target `Singularity.PropertyMPseudoLimitStep`, compares each hypothesis with Theorem 10.1.1, and names the hypotheses that the Lean proof does not use: the function field, the rank one and $k \subseteq W$. It compares the Lean definitions with Section 10.2, and it takes the Lean modules one at a time. Two differences from the text stand out: Lean proves part 1 of Kaplansky's lemma from part 3, and a general lemma on finite sets replaces Step 5. It maps each step of the proof of Theorem 10.1.1 to its place in the Lean proof. A table gives each statement of the chapter with its Lean name, its module and its status.

Section 10.9 is an appendix on the henselization of a valued field of rank one. It defines the henselization $E^h$ inside a henselian field (Definition 10.9.1) and proves its universal property (Proposition 10.9.2). It proves the lemma of Hensel in a complete field of rank one (Lemma 10.9.3), constructs the completion (Proposition 10.9.4), and deduces that $E$ is dense in $E^h$ (Theorem 10.9.5). It then shows that a pCs in $E$ has the same limits and the same type over $E$ and over $E^h$ (Corollaries 10.9.6 and 10.9.7). These are the inputs of Lemma 10.3.11 and of Proposition 10.7.4, part 3.

Section 10.10 gives complete solutions of the exercises of Sections 10.2 to 10.7. It checks the numbers of Test 1 and Test 2 again with exact arithmetic, and it shows by examples why Step 5 puts the products $ab'$ and $a'b$ into $Z$ (Exercises 10.6.2 and 10.6.4) and why the identity $g(t_2) = z^2 + z$ of Test 2 gives no state of $E(t_2)$ (Exercise 10.7.5).

Sections 10.2 to 10.7 have exercises with hints, and Section 10.10 solves them. Each section ends with a list of what it does not prove, its status and its references.
