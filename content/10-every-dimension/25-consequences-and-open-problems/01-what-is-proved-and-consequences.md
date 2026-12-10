---
title: What is proved, and consequences
nodes: [SG0V102501, SG0V102502]
sources: [Con07, Har, RegSm, Lip78, CJS20, CP19, dJ96, ILO14, Tem17, Ber97, FV00, Kel17, CR11]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What is proved, and consequences

A reader who reaches the last chapter should be able to see in one place what the book has established and on what. This section gives that list in Table 25.1.1, then two consequences of resolution that follow from the main theorem in a few lines, a regular compactification and a smooth projective model, each with the hypotheses that the main theorem carries. It ends with a survey of what resolution is used for elsewhere, and of how much of that is already known without it.

### What the book proves

The table sorts the main results of the book into three kinds. A result is *proved* if the book gives a complete proof or cites one; it is *proved under* named hypotheses if the book proves an implication whose hypotheses are Statements or positive answers to Questions; and it is *open* otherwise. The hypotheses that occur are Statements M, F and C (Section 8.3), the narrower Statements O, X and T on which Part IV bases Statement M, Statement P of Section 11.2, and a positive answer to Question 8.4.3. Statements O, X and T give Statement M only over perfect fields and over fields finitely generated over a perfect field. Over the other F-finite fields, such as $\mathbb F_p((s))$, Statement M in transcendence degree at least $3$ is Question 25.2.4, which is open, so the main theorem over those fields assumes Statement M itself, beside Statement P and Question 8.4.3. Statement P has seven parts: the base change axiom (V5) of Definition 10.1.2 and positive answers to Questions 11.3.4, 11.3.5, 11.4.2, 11.4.6, 11.4.7 and 11.4.9. No part of Statement P is proved in the book.

**Table 25.1.1 (what the book proves).** Throughout, $k$ is an F-finite field of characteristic $p$ and $n \ge 0$.

| Result | State in the book | Where |
|---|---|---|
| One blowup from global property (R) of the trivial frames of a pair | proved over every F-finite field | Theorem 12.3.1 |
| Abstract patching theorem | proved | Theorem 10.2.1 |
| Global property (R) of all frames from property (R) at valuative points | proved under $\mathrm P_n(k)$ | Theorem 11.2.4 |
| $\mathrm{OB}_n(k)$ and monomial principalization from property (R) at valuative points | proved under $\mathrm P_n(k)$ | Theorem 8.5.1 |
| Statement P: axiom (V5) and Questions 11.3.4, 11.3.5, 11.4.2, 11.4.6, 11.4.7, 11.4.9 | open | Section 11.2, Problem 25.2.3 |
| Property (R) at every valuative point from $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ | open (Question 8.4.3); its first step, the torus reduction, is proved | Section 8.4, Lemma 8.4.4, Problem 25.2.3 |
| Statement M for Abhyankar valuations over perfect fields | proved | Theorems 13.4.5 and 13.1.11 |
| Statement M in transcendence degree at most $2$ | proved over every F-finite field, citing A.7.1 and A.7.2(a) in transcendence degree $2$ | Propositions 22.3.1 and 22.3.2 |
| Local monomialization in transcendence degree at most $2$ | proved over perfect fields, citing A.7.1 and A.7.2(a) | Proposition 22.3.4 |
| Statements O and X from local monomialization one transcendence degree higher | proved over perfect fields; circular inside the induction of Chapter 14 | Corollary 17.3.5, Remark 17.3.6 |
| Statement M from Statements O, X and T | proved over perfect fields and over fields finitely generated over a perfect field | Theorem 17.5.1, Theorem 17.6.3, Corollary 17.6.4 |
| Statements O and X | proved in transcendence degree $1$ over perfect fields, citing A.7.1 and A.7.2(a); open in transcendence degree at least $2$ | Statements 16.5.6, 16.6.4; Corollary 22.3.5; Problem 25.2.1 |
| Statement $\mathrm T_n$ over a perfect field | proved for $n \le 2$, citing A.7.1 for $n = 2$, and for $n = 3$ citing A.7.2(b) and A.7.3; open for $n \ge 4$ | Statement 17.2.9, Corollary 17.2.14, Remark 17.2.15; Problem 25.2.1 |
| Statement $\mathrm F_n$ implies Statement $\mathrm T_n$, for $n \ge 4$ | open | Remark 17.2.10, Section 19.3, Question 25.2.2 |
| Statement M over the other F-finite fields, $n \ge 3$ | open | Remark 17.6.5, Question 25.2.4 |
| Statement F | proved in transcendence degree $1$, at discrete value groups and at points with a tame coordinate; reduced over fields finitely generated over a perfect field to the perfect field; open in general | Propositions 19.2.1 and 19.2.2, Theorems 19.2.5 and 19.2.6; Questions 19.3.4 to 19.3.6 |
| Local monomialization at all embeddings, the first hypothesis of Statement C | proved over perfect fields under the hypotheses of Corollary 17.4.2; not known from Statement M | Proposition 20.4.5 |
| Statement C | proved over perfect fields for torus flows without translations, by a proof that uses Theorem 20.4.1; open in general | Proposition 21.2.1, Section 21.3 |
| Strong resolution by one blowup in dimension at most $n$ | proved under $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$, $\mathrm P_n(k)$ and Question 8.4.3 | Theorems 1.6.4 and 22.1.1 |
| The same, in dimension at most $1$ | proved, with no hypothesis | Theorem 1.5.1, Exercise 22.5.6 |
| The same over perfect $k$, with Statements O, X, T in place of M | proved under these, F, C, P and Question 8.4.3 | Theorem 22.1.3 |
| Strong resolution over fields of class (FU) | proved under the hypotheses of Theorem 22.1.1 for the F-finite separably placed subfields | Theorem 23.2.2 |
| Passage to the remaining fields, the own-hull fields of infinite $p$-degree | open; these are exactly the remaining case | Theorem 23.3.7, Question 23.3.8 |
| Embedded resolution by the method | not claimed; open | Remark 22.2.4, Question 25.2.6 |
| Resolution in dimension at most $3$ | proved by other methods, cited | Section 1.5, Section 22.3, Chapter 24 |
| Resolution in dimension $n \ge 4$ in characteristic $p$ | open | |

Two features of the table deserve a comment. First, the unconditional part of the method is the passage from global property (R) to one blowup, Theorem 12.3.1, together with the abstract patching theorem of Chapter 10 and the known cases of the three Statements. The step from property (R) at valuative points to global property (R) is the triple induction of Chapter 11, and it is proved only under Statement P; the step from Statements M, F and C to property (R) at valuative points is Question 8.4.3. So the main theorem has five hypotheses, of which Statement P and Question 8.4.3 concern the patching and Statements M, F and C concern single valuations. Second, the rows on small dimensions say that the method proves nothing new there. In dimension at most $1$ the conclusions of Theorem 22.1.1 hold without hypotheses, by normalization; in dimension $2$ Statement M is known, while Statements F, C and P and Question 8.4.3 are not (Section 22.3). The table agrees with Section 1.6, where the same facts are stated in prose.

### A regular compactification

The first consequence is a compactification theorem. Nagata's theorem [embeds every separated scheme of finite type over a field as a dense open subscheme of a proper one]{.unproved latex-cmd="hbwarn"}; resolution makes the proper scheme regular and the boundary an snc divisor. We use snc divisors in the sense of Definition 8.1.1, which is the sense of the main theorem.

**Corollary 25.1.1 (regular compactification).** Let $k$ be an F-finite field of characteristic $p$ and $n \ge 0$. Assume Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and assume that Question 8.4.3 has a positive answer for $k$ and $n$. Let $U$ be a regular separated scheme of finite type over $k$ with $\dim U \le n$. Then there is an open immersion $U \subseteq W$ into a regular scheme $W$ proper over $k$ such that $U$ is dense in $W$ and $W \smallsetminus U$ is an snc divisor of $W$. If $k$ is perfect, $W$ is smooth over $k$.

Node: SG0V102501 · Lean: `Singularity.regularCompactification_of_statements`

Lean: proved with the inputs of the proof of Theorem 12.3.1, `Singularity.OneBlowup.OneBlowupInputs` (A.3.2, which is proved, `Singularity.katoChartNear`, Proposition 9.1.2(c) in its general form for locally Noetherian normal schemes of any characteristic, and Theorem 12.1.3 for integral schemes of finite type over an F-finite field of characteristic $p$), as further hypotheses. Nagata's compactification theorem is no longer a cited input here: Lean proves it for a regular separated scheme of finite type over a field, the case used, as `Singularity.exists_compactification_of_isRegularScheme`, and the general statement A.2.7 stays cited.

*Proof.* Step 1 (a compactification). By Nagata's compactification theorem [Con07, Theorem 4.1] there is an open immersion $U \to \bar U$ into a scheme $\bar U$ proper over $k$; we regard $U$ as an open subscheme of $\bar U$. Let $Z$ be the closure of $U$ in $\bar U$ with its reduced structure. Since $U$ is regular, it is reduced, and an open subscheme of $\bar U$ whose underlying set lies in $Z$ and which is reduced is an open subscheme of $Z$. So $U$ is a dense open subscheme of $Z$. The scheme $Z$ is closed in $\bar U$, so it is proper over $k$, in particular separated and of finite type, and it is reduced. Every irreducible component of $Z$ is the closure of an irreducible component of $U$, and the two have the same function field, so $\dim Z = \dim U \le n$.

Step 2 (the pair). Put $E = Z \smallsetminus U$. It is closed in $Z$, and it is nowhere dense because $U$ is dense. Since $U$ is open in $Z$ and regular, every point of $U$ is a regular point of $Z$, so $\operatorname{Sing} Z \subseteq E$. Hence $(Z, E)$ is a pair over $k$ in the sense of Definition 8.1.3.

Step 3 (the blowup). By Theorem 22.1.1(1), which is Theorem 1.6.4(1), applied with the hypotheses of the corollary, the pair $(Z, E)$ has a strong resolution $J$: a coherent ideal with $V(J) \subseteq E$ such that $W = \operatorname{Bl}_J Z$ is regular and $\sigma^{-1}(E)$ is an snc divisor of $W$, where $\sigma \colon W \to Z$ is the blowup. By Proposition 8.1.4(1), $\sigma$ is proper and is an isomorphism over $Z \smallsetminus V(J)$, which contains $U = Z \smallsetminus E$. So $\sigma^{-1}(U) \to U$ is an isomorphism, and we identify $U$ with the open subscheme $\sigma^{-1}(U)$ of $W$. By Proposition 8.1.4(2), $\sigma^{-1}(U) = \sigma^{-1}(Z \smallsetminus E)$ is dense in $W$. Its complement is $W \smallsetminus \sigma^{-1}(U) = \sigma^{-1}(E)$, an snc divisor.

Step 4 (properness). The morphism $\sigma$ is proper (Proposition 8.1.4(1)), and $Z$ is proper over $k$, so $W$ is proper over $k$ [Har, Corollary II.4.8]. If $k$ is perfect, the regular scheme $W$, which is of finite type over $k$, is smooth over $k$ [RegSm]. $\square$

The corollary is the shape in which resolution is most often used: an open variety is completed to a regular one with a boundary that is a divisor with simple normal crossings, as in the definition of logarithmic de Rham and crystalline complexes, of cohomology with compact supports computed through a compactification, and of tame ramification along a boundary. For $n \le 1$ the hypotheses can be dropped: the conclusions of Theorem 22.1.1 hold for pairs of dimension at most $1$ with no hypothesis (Exercise 22.5.6), and the proof above then gives the regular completion of a regular curve. For $n = 2$ the hypotheses $\mathrm F_2(k)$, $\mathrm C_2(k)$, $\mathrm P_2(k)$ and Question 8.4.3 remain, although regular surfaces can be compactified in this way by the known theorems on surfaces [Lip78], [CJS20]. The corollary is of interest for $n \ge 3$, where it is conditional.

Nagata's theorem is needed only because $U$ need not be quasi-projective. If $U$ is quasi-projective, $\bar U$ can be taken to be the closure of $U$ in a projective space, and then $W$ is projective over $k$, as in the next corollary.

### Smooth projective models

Over a perfect field a regular scheme of finite type is smooth, and Corollary 22.2.3 turns the main theorem into a statement about smooth varieties.

**Corollary 25.1.2 (smooth projective models over perfect fields).** Let $k$ be a perfect field of characteristic $p$ and $n \ge 0$. Assume Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and assume that Question 8.4.3 has a positive answer for $k$ and $n$.

(a) Every function field $K/k$ with $\operatorname{trdeg}_k K \le n$ has a smooth projective model: an integral scheme $W$, smooth and projective over $k$, with function field $K$.

(b) Every smooth separated scheme $U$ of finite type over $k$ with $\dim U \le n$ is a dense open subscheme of a smooth proper scheme $W$ over $k$ such that $W \smallsetminus U$ is an snc divisor.

Node: SG0V102502 · Lean: in parts, below

Lean: with the named input `Singularity.OneBlowup.OneBlowupInputs`, the inputs of the proof of Theorem 12.3.1, as a hypothesis, part (a) is `Singularity.smoothProjectiveModel_of_statements`, with a projective model as stated: $W$ is the $\operatorname{Proj}$ over $k$ of a graded $k$-algebra generated by finitely many elements of degree $1$. Part (a) uses no form of Nagata's theorem; its step from the conclusions of Theorem 22.1.1 is `Singularity.ResolutionConclusionsOver.regularProjectiveModel`, through the projective closure of an affine chart, `Singularity.exists_isProjOver_isOpenImmersion`. Part (b) is `Singularity.smoothCompactification_of_statements`. Nagata's compactification theorem is no longer a cited input of part (b): Lean proves it for a regular separated scheme of finite type over a field, the case used, as `Singularity.exists_compactification_of_isRegularScheme`, and the general statement A.2.7 stays cited.

*Proof.* (a) Choose generators, $K = k(a_1, \dots, a_m)$, and let $A = k[a_1, \dots, a_m] \subseteq K$. Then $X_0 = \operatorname{Spec} A$ is an integral affine scheme of finite type over $k$ with function field $K$, and the surjection $k[T_1, \dots, T_m] \to A$, $T_i \mapsto a_i$, embeds it as a closed subscheme of $\mathbb A^m_k$. Let $X$ be the closure of $X_0$ in $\mathbb P^m_k \supseteq \mathbb A^m_k$ with its reduced structure. It is irreducible, as the closure of an irreducible set, and reduced, so it is integral; it is projective over $k$; it contains $X_0$ as a dense open subscheme, so its function field is $K$ and $\dim X = \operatorname{trdeg}_k K \le n$. By Corollary 22.2.3, which is Corollary 1.6.5, $X$ has a strong resolution $\sigma \colon W = \operatorname{Bl}_J X \to X$ with $W$ smooth over $k$. Since $X$ is integral, $W$ is integral and $\sigma$ is birational (Proposition 8.1.4(4)), so $W$ has function field $K$. Since $X$ is projective over $k$, it has an ample invertible sheaf, so the blowup $\sigma$ is projective over all of $X$ [Har, Proposition II.7.10(b)], not only over its affine open subsets as in Proposition 8.1.4(1). Hence $W$ is projective over $k$, since a composite of projective morphisms is projective [Har, Exercise II.4.9].

(b) Since $k$ is perfect, $U$ is smooth if and only if it is regular [RegSm]. Corollary 25.1.1 gives $W$ regular and proper over $k$, containing $U$ as a dense open subscheme, with $W \smallsetminus U$ an snc divisor, and $W$ is smooth over $k$ because $k$ is perfect. $\square$

Over an imperfect F-finite field the right statement is Corollary 25.1.1, with regular in place of smooth: the curve $y^2 = x^3 + t$ over $\mathbb F_3(t)$ of Example 1.1.7 is regular and not smooth, so a regular model need not be smooth.

In transcendence degree at most $3$, a smooth proper model of a function field over a perfect field exists by Theorems 1.5.2 and 1.5.4, applied to a projective model; Corollary 25.1.2 is new only for $n \ge 4$, where it is conditional on the hypotheses of the main theorem.

### What resolution is used for

Resolution was proved in characteristic zero in 1964, and much of algebraic geometry in characteristic zero uses it without comment. In characteristic $p$ the absence of resolution in dimension $n \ge 4$ has been met in three ways: by proving results first for smooth varieties and stating them only there, by replacing resolution with de Jong's alterations (Theorem 1.5.5) and their refinements by Gabber and Temkin (Theorems 1.5.6 and 1.5.7), and by assuming resolution as a hypothesis. We describe each of the three areas in which the third way occurs, and for each we say what Corollaries 25.1.1 and 25.1.2 would add and what is already known without them. We claim no new consequence in any of them.

*Cohomology.* Many finiteness and comparison theorems in $\ell$-adic, rigid and crystalline cohomology were first proved for smooth proper varieties and then extended to all varieties by alterations. Alterations suffice for coefficients in which the degree $d$ of the alteration is invertible: pullback along the alteration followed by the trace is multiplication by $d$, so the pullback is injective. Berthelot proved finiteness theorems for rigid cohomology in this way, with de Jong's theorem in place of resolution [Ber97]. For results of this kind resolution adds nothing essential, and the book claims none. Resolution matters for integral and torsion coefficients, where the factor $d$ is not invertible; for $p$-torsion coefficients the obstacle is the factor $p^e$ in Temkin's theorem, as Exercise 24.9.10 shows in the simplest case.

*Motives.* Friedlander and Voevodsky prove several comparison theorems for motivic cohomology and bivariant cycle cohomology under the hypothesis that the ground field $k$ *admits resolution of singularities* [FV00, Definition 3.4]. An *abstract blowup* is a proper surjective morphism $p \colon Y \to X$ such that, for some closed subscheme $Z$ of $X$, the induced morphism $p^{-1}(X \smallsetminus Z)_{\mathrm{red}} \to (X \smallsetminus Z)_{\mathrm{red}}$ is an isomorphism [FV00, Definition 3.1]. The hypothesis has two conditions. The first asks, in substance, that every integral separated scheme of finite type over $k$ have a proper birational morphism from a smooth scheme. The second asks that for every smooth scheme $X$ over $k$ and every abstract blowup $X' \to X$ there be a sequence of blowups with smooth centres $X_m \to \dots \to X_1 = X$ whose composite factors through $X' \to X$. If $k$ is perfect and the hypotheses of Corollary 22.2.3 hold for every $n$, then the first condition holds: for integral $X$ the blowup $W \to X$ of Corollary 22.2.3 is birational (Proposition 8.1.4(4)) and $W$ is smooth. The second condition does not follow, because the centre $V(J)$ of the one blowup of the book is in general not regular, and a blowup in a singular centre is not a sequence of blowups in smooth centres. For proper birational morphisms the second condition is Question 25.2.8, asked there in every dimension $n \ge 3$. Where $p$ can be inverted in the coefficients, Kelly showed that many of the results that Friedlander and Voevodsky prove under this hypothesis hold over every perfect field of characteristic $p$ without it, using Gabber's alterations of degree prime to $\ell$ and descent for the $\ell\mathrm{dh}$ topology [Kel17].

*Birational invariants.* If every function field over a perfect field $k$ has a smooth projective model, then an invariant $I(W)$ of smooth projective varieties that is unchanged under birational maps between them defines an invariant $I(K)$ of function fields, by $I(K) = I(W)$ for any smooth projective model $W$ of $K$. Two facts are involved, and they should be kept apart: the existence of a smooth projective model, which is Corollary 25.1.2 under its hypotheses, and the independence of $I(W)$ from the model, which is a separate theorem for each invariant. For the cohomology of the structure sheaf the second fact is known in characteristic $p$ without resolution: Chatzistamatiou and Rülling proved that [the higher direct images $R^i f_*\mathcal O$ vanish for a proper birational morphism $f$ between smooth varieties]{.unproved latex-cmd="hbwarn"}, and deduced that [the groups $H^i(W, \mathcal O_W)$ are birational invariants of smooth projective varieties]{.unproved latex-cmd="hbwarn"} [CR11]. So for this invariant the only missing ingredient, in transcendence degree $n \ge 4$, is the existence of a smooth projective model.

The book proves the reduction of resolution to local statements on valuations, with two hypotheses on the patching, Statement P and Question 8.4.3, and proves the local statements in many cases; it proves the passage to every field of class (FU) and isolates the fields where that passage fails. What it gives without any hypothesis is listed in the rows of Table 25.1.1 marked proved. The next section lists what is open.
