---
title: The local route over an arbitrary field
nodes: [SG000000BV, SG000000CC, SG0000001J]
sources: [CP19, Har, Liu, Stacks, EGA4, Mat, Kol07, Tem08, Tem13, Tem17]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The local route over an arbitrary field

Section 12.36 reduced Target T8 to one local statement, $\mathrm{RelPrinc}_{4, \rm closed}(k)$ of Definition 12.32.20, but only over an algebraically closed field (Corollary 12.36.18). The reason was not mathematical. Sections 12.16, 12.20, 12.23 and 12.26, which the proofs of Section 12.36 use, were written with the convention that $k$ is algebraically closed, and nobody had checked whether the proofs use it. Remark 12.36.19, part 1, recorded this, and Problem 12.36.24, item 4, asked for the check.

This section does the check. The answer is that the closure is never used on the route. It appears only in section conventions and in citations of two theorems of Hartshorne, [Har, Chapter II, Theorem 7.17 and Proposition 7.16], which he states over an algebraically closed field but which have replacements over every field. Proposition 12.42.1 lists every place, and the replacements are now written into the earlier sections. So the local statement over $k$ gives Target T8 over $k$, for every field $k$ (Theorem 12.42.2).

This is not a proof of the kernel K5 (Conjecture 12.13.2). K5 starts from $\bar k$. Theorem 12.42.2 starts from the local statement over $k$ itself. The local statement over $\bar k$ still gives only $\mathrm{T8}(\bar k)$, and the step from $\bar k$ to $k$ is as open as before (Remark 12.36.19, part 2). What changes is the shape of the open problem: on the local route no descent is needed, provided that the local statement is proved over every field (Corollary 12.42.3).

The section has four further parts.

1. *Descent over a perfect field.* Over a perfect field K5 is the Galois descent K5.1' (Remark 12.42.5). Proposition 12.42.6 restates K5.1' as an equivariant problem, and Corollary 12.42.7 shows that the equivariant problem gives K5. The converse needs projective modifications, which T8 does not give (Remark 12.42.8).
2. *Inseparable extensions.* Proposition 12.42.9 identifies the base change along $l^{1/p^e}/l$ with a Frobenius twist. Corollary 12.42.10 is a conditional form of K5.2, and Remark 12.42.11 names the three open steps.
3. *The formal problem.* The local statement over $k$ follows from a statement about power series rings $\kappa[[x_1, \dots, x_4]]$ over the finite extensions $\kappa$ of $k$ (Theorem 12.42.13). The field $k$ enters only through these residue fields. At a closed point with a separable residue field, the problem is the problem at a rational point (Proposition 12.42.14).
4. *The obstructions.* Remark 12.42.16 states the three open problems that remain on all these routes.

### Conventions

The field $k$ is arbitrary, of characteristic $p \ge 0$. Statements that involve Target T8, the hypothesis $\mathrm{H}_k$ or the kernels assume $p > 0$, as in Definitions 12.13.1 and 12.13.15. We use $\mathrm{K1}(k)$, $\mathrm{K2}(k)$ and $\mathrm{Fund}_4(k)$ of Definition 12.13.15, the inputs, repairs and the blowup form of Definition 12.32.20, and the class $\mathcal{R}(k)$ of the varieties over $k$ that have a regular modification. A *regular modification* of a variety $X$ is a proper birational morphism $Y \to X$ from a regular variety $Y$. *Regular* always means that the local rings are regular, and never smooth over $k$. A *triple* and a *choice in Step 2* are as in Construction 12.7.11 and Definition 12.23.2, over $k$.

For a finite Galois extension $k'/k$ with group $G$ and a $k$-scheme $T$ we use the notation of Section 12.13 before Lemma 12.13.20: $T' = T \times_k k'$, $q \colon T' \to T$ is the projection, and $f_g$ is the automorphism of the scheme $T'$ given by the ring maps $1 \otimes g$. The morphism $f_g$ is $k$-linear, and it is not $k'$-linear.

### The audit

The route from the local statement to Target T8 is a chain of results from Sections 3.24, 3.67, 12.7, 12.8, 12.16, 12.20, 12.23, 12.26, 12.32, 12.35 and 12.36. Before we list them, we name the places where a proof over an algebraically closed field could use the closure in an essential way, and we say why none of them occurs on the chain.

- *Closed points.* Over $\bar k$ a closed point has residue field $\bar k$. Over $k$ the residue field is a finite extension of $k$ (Zariski's lemma, [Mat, Section 5]). Definition 12.32.20 quantifies over every closed point $s$ of $Z$, with no condition on $\kappa(s)$. So every closed point that the proofs produce is a legal input. The proofs use closed points only through the Jacobson property: a point of a scheme of finite type over $k$ is closed if and only if its residue field is finite over $k$, and so a point that is closed in an open subset is closed (Section 12.36, Exercise 3).
- *Dimension.* The proofs use $\dim \mathcal{O}_{X, x} + \dim \overline{\{x\}} = \dim X$ for an integral scheme $X$ of finite type over $k$. Hartshorne proves this over any field [Har, Chapter II, Exercise 3.20].
- *Regular and smooth.* Over an imperfect field a regular variety need not be smooth (Example 12.10.8). The chain asks only for regularity. $\mathrm{K1}(k)$ in Definition 12.13.15 is stated for regular $U$, Definition 12.32.20 asks for a regular $X$ and a regular repair, and the regular locus of a variety is open over each field (Theorem 12.3.6).
- *Tools that need $\bar k$.* The chain uses no form of the Nullstellensatz beyond Zariski's lemma, no theorem of Bertini, no Jacobian criterion and no generic smoothness. The theorem of Bertini enters Section 12.7 only in Lemma 12.7.23, on the route from $\mathrm{Emb}_3^{\rm bd, iso}$ to K1, and the local route does not take it (Remark 12.13.29).

**Proposition 12.42.1 (the audit).** Let $k$ be a field. The following results hold over $k$ as stated, with $\mathrm{K1}(k)$ of Definition 12.13.15, part 2, in place of K1 where K1 occurs:

- Theorem 12.32.22, Lemmas 12.32.2 and 12.32.13 and Corollary 12.32.14;
- Proposition 12.36.3, Lemma 12.36.11, Propositions 12.36.12 and 12.36.13, Theorem 12.36.14, Theorem 12.36.16 and Corollary 12.36.17;
- Lemmas 12.26.1, 12.26.4, 12.26.20 and 12.26.43, Definitions 12.26.3 and 12.26.5, Proposition 12.26.18 and Corollary 12.26.19;
- Proposition 12.16.2, Corollary 12.16.3 and Lemma 12.16.34;
- Proposition 12.8.7, Lemma 3.24.8, Lemmas 12.7.6 and 12.7.9, Construction 12.7.11 and Theorem 12.7.13;
- Definition 12.23.2, Proposition 12.23.3 and Lemmas 12.23.4 and 12.23.5;
- Propositions 12.20.1 and 12.20.2, Theorem 12.20.3, Lemma 3.67.2 and Theorem 3.67.4;
- Theorems 12.35.1, 12.21.2 and 12.5.7.

The table lists every place in these proofs that refers to an algebraically closed field, and what replaces it over $k$.

| Place | What the proof uses | Over the field $k$ |
|---|---|---|
| Section 12.36, conventions, and the sentence before Theorem 12.36.16 | the convention that $k$ is algebraically closed | a convention only. No proof from Lemma 12.36.11 to Corollary 12.36.17 uses it. The conventions now say "any field". |
| Theorem 12.36.5, Step 3 | "K1 holds by Theorem 12.32.22" | Theorem 12.32.22 gives $\mathrm{K1}(k)$ over every field. The step now says so. |
| Theorem 12.36.16 and Corollary 12.36.17, statements | the hypothesis that $k$ is algebraically closed | removed. The proofs cite Theorems 12.32.22 and 12.36.14, Lemmas 12.26.4, part 3, 12.26.20 and 12.32.2, part 2, Corollary 12.26.19, part 4, and Proposition 12.26.18. |
| Corollary 12.36.18, last sentence | that Definition 12.13.15 gives the original kernels | Theorem 12.13.17 and then Theorem 12.13.16, over every field. The sentence now says so. |
| Lemma 12.36.11 | Lemma 12.26.1, part 2, Proposition 12.23.3, sections of separated morphisms, Serre's condition (R1) | nothing to replace |
| Propositions 12.36.12 and 12.36.13, Theorem 12.36.14 | Theorems 12.35.1 and 12.5.7, Lemma 12.32.13, the dimension formula | nothing to replace: [Har, Chapter II, Exercise 3.20] holds over any field |
| Lemma 12.36.7, Step 3 (not on the chain) | [Har, Chapter II, Proposition 7.16] | [Har, Chapter II, Proposition 7.10(b)] |
| Section 12.26, conventions | the convention that $k$ is algebraically closed | a convention only, for the results listed above. The conventions now say so. |
| Lemma 12.26.1 | [Har, Chapter II, Theorem 7.17]; the join in $V_0 \times_k V_1$ | Corollary 12.32.14. Over an imperfect field $V_0 \times_k V_1$ can be non-reduced, and the join is the closure of the graph with its reduced structure (Proposition 12.2.19). |
| Lemma 12.26.4, Definitions 12.26.3 and 12.26.5, Lemmas 12.26.20 and 12.26.43 | topology, bookkeeping, K1, Lemma 12.7.9, the universal property of the blowup | nothing to replace |
| Proposition 12.26.18 and Corollary 12.26.19 | Corollary 12.16.3, Lemmas 12.7.6 and 12.16.34, Lemmas 12.23.4 and 12.23.5, Propositions 12.20.1 and 12.20.2, Theorem 12.20.3, [Har, Chapter II, Exercise 4.9] | see the rows of these results |
| Section 12.16, conventions | the convention that $k$ is algebraically closed | a convention only, for Proposition 12.16.2, Corollary 12.16.3 and Lemma 12.16.34. The conventions now say so. |
| Corollary 12.16.3 | the hypothesis that $k$ is algebraically closed; Propositions 12.8.7 and 12.16.2 | restated for any field, with $\mathrm{K1}(k)$ |
| Proposition 12.16.2, part 1, and Lemma 12.16.34, part 3 | [Har, Chapter II, Proposition 7.16] (a blowup of a quasi-projective variety is quasi-projective) | [Har, Chapter II, Propositions 7.10(b) and 7.13] and [Har, Chapter II, Exercise 4.9], over a Noetherian base |
| Proposition 12.8.7 | [Har, Chapter II, Theorem 7.17]; Lemma 3.24.8; K1 | Corollary 12.32.14; $\mathrm{K1}(k)$ |
| Lemma 3.24.8 | [Har, Chapter II, Theorem 7.17]; factoriality of regular local rings; Hartogs | Corollary 12.32.14. The theorem of Auslander and Buchsbaum holds for every regular local ring. |
| Lemmas 12.7.6 and 12.7.9, Construction 12.7.11, Theorem 12.7.13 | [Har, Chapter II, Theorem 7.17] | [Liu, Theorem 8.1.24], as in Theorem 12.13.17, Step 0 |
| Section 12.20, conventions; Propositions 12.20.1 and 12.20.2; Theorem 12.20.3 | separatedness, sections, [EGA4, 8.13.1], [Har, Chapter II, Exercise 3.20], Lemma 3.67.2, Theorem 3.67.4 | nothing to replace. The conventions now say so. |
| Section 12.23, conventions; Definition 12.23.2; Proposition 12.23.3; Lemma 12.23.5 | Lemma 12.7.9, [Har, Chapter II, Proposition 7.14], sections of separated morphisms, Proposition 12.20.1 | nothing to replace. The conventions now say so. |
| Lemma 12.23.4, last sentence, and Proposition 12.23.20 | [Har, Chapter II, Theorem 7.17] | Corollary 12.32.14 or [Liu, Theorem 8.1.24] |
| Section 12.32: Lemmas 12.32.2 and 12.32.13, Corollary 12.32.14, Theorems 12.32.17 and 12.32.22 | nothing; the conventions say that $k$ is any field | nothing to replace. Theorem 12.32.22 now names $\mathrm{K1}(k)$. |
| Theorems 12.35.1, 12.21.2 and 12.5.7, [Stacks, Tag 0C5R] | nothing; stated for excellent schemes | nothing to replace |
| Theorems 12.13.16 and 12.13.17 | nothing; stated over any field | nothing to replace |

The closure is used in an essential way only off the chain: in Proposition 12.21.18, Lemma 12.20.25, Lemma 12.16.49, part 4, Proposition 12.26.51, Examples 12.32.33 to 12.32.35, and the test cases of K1 in Section 12.16 that use the Jacobian criterion. In Section 12.36 the paragraph on $\mathrm{R}^{\rm reg}(k)$ after Remark 12.36.4, Corollary 12.36.18 and the three tests keep the hypothesis, and they say so.

Lean: none.

Status: proved here, as a reading of the proofs.

*Proof.* The proof is a reading of the proofs of the listed results, row by row. We give the reason for each kind of row.

A row marked "a convention only" concerns a sentence at the head of a section. We read each proof of the section that the chain uses and found no step that uses the closure. In particular the four points before the proposition do not occur: closed points are handled by the Jacobson property, the dimension formula holds over any field, only regularity is asked, and no tool that needs $\bar k$ is used.

Hartshorne states [Har, Chapter II, Theorem 7.17] for a quasi-projective variety over an algebraically closed field. Over any field it is Corollary 12.32.14: a projective birational morphism onto an integral Noetherian scheme with an ample line bundle is the blowup in a coherent ideal. A quasi-projective variety over $k$ has an ample line bundle, so Corollary 12.32.14 applies at each place where the proofs cite Hartshorne's theorem. [Liu, Theorem 8.1.24] is the same statement for schemes quasi-projective over a Noetherian ring.

Hartshorne states [Har, Chapter II, Proposition 7.16] for varieties over an algebraically closed field. The proofs use it only to know that a blowup $\mathrm{Bl}_J M \to M$ of a quasi-projective variety $M$ in a nonzero ideal is projective and birational, and that $\mathrm{Bl}_J M$ is again a quasi-projective variety. Projectivity is [Har, Chapter II, Proposition 7.10(b)], because $M$ has an ample sheaf and $\mathrm{Bl}_J M$ is the relative Proj of a graded algebra generated in degree 1. Birationality is [Har, Chapter II, Proposition 7.13], because $J$ is invertible on a dense open set. The blowup is integral, because the Rees algebra $\bigoplus_d J^d t^d$ is a graded subring of $\mathcal{O}_M[t]$, and so a domain over each affine open set. It is quasi-projective over $k$, because a composite of projective morphisms with a quasi-projective target is quasi-projective [Har, Chapter II, Exercise 4.9]. All of these hold over a Noetherian base.

Lemma 3.24.8 uses that the local rings of a regular variety are factorial. This is the theorem of Auslander and Buchsbaum (Volume 1, Section 1.3), which holds for every regular local ring, with no condition on a field. The other steps of Lemma 3.24.8 and of Lemma 12.7.6 are Hartogs' extension for normal Noetherian schemes and Corollary 12.32.14.

Wherever K1 is applied on the chain, it is applied to a regular quasi-projective variety $U$ of dimension 4 over $k$ and an ideal of the form of Lemma 12.7.9. This is exactly the problem of $\mathrm{K1}(k)$ in Definition 12.13.15, part 2. Theorem 12.32.22 proves $\mathrm{K1}(k)$ from $\mathrm{RelPrinc}_{4, \rm closed}(k)$ over every field.

The rows marked "nothing to replace" concern results whose proofs never mention the field beyond its existence: they are topological (Theorem 3.67.4), about Noetherian schemes (Lemma 12.16.34, parts 1 and 2), about excellent schemes (Theorems 12.35.1, 12.21.2 and 12.5.7), or they use the dimension formula and the Jacobson property only.

The replacements are written into the earlier sections: Sections 3.24, 12.8, 12.16, 12.20, 12.23, 12.26, 12.32 and 12.36 now state the results above over any field, and they cite Corollary 12.32.14, [Liu, Theorem 8.1.24] and [Har, Chapter II, Propositions 7.10(b) and 7.13] in place of [Har, Chapter II, Theorem 7.17 and Proposition 7.16]. $\square$

### The local statement gives Target T8 over every field

**Theorem 12.42.2 (Target T8 over $k$ from the local problem over $k$).** Let $k$ be a field of characteristic $p > 0$, and assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Then:

1. $\mathrm{K1}(k)$ holds.
2. For every triple $(V_0, V_1, N)$ over $k$ and every choice in Step 2, in the standard sense or in the wide sense, (RB$_A^{\rm w}$) holds, and K2 holds for the triple with this choice. In particular $\mathrm{K2}(k)$ holds.
3. $\mathrm{Fund}_4(k)$ holds.
4. Every variety $X$ of dimension 4 over $k$ with $\mathrm{H}_k(X)$ has a regular modification $X' \to X$ that is projective. In particular $\mathrm{T8}(k)$ holds.

Lean: none.

Status: proved here, as an implication. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open in characteristic $p$.

*Proof.* Part 1 is Theorem 12.32.22, which holds over every field.

Part 2 is Corollary 12.36.17, which holds over $k$ by Proposition 12.42.1. The statement $\mathrm{K2}(k)$ of Definition 12.13.15, part 3, is Conjecture 12.1.10 over $k$: under $\mathrm{K1}(k)$, the choices in Construction 12.7.11 can be made such that (A$^{\rm w}$) holds. Corollary 12.36.17 gives more, namely (A$^{\rm w}$) for every choice in Step 2, and a standard choice exists because $\mathrm{K1}(k)$ holds.

Part 3. Theorem 12.13.17 turns $\mathrm{K1}(k)$ and $\mathrm{K2}(k)$ into $\mathrm{Fund}_4(k)$.

Part 4. Theorem 12.13.16 turns $\mathrm{Fund}_4(k)$ into a projective regular modification of each variety of dimension 4 over $k$ with $\mathrm{H}_k(X)$. $\square$

The chain in this proof is shorter than the one in Section 12.36. Corollary 12.36.17 uses Theorem 12.36.14 (with Lemma 12.36.11 and Propositions 12.36.12 and 12.36.13), the induction of Theorem 12.32.22 started on the scheme $A_a'$ (Remark 12.32.23(a)), Lemma 12.26.4, part 3, Lemma 12.26.20, Corollary 12.26.19, part 4, and Proposition 12.26.18. It does not use the statements of Theorems 12.36.5, 12.36.9 or 12.36.16. The proof of Corollary 12.36.18 also cites Theorem 12.36.16, for K2 in the wide sense, but Corollary 12.36.17 already gives K2 in both senses.

**Corollary 12.42.3 (no descent on the local route).** Let $p$ be a prime.

1. If $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds for every field $k$ of characteristic $p$, then $\mathrm{T8}(k)$ holds for every field $k$ of characteristic $p$, with projective regular modifications. So the conclusions of Conjecture 12.13.2 (K5) and of both parts of Conjecture 12.13.13 (K5.1' and K5.2) hold in characteristic $p$, and their hypotheses about $\bar k$ and $X_{k'}$ are not used.
2. For one separably closed field $l$ of characteristic $p$, $\mathrm{RelPrinc}_{4, \rm closed}(l)$ gives $\mathrm{T8}(l)$, the conclusion of K5.2 for $l$.

Lean: none.

Status: proved here, as an implication.

*Proof.* Part 1 is Theorem 12.42.2 for each field, followed by the proof of Corollary 12.13.18, part 2: the conclusion of K5 and of K5.2 is $\mathrm{T8}$ of the field, and in K5.1' the variety $X$ has dimension 4 and satisfies $\mathrm{H}_k(X)$, so $\mathrm{T8}(k)$ gives $X \in \mathcal{R}(k)$. Part 2 is Theorem 12.42.2 for $k = l$. $\square$

Corollary 12.42.3 sharpens Corollary 12.13.18, parts 2 and 3. There the two kernels $\mathrm{K1}(k)$ and $\mathrm{K2}(k)$ were separate hypotheses. Here one local statement gives both. By Remark 12.32.27 the blowup form of the local statement is stronger than the projective form, so it also suffices.

**Remark 12.42.4 (what Theorem 12.42.2 does not give).**

1. *It does not prove K5.* K5 assumes $\mathrm{T8}(\bar k)$. The local route over $\bar k$ gives $\mathrm{T8}(\bar k)$ from $\mathrm{RelPrinc}_{4, \rm closed}(\bar k)$ (Corollary 12.36.18), and Theorem 12.42.2 gives $\mathrm{T8}(k)$ from $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Nothing here passes from $\bar k$ to $k$, either for $\mathrm{T8}$ or for the local statement. Remark 12.36.19, part 2, stands.
2. *T8 does not obviously give the local statement.* One might try the route $\mathrm{T8}(\bar k) \Rightarrow \mathrm{RelPrinc}_{4, \rm closed}(\bar k) \Rightarrow \mathrm{RelPrinc}_{4, \rm closed}(k) \Rightarrow \mathrm{T8}(k)$. We do not know the first arrow. A repair must be an isomorphism over $Y^*$, and Target T8 gives a regular modification with no such clause. The paragraph after Remark 12.36.4 derives the local statement from $\mathrm{R}^{\rm reg}(k)$, a resolution that is an isomorphism over the regular locus. To turn a regular modification into one that keeps a given regular open set is the content of K2. The second arrow is a descent of local repairs, and it meets the obstructions of Remark 12.42.16.

### Descent over a perfect field

The rest of the section is about K5 itself, that is, about the passage from $\bar k$ to $k$. We first recall that over a perfect field K5 is exactly the Galois descent K5.1'.

**Remark 12.42.5 (K5 over a perfect field is K5.1').** Let $k$ be a perfect field of characteristic $p$, and assume $\mathrm{T8}(\bar k)$. Then $\mathrm{T8}(k)$ holds if and only if K5.1' (Conjecture 12.13.13, part 1) holds over $k$ and over each finite extension of $k$.

The direction "if" is Theorem 12.13.14, part 1. Its proof applies K5.1' only over the finite extension $k_1$ of $k$ given by Lemma 12.13.4, and $k_1$ is perfect by Lemma 12.13.4, part 5.

For "only if", let $k_1/k$ be finite. It is enough to show that $\mathrm{T8}(k)$ gives $\mathrm{T8}(k_1)$, because the variety in K5.1' over $k_1$ has dimension 4 and satisfies $\mathrm{H}_{k_1}$. Let $X$ be a variety of dimension 4 over $k_1$ with $\mathrm{H}_{k_1}(X)$ and function field $K$. Since $k_1/k$ is finite, $X$ is a variety of dimension 4 over $k$. The proofs of Lemma 12.13.4, parts 1 and 2, apply to the finite extension $k_1 \subseteq K$ of $k$: they use only that $k_1$ is finite over $k$ and lies in $K$. So the valuations of $K/k$ and of $K/k_1$ are the same, and each has local uniformization over $k$ if and only if it has it over $k_1$. Centers on $X$ do not depend on the base field. So $\mathrm{H}_k(X)$ holds, and $\mathrm{T8}(k)$ gives a regular modification $Y \to X$. Through $X$, the scheme $Y$ is a $k_1$-scheme of finite type, and $Y \to X$ is a regular modification over $k_1$. So $X \in \mathcal{R}(k_1)$. Exercise 4 asks for the details.

The hypothesis $\mathrm{T8}(\bar k)$ is used only in the direction "if".

The next proposition shows that K5.1' is an equivariant problem. Over a finite Galois extension $k'/k$, a regular modification of $X$ gives one of $X'$ with a lift of the action of $G$, and conversely, if the modification is projective.

**Proposition 12.42.6 (the equivariant form).** Let $k'/k$ be a finite Galois extension with group $G$, and let $X$ be a quasi-projective variety over $k$ such that $X' = X \times_k k'$ is a variety. These statements are equivalent.

1. $X$ has a projective regular modification.
2. $X'$ has a projective regular modification $f' \colon Y' \to X'$ together with automorphisms $\rho_g$ of the scheme $Y'$, for $g \in G$, such that $f' \circ \rho_g = f_g \circ f'$.

In statement 2, the $\rho_g$ form an action of $G$ on $Y'$, and the action is free in the sense of schemes: there is a variety $Y$ over $k$ with $Y' \cong Y \times_k k'$, the morphism $G \times Y' \to Y' \times_Y Y'$, $(g, y') \mapsto (\rho_g(y'), y')$, is an isomorphism, and the inertia group of each point of $Y'$ is trivial.

Lean: none.

Status: proved here, given Lemma 12.13.20, Proposition 12.13.24 and their inputs.

*Proof.* (1 implies 2.) Let $f \colon Y \to X$ be a projective regular modification, and put $Y' = Y \times_k k'$ and $f' = f \times_k k'$. The morphism $Y' \to Y$ is flat, so it maps generic points to generic points. Its fibre over the generic point of $Y$ is $\operatorname{Spec}(K \otimes_k k')$, where $K = k(Y) = k(X)$. This ring is a field, because it is a localization of $A \otimes_k k'$ for an affine open $\operatorname{Spec} A \subseteq X$, which is a domain because $X'$ is integral, and it is finite over the field $K$. So $Y'$ is irreducible. It is regular by fact (iii) before Lemma 12.13.20, and in particular reduced. So $Y'$ is a variety. The morphism $f'$ is projective, as a base change of $f$, and it is an isomorphism over $U'$ if $f$ is an isomorphism over a dense open $U \subseteq X$. So $f'$ is a projective regular modification. Put $\rho_g = \mathrm{id}_Y \times \operatorname{Spec}(g)$, the automorphism of $Y'$ given by the ring maps $1 \otimes g$. Then $f' \circ \rho_g = f_g \circ f'$, because both are given by $f \times \operatorname{Spec}(g)$.

(2 implies 1.) Apply Lemma 12.13.20, part 1, with the quasi-projective variety $X$ in the role of $Y$, and with $Z = Y'$ and $\tilde g = \rho_g$. It gives a nonzero coherent ideal $\mathcal{N}_0 \subseteq \mathcal{O}_X$ such that $W = \mathrm{Bl}_{\mathcal{N}_0} X$ is integral, $W \to X$ is projective and birational, and $W' \cong Y'$ over $X'$. The scheme $W'$ is a regular variety, so $W$ is regular by Lemma 12.13.20, part 2(a). So $W \to X$ is a projective regular modification.

(The action.) By Proposition 12.13.24, Step 1, $\rho_g \circ \rho_h = \rho_c$ when $f_g \circ f_h = f_c$, and $\rho_1 = \mathrm{id}$. So $G$ acts on $Y'$. By Step 2 of the same proof, the quotient $Y = Y'/G$ exists, it is a variety over $k$, and $Y' \cong Y \times_k k'$, with $\rho_g$ corresponding to $\mathrm{id}_Y \times \operatorname{Spec}(g)$. Then $Y' \times_Y Y' = Y \times_k \operatorname{Spec}(k' \otimes_k k')$, and the map $k' \otimes_k k' \to \prod_{g \in G} k'$, $a \otimes b \mapsto (g(a) b)_g$, is an isomorphism because $k'/k$ is Galois. This is the claimed isomorphism $G \times Y' \cong Y' \times_Y Y'$. Let $g$ lie in the inertia group of $y' \in Y'$. Then $\rho_g$ fixes $y'$ and acts trivially on $\kappa(y')$. The structure morphism $Y' \to \operatorname{Spec} k'$ factors through $f'$, so $k' \subseteq \kappa(y')$, and $\rho_g$ acts on $k'$ as $g$. So $g = 1$. $\square$

The action need not be free in the naive sense: a point of $Y'$ can be fixed by a nontrivial element. For $X = \operatorname{Spec} k$ the scheme $X'$ is one point, fixed by all of $G$ (Exercise 2). What is trivial is the inertia, the subgroup that also acts trivially on the residue field.

**Corollary 12.42.7 (the equivariant problem gives K5 over a perfect field).** Let $k$ be a perfect field of characteristic $p$, and assume $\mathrm{T8}(\bar k)$. For a field $k_1$, let $(\mathrm{Eq})(k_1)$ be the statement: for each quasi-projective variety $X$ of dimension 4 over $k_1$ with $\mathrm{H}_{k_1}(X)$ and each finite Galois extension $k'/k_1$ such that $X_{k'}$ is a variety in $\mathcal{R}(k')$, statement 2 of Proposition 12.42.6 holds for $X$ over $k_1$. If $(\mathrm{Eq})(k_1)$ holds for $k_1 = k$ and for each finite extension $k_1$ of $k$, then $\mathrm{T8}(k)$ holds.

Lean: none.

Status: proved here, as an implication. Its hypothesis is open.

*Proof.* Let $X$ be a variety of dimension 4 over $k$ with $\mathrm{H}_k(X)$. Lemma 12.13.4 gives a finite extension $k_1/k$, algebraically closed in $K = k(X)$, and a quasi-projective variety $X_1$ of dimension 4 over $k_1$ with $\mathrm{H}_{k_1}(X_1)$. By Lemma 12.13.4, part 5, $k_1$ is perfect. Fix an embedding of $k_1$ into $\bar k$ over $k$, so that $\bar k$ is an algebraic closure of $k_1$. By Corollary 12.13.7, $X_{1, \bar k}$ is a variety of dimension 4 with $\mathrm{H}_{\bar k}(X_{1, \bar k})$, and $\mathrm{T8}(\bar k)$ gives a regular modification $X'' \to X_{1, \bar k}$ with $X''$ integral. Since $k_1$ is perfect, $\bar k$ is the separable closure of $k_1$, and it is the union of its finite subextensions that are Galois over $k_1$. Lemma 12.13.8, part 1, gives a finite Galois extension $k'/k_1$ such that $X_{1, k'}$ is a variety in $\mathcal{R}(k')$. By $(\mathrm{Eq})(k_1)$, statement 2 of Proposition 12.42.6 holds for $X_1$, and the proposition gives a projective regular modification of $X_1$. By Lemma 12.13.4, part 4, $X \in \mathcal{R}(k)$. $\square$

**Remark 12.42.8 (the converse, and characteristic 0).**

1. *The converse is not proved.* Assume K5, that is, $\mathrm{T8}(k)$. For $X$ as in $(\mathrm{Eq})(k)$ it gives a regular modification of $X$, but only a proper one. Proposition 12.42.6 turns a projective regular modification of $X$ into a projective equivariant one of $X'$, and it needs the projectivity. Theorem 12.13.16 gives projective regular modifications over a field $k_0$ from $\mathrm{Fund}_4(k_0)$, but $\mathrm{T8}(k_0)$ does not give $\mathrm{Fund}_4(k_0)$, and Section 12.13 proves no projective form of Target T8 over $\bar k$ (its list of what it does not prove). So we claim only that $(\mathrm{Eq})$ gives K5. If one states Target T8, K5 and $(\mathrm{Eq})$ all in the projective form, then the two become equivalent over a perfect field, by the same proof and Proposition 12.42.6.
2. *A reformulation, not a reduction.* For one $X$, statement 2 of Proposition 12.42.6 is equivalent to statement 1. So the equivariant problem at $X$ is as hard as a projective regular modification of $X$ itself. The equivariant form shows where the difficulty lies, in the choice of a modification that is stable under $G$. It does not make the problem smaller.
3. *Characteristic 0.* In characteristic 0 there are resolutions that are functorial for automorphisms, and [Kol07, Proposition 9.1] lifts the action of a group to the functorial resolution. The $f_g$ are automorphisms of $X'$ as a $k$-scheme. So the analogue of $(\mathrm{Eq})$ holds in characteristic 0, as Remark 12.13.25, part 3, explains for the kernels. In characteristic $p$ and dimension 4 no functorial resolution is known. The resolutions of [CP19] in dimension 3 are not built by a functorial algorithm.

### Inseparable extensions and the Frobenius twist

Let $l$ be a separably closed field of characteristic $p$ that is not perfect. Then $\bar l = \bigcup_e l^{1/p^e}$, and K5.2 asks to pass from $\bar l$ to $l$. The extensions $l^{1/p^e}/l$ have no automorphisms, so the methods of the last subsection do not apply. The next proposition says what base change along $l^{1/p^e}$ does: up to an isomorphism of schemes, it is a Frobenius twist over $l$.

For $e \ge 0$, let $F^e \colon l \to l$, $a \mapsto a^{p^e}$, be the Frobenius of $l$. For an $l$-scheme $X$ put $X^{(p^e)} = X \times_{\operatorname{Spec} l, \operatorname{Spec} F^e} \operatorname{Spec} l$. It is an $l$-scheme through the second factor.

**Proposition 12.42.9 (the Frobenius twist).** Let $e \ge 1$, put $l' = l^{1/p^e} \subseteq \bar l$, and let $\iota \colon l \to l'$ be the inclusion.

1. The map $\varphi \colon l' \to l$, $b \mapsto b^{p^e}$, is an isomorphism of fields, and $\varphi \circ \iota = F^e$.
2. For each $l$-scheme $X$ there is an isomorphism of schemes $X \times_l l' \cong X^{(p^e)}$ that lies over $\operatorname{Spec} \varphi \colon \operatorname{Spec} l \to \operatorname{Spec} l'$. If $X$ is a variety over $l$, then $X \times_l l'$ is a variety over $l'$ if and only if $X^{(p^e)}$ is a variety over $l$, and then $X \times_l l' \in \mathcal{R}(l')$ if and only if $X^{(p^e)} \in \mathcal{R}(l)$.
3. For $X = \operatorname{Spec} A$ affine, the ring maps
$$u \colon A \to A \otimes_l l', \quad a \mapsto a \otimes 1, \qquad v \colon A \otimes_l l' \to A, \quad a \otimes b \mapsto a^{p^e} b^{p^e},$$
are well defined, $v \circ u$ is the absolute Frobenius $a \mapsto a^{p^e}$ of $A$, and $u \circ v$ is the absolute Frobenius of $A \otimes_l l'$. The map $u$ is $l$-linear. The map $v$ satisfies $v(c x) = c^{p^e} v(x)$ for $c \in l$, so it is a morphism of schemes and not a morphism of $l$-schemes. The maps glue to morphisms $X \times_l l' \to X$ and $X \to X \times_l l'$ for every $l$-scheme $X$, and both are homeomorphisms.

Lean: none.

Status: proved here.

*Proof.* Part 1. A homomorphism of fields is injective. Each $a \in l$ is $(a^{1/p^e})^{p^e}$ with $a^{1/p^e} \in l'$, so $\varphi$ is surjective. For $a \in l$ we have $\varphi(\iota(a)) = a^{p^e} = F^e(a)$.

Part 2. By part 1, $\varphi$ is an isomorphism from the $l$-algebra $l'$, with structure map $\iota$, to the $l$-algebra $l$ with structure map $F^e$. For an affine $X = \operatorname{Spec} A$, the map $1 \otimes \varphi \colon A \otimes_{l, \iota} l' \to A \otimes_{l, F^e} l$ is therefore an isomorphism of rings, compatible with $\varphi$ on the second factors. These maps are compatible with localization, so they glue to the isomorphism of schemes. Under it, a scheme of finite type over $X \times_l l'$ and over $l'$ is the same as a scheme of finite type over $X^{(p^e)}$ and over $l$, the structure map being changed by $\operatorname{Spec} \varphi$. Integrality, regularity, properness and birationality are properties of schemes and morphisms of schemes, and the isomorphism preserves separatedness and finite type over the base. So varieties and regular modifications correspond.

Part 3. The map $(a, b) \mapsto a^{p^e} b^{p^e}$ is additive in each variable, because $p = 0$ in $A$, and $b^{p^e} \in l$ for $b \in l'$. For $c \in l$, the elements $c a \otimes b$ and $a \otimes c b$ both go to $c^{p^e} a^{p^e} b^{p^e}$. So $v$ is a well defined ring map, and $v(c x) = c^{p^e} v(x)$. The composite $v \circ u$ is $a \mapsto a^{p^e}$. The composite $u \circ v$ maps $a \otimes b$ to $a^{p^e} b^{p^e} \otimes 1 = a^{p^e} \otimes b^{p^e} = (a \otimes b)^{p^e}$, where we moved $b^{p^e} \in l$ across the tensor sign. Both maps commute with localization at elements of $A$, so they glue. The absolute Frobenius of a scheme of characteristic $p$ is the identity on the underlying space. So the two composites are the identity on spaces, and the two morphisms are mutually inverse homeomorphisms. The same map $v$ occurs in the proof of [Stacks, Tag 030W]. $\square$

So the base change $X_{l'}$ and $X$ dominate each other, but only through morphisms of schemes that are not $l$-linear and are not flat in general. This is the precise sense in which a purely inseparable base change is a twist.

**Corollary 12.42.10 (a conditional form of K5.2).** Let $l$ be a separably closed field of characteristic $p$ that is not perfect, and let $X$ be a variety of dimension 4 over $l$ such that $X_{\bar l}$ is a variety and $\mathrm{H}_{\bar l}(X_{\bar l})$ holds. If $\mathrm{T8}(\bar l)$ holds, then $X^{(p^e)} \in \mathcal{R}(l)$ for some $e \ge 0$.

Lean: none.

Status: proved here, as an implication. Its hypotheses on $X_{\bar l}$ are open in general.

*Proof.* By $\mathrm{T8}(\bar l)$ there is a regular modification $X'' \to X_{\bar l}$ with $X''$ integral. The proof of Lemma 12.13.8, part 1, lets $k_0$ run over any directed family of subextensions of $\Omega/k$ whose union is $\Omega$, as its clause on Galois subextensions does. Indeed it uses only that $X_\Omega$ is the limit of the $X_{k_0}$ with affine transition maps, that [EGA4, 8.8.2 and 8.10.5] hold for such limits, and that $\Omega$ is faithfully flat over each $k_0$. We apply it with $k = l$, $\Omega = \bar l$, and the family $(l^{1/p^e})_{e \ge 0}$. It gives $e$ such that $X_{l^{1/p^e}}$ is a variety with a regular modification. So $X_{l^{1/p^e}} \in \mathcal{R}(l^{1/p^e})$, and Proposition 12.42.9, part 2, gives $X^{(p^e)} \in \mathcal{R}(l)$. For $e = 0$ there is nothing to twist. $\square$

When $[l : l^p]$ is finite, each $l^{1/p^e}$ is finite over $l$, and Lemma 12.13.8, part 1, applies as stated. In general $l^{1/p^e}/l$ is infinite, and we need the remark on the proof.

**Remark 12.42.11 (what K5.2 still needs).** Grant $\mathrm{T8}(\bar l)$. To get K5.2 from Corollary 12.42.10 one needs three steps, and all three are open.

- (a) *A model.* If $K/l$ is not separable, $X_{\bar l}$ is not reduced, and if it is reduced it need not be normal or regular (Remark 12.13.12, part 1). One needs an integral normal model over $\bar l$ to which Target T8 applies.
- (b) *Ascent of the hypothesis.* One needs $\mathrm{H}_{\bar l}$ for that model from $\mathrm{H}_l(X)$. We do not know whether $\mathrm{H}$ ascends along a purely inseparable extension (Remark 12.13.12, part 2).
- (c) *Descent through the twist.* One needs $X^{(p^e)} \in \mathcal{R}(l)$ to give $X \in \mathcal{R}(l)$. The maps $u$ and $v$ of Proposition 12.42.9 are finite and purely inseparable, and they are not flat in general. So neither the ascent nor the descent of regularity along flat maps applies. A regular modification of $X^{(p^e)}$ pulled back along $v$ gives only a purely inseparable alteration of $X$, and Example 12.10.19 shows that a regular purely inseparable cover says nothing about a regular modification of the base.

The theorems of Temkin go in the other direction. Local uniformization holds after a finite purely inseparable extension of the base field and of the function field [Tem13, Theorem 1.3.2 and Corollary 1.3.3]. In characteristic $p$ every variety has a projective alteration of $p$-power degree with a regular source [Tem17, Theorem 1.2.5], which rests on [CP19]. So the whole obstruction to Target T8 lies in the $p$-part, but no statement about modifications follows. We know no reduction of K5.2 to the perfect case. By Corollary 12.42.3, part 2, the local route avoids K5.2 altogether when the local statement holds over $l$ itself.

### The formal local problem

We now show that the field $k$ enters the local statement only through finitely many residue fields at a time. The tool is the completion: by Lemma 12.32.24 and Proposition 12.32.25, a repair in blowup form can be found on the completion of the local ring and brought back. By the Cohen structure theorem, the completion of a regular local ring of dimension 4 is a power series ring over its residue field. So the problem becomes a problem over $\kappa[[x_1, \dots, x_4]]$, where $\kappa$ runs over the residue fields at closed points.

**Definition 12.42.12 (the formal local problem).** Let $\kappa$ be a field. A *formal input* over $\kappa$ consists of these data.

- A ring $R$ isomorphic to $\kappa[[x_1, x_2, x_3, x_4]]$, with maximal ideal $\mathfrak{m}$, and a nonzero ideal $I_R \subseteq R$.
- A projective birational morphism $\hat f \colon \hat Y \to \operatorname{Spec} R$ with $\hat Y$ integral, such that ($\hat{\rm H}$1) $\hat f$ is an isomorphism over the open set of $\operatorname{Spec} R$ where $I_R$ is invertible, and ($\hat{\rm H}$2) $\hat Y$ is regular and $I_R \mathcal{O}_{\hat Y}$ is invertible at each point over $\operatorname{Spec} R \setminus \{\mathfrak{m}\}$.

The statement $\mathrm{FRelPrinc}^{\rm bf}_4(\kappa)$ says: for every formal input over $\kappa$ there is a coherent ideal $\hat K \subseteq \mathcal{O}_{\hat Y}$ with $V(\hat K) \subseteq \hat f^{-1}(\mathfrak{m})$ such that $\mathrm{Bl}_{\hat K} \hat Y$ is regular and $I_R \mathcal{O}_{\mathrm{Bl}_{\hat K} \hat Y}$ is invertible.

The definition uses $R$ only as a ring. No base field of the input appears, only the residue field $\kappa$.

**Theorem 12.42.13 (the formal problem gives the local problem).** Let $k$ be a field.

1. Assume $\mathrm{FRelPrinc}^{\rm bf}_4(\kappa)$ for every finite extension $\kappa$ of $k$. Then every input of Definition 12.32.20 over $k$ has a repair in blowup form. In particular $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds, and if $k$ has characteristic $p > 0$, then $\mathrm{T8}(k)$ holds, with projective regular modifications.
2. Let $p$ be a prime. If $\mathrm{FRelPrinc}^{\rm bf}_4(\kappa)$ holds for every field $\kappa$ of characteristic $p$, then $\mathrm{T8}(k)$ holds for every field $k$ of characteristic $p$.

Lean: none.

Status: proved here, as an implication. The completion step is Lemma 12.32.24 and Proposition 12.32.25.

*Proof.* Part 1. Let $(X, I, s, A, f \colon Y \to X_s)$ be an input over $k$, with $Z$ the non-invertible locus of $I$.

Step 1 (the local ring). The ring $A = \mathcal{O}_{X, s}$ is regular, because $X$ is regular. The point $s$ is closed in the integral variety $X$ of dimension 4, so $\dim A = 4$ [Har, Chapter II, Exercise 3.20]. The residue field $\kappa(s)$ is a finite extension of $k$, by Zariski's lemma [Mat, Section 5]. The ring $A$ is excellent, as in the proof of Lemma 12.32.24.

Step 2 (the completion). The completion $\hat A$ is a complete regular local ring of dimension 4 with residue field $\kappa(s)$, and it contains the field $k$. By the Cohen structure theorem (Volume 1, Theorem 4.4.7; [Stacks, Tag 0C0S]), $\hat A \cong \kappa(s)[[x_1, x_2, x_3, x_4]]$. The isomorphism need not be $k$-linear (Exercise 3), and we do not need it to be.

Step 3 (the formal input). Put $R = \hat A$, $I_R = I \hat A$ and $\hat Y = Y \times_A \operatorname{Spec} \hat A$, with $\hat f \colon \hat Y \to \operatorname{Spec} R$. The map $A \to \hat A$ is faithfully flat, so it is injective, and $I \hat A \cong I_s \otimes_A \hat A$ is nonzero because the stalk $I_s$ is nonzero. By Lemma 12.32.24, part 1, $\hat Y$ is integral, $\hat f$ is projective and birational, and ($\hat{\rm H}$2) holds. For ($\hat{\rm H}$1), let $\hat{\mathfrak{p}} \in \operatorname{Spec} \hat A$ lie over $\mathfrak{p} \in \operatorname{Spec} A$. The map $A_\mathfrak{p} \to \hat A_{\hat{\mathfrak{p}}}$ is flat and local, and both rings are domains. By Lemma 12.16.8, $I A_\mathfrak{p}$ is invertible if and only if $I \hat A_{\hat{\mathfrak{p}}}$ is invertible. So the open set where $I_R$ is invertible is the preimage of $X_s \setminus Z$. By (H1), $f$ is an isomorphism over $X_s \setminus Z$, and an isomorphism stays one after base change. So $\hat f$ is an isomorphism over the invertible locus of $I_R$. Thus $(R, I_R, \hat f)$ is a formal input over $\kappa(s)$.

Step 4 (the repair). By $\mathrm{FRelPrinc}^{\rm bf}_4(\kappa(s))$ there is $\hat K$ with $V(\hat K)$ in the closed fibre such that $\mathrm{Bl}_{\hat K} \hat Y$ is regular and $I$ is invertible on it. This is a repair in blowup form of $\hat Y$ in the sense of Proposition 12.32.25. That proposition gives a repair in blowup form of $Y$.

So every input over $k$ has a repair, and $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds. Theorem 12.42.2 gives the rest.

Part 2 is part 1 for each field $k$ of characteristic $p$, because the finite extensions of $k$ have characteristic $p$. $\square$

The formal statement may be stronger than the local statement. Not every formal input comes from an algebraic one: an ideal such as $(x_1 - \phi(x_2), x_3)$, with a power series $\phi$ that is not algebraic over $\kappa(x_2)$, does not come from an ideal of the local ring of a variety. And Theorem 12.42.13 asks for the blowup form, which may be stronger than the projective form (Remark 12.32.27). What the theorem shows is that the open core of the local route can be stated with no reference to the base field.

**Proposition 12.42.14 (separable closed points are rational points).** Let $(X, I, s, A, f \colon Y \to X_s)$ be an input over $k$ such that $\kappa(s)/k$ is separable. Put $k' = \kappa(s)$ and $X' = X \times_k k'$.

1. There is a point $s' \in X'$ over $s$ with $\kappa(s') = k'$, that is, a $k'$-rational point.
2. Let $X'_0$ be the connected component of $X'$ that contains $s'$. It is an integral regular quasi-projective 4-fold over $k'$. Put $I' = I \mathcal{O}_{X'_0}$, $A' = \mathcal{O}_{X'_0, s'}$ and $Y' = Y \times_A \operatorname{Spec} A'$. Then $(X'_0, I', s', A', Y' \to \operatorname{Spec} A')$ is an input over $k'$, at a rational point.
3. The map $A \to A'$ induces an isomorphism $\hat A \cong \hat A'$ of completions, and $Y \times_A \hat A \cong Y' \times_{A'} \hat A'$.
4. The input at $s$ has a repair in blowup form if and only if the input at $s'$ has one.

Lean: none.

Status: proved here.

*Proof.* Part 1. The fibre of $X' \to X$ over $s$ is $\operatorname{Spec}(\kappa(s) \otimes_k k') = \operatorname{Spec}(k' \otimes_k k')$. The multiplication map $k' \otimes_k k' \to k'$ is surjective, and its kernel is a maximal ideal. Let $s'$ be the corresponding point. Its residue field is $k'$, and the composite $k' \to k' \otimes_k k' \to k'$ through the second factor is the identity, so $s'$ is a $k'$-rational point.

Part 2. Since $k'/k$ is finite and separable, $X' \to X$ is finite and étale. Its fibre over each point $x$ is the spectrum of $\kappa(x) \otimes_k k'$, a finite product of finite separable extensions of $\kappa(x)$. So $X'$ is regular [Stacks, Tag 031E], as in fact (iii) before Lemma 12.13.20. The local rings of $X'$ are domains, so each point of the Noetherian scheme $X'$ lies on exactly one irreducible component. The finitely many irreducible components are then disjoint and closed, hence open, so they are the connected components, and each is integral. The component $X'_0$ is open and closed in $X'$, which is quasi-projective over $k'$, so $X'_0$ is quasi-projective over $k'$. The morphism $X'_0 \to X$ is finite and flat, so its image is open and closed, hence all of $X$. A finite surjective morphism of integral schemes preserves dimension, so $\dim X'_0 = 4$.

The ideal $I'$ is nonzero, because its stalk at $s'$ is $I_s \otimes_A A'$, and $A \to A'$ is faithfully flat. For $x' \in X'_0$ over $x \in X$, the map $\mathcal{O}_{X, x} \to \mathcal{O}_{X'_0, x'}$ is flat and local, between domains, so by Lemma 12.16.8 the non-invertible locus $Z'$ of $I'$ is the preimage of $Z$. In particular $s' \in Z'$, and $s'$ is a closed point, because its residue field is finite over $k'$.

Now consider $Y' = Y \times_A \operatorname{Spec} A'$. The fibre ring $A' / \mathfrak{m}_A A'$ is a localization of $k' \otimes_k k'$ at a maximal ideal, which is a field factor. So $\mathfrak{m}_A A' = \mathfrak{m}_{A'}$, and $\mathfrak{m}_{A'}$ is the only prime of $A'$ over $\mathfrak{m}_A$. The map $A \to A'$ is a localization of an étale map. So $Y' \to Y$ is flat, and its fibres are spectra of localizations of finite products of finite separable field extensions. We check the conditions of Definition 12.32.20.

- $Y' \to \operatorname{Spec} A'$ is projective, as a base change of $f$.
- $Y'$ is integral. Every generic point of $Y'$ lies over the generic point of $Y$, by flatness. Since $f$ is birational, the fibre there is $\operatorname{Spec}(\operatorname{Frac}(A) \otimes_A A')$, a localization of the domain $A'$, so it has one point. And $Y'$ is reduced. Indeed $A'$ is a localization of $B = A \otimes_k k'$, so the affine pieces of $Y'$ are localizations of the rings $C \otimes_k k'$, where $\operatorname{Spec} C$ runs over the affine open sets of $Y$. Each $C$ is reduced, and $k'/k$ is separable, so $C \otimes_k k'$ is reduced [Stacks, Tag 030W].
- (H1). The preimage of $X_s \setminus Z$ in $\operatorname{Spec} A'$ is $\operatorname{Spec} A' \setminus Z'$, and $Y' \to \operatorname{Spec} A'$ is an isomorphism over it, as a base change of $f$. In particular $Y' \to \operatorname{Spec} A'$ is birational.
- (H2). A point $y'$ of $Y'$ over the punctured spectrum of $A'$ maps to a point $y$ of $Y$ over the punctured spectrum of $A$, because $\mathfrak{m}_{A'}$ is the only prime over $\mathfrak{m}_A$. The map $\mathcal{O}_{Y, y} \to \mathcal{O}_{Y', y'}$ is flat and local with a regular closed fibre, and its source is regular by (H2) for $Y$, so its target is regular [Stacks, Tag 031E]. The ideal $I$ is invertible at $y$, so it is invertible at $y'$.

Part 3. The map $A \to A'$ is flat and local, $\mathfrak{m}_A A' = \mathfrak{m}_{A'}$, and the residue fields are both $k'$ by part 1. As in the proof of Lemma 12.32.24, part 3, the map $A / \mathfrak{m}_A^n \to A' / \mathfrak{m}_{A'}^n$ is injective by faithful flatness, and both sides have the same length, because length is multiplicative along a flat local map and the closed fibre has length 1. So it is an isomorphism for each $n$, and $\hat A \cong \hat A'$. Then $Y' \times_{A'} \hat A' = Y \times_A A' \times_{A'} \hat A' = Y \times_A \hat A'$, which is $Y \times_A \hat A$ under this isomorphism, and the ideal $I$ corresponds.

Part 4. By Proposition 12.32.25, applied at $s$ and at $s'$, each input has a repair in blowup form if and only if its completion has one. By part 3 the two completions are the same, with the same ideal. $\square$

So at a closed point with a separable residue field, the local problem over $k$ is the local problem at a rational point over the finite extension $\kappa(s)$. At a closed point with an inseparable residue field there is no such reduction: the base change $X \times_k \kappa(s)$ need not be reduced or regular, which is the obstruction (O2) below.

**Remark 12.42.15 (dimension 3, spreading out, and a criterion of Temkin).**

1. *Dimension 3.* The analogue of the formal problem in dimension 3 holds in the projective form, for every $\kappa$. A scheme $\hat Y$ projective and birational over $\operatorname{Spec} \kappa[[x_1, x_2, x_3]]$ is reduced, separated, Noetherian and excellent of dimension 3, with an ample line bundle. Theorem 12.35.1 gives a projective resolution that is an isomorphism over the regular locus, which contains $\hat Y^*$. Corollary 12.35.8 states the case of schemes over an excellent semilocal ring. We do not know whether the center of this resolution can be chosen in the closed fibre, so the blowup form is not claimed. This is how [CP19] treats all fields at once: their Theorem 1.1 is stated for quasi-excellent schemes, with no hypothesis on a base field.
2. *Spreading out does not replace the completion.* One could try to pass from $k$ to a finitely generated subfield $k_0$ over which the data are defined. This fails in two ways. The hypothesis $\mathrm{H}_k(X)$ need not give $\mathrm{H}_{k_0}(X_0)$, because the valuations of $k_0(X_0)/k_0$ centered on $X_0$ are not restrictions of valuations of $k(X)/k$ in general. And a repair over $k_0$ stays regular after base change to $k$ only if $k/k_0$ is separable. For a perfect field $k$ and a finitely generated $k_0 \ne \mathbb{F}_p$ inside it, $k/k_0$ is never separable: if $t \in k_0 \setminus k_0^p$, then $t^{1/p} \in k$, and $k \otimes_{k_0} k_0(t^{1/p})$ contains the nonzero nilpotent $t^{1/p} \otimes 1 - 1 \otimes t^{1/p}$ [Stacks, Tag 030W]. The passage to the completion in Theorem 12.42.13 avoids both problems.
3. *A local criterion of Temkin.* For a Noetherian quasi-excellent base, [Tem08, Proposition 2.3.4] shows that strict desingularization of all integral schemes of finite type of dimension less than $d$ is equivalent to strict desingularization of blowups of integral local schemes of essentially finite type, of dimension less than $d$, with singular locus in the closed fibre. Strict means an isomorphism over the regular locus. This holds in every characteristic, and it is the analogue for strict resolution of Theorems 12.32.22 and 12.42.2. [Tem08, Question 3.3.3] asks whether desingularization in characteristic $p$ reduces to schemes of finite type over the residue fields $k(x)$, and it is open. Theorem 12.42.13 goes the other way, from varieties over $k$ to schemes over power series rings.

### The obstructions

The routes of this section leave three problems. We state them as precisely as we can. Each is open as far as we know.

**Remark 12.42.16 (the obstructions (O1), (O2) and (O3)).**

1. *(O1) Equivariance.* Let $k'/k$ be a finite Galois extension with group $G$, and let $X$ be a quasi-projective variety of dimension 4 over $k$ with $\mathrm{H}_k(X)$, such that $X'$ is a variety in $\mathcal{R}(k')$. Does $X'$ have a projective regular modification with lifts of the $f_g$ (Proposition 12.42.6)? The local form asks the same for repairs in blowup form over $\kappa'[[x_1, \dots, x_4]]$, with $G = \mathrm{Gal}(\kappa'/\kappa)$ acting through the coefficients. Over a perfect field $\kappa$ the map $\kappa[[x]] \to \bar\kappa[[x]]$ is flat with closed fibre $\bar\kappa$, which is geometrically regular over $\kappa$ [Stacks, Tag 07PM], so formal inputs ascend by the argument of Lemma 12.32.24, part 1. A repair in blowup form over $\bar\kappa[[x]]$ has its center in the closed fibre, so it is defined modulo a power of the maximal ideal, and it comes from a finite Galois extension $\kappa'/\kappa$. It descends to $\kappa$ if its ideal can be chosen stable under $G$, by Galois descent of the ideal, [Stacks, Tag 0805] and faithfully flat descent of regularity. So the local form is again an equivariance problem, now at one point whose decomposition group is all of $G$. A canonical resolution would settle both forms, as in characteristic 0 (Remark 12.42.8, part 3). In characteristic $p$ and dimension 4 none is known. The invariant constructions fail: the blowup in the invariant ideal built from a regular blowup can be singular (Example 12.13.10), and the join of the conjugates is circular (Remark 12.13.25, part 1).
2. *(O2) Inseparable base change.* Along a purely inseparable extension $l'/l$, regularity, reducedness and normality are not preserved (Example 12.10.8, [Stacks, Tag 030W]), the hypothesis $\mathrm{H}$ is not known to ascend (Remark 12.13.12, part 2), and a regular modification over $l^{1/p^e}$ is a regular modification of the twist $X^{(p^e)}$ (Proposition 12.42.9), whose pullback to $X$ is only a purely inseparable alteration. There is no group to average over. In the formal setting, $\kappa[[x]] \to \kappa'[[x]]$ is finite and flat with a regular target, but the base change of $\hat Y^*$ need not be regular. This is why Proposition 12.42.14 needs a separable residue field.
3. *(O3) Blowup form and algebraization.* Repairs come back from the completion only in the blowup form (Proposition 12.32.25), and we do not know whether every projective repair can be put in this form (Remark 12.32.27). Formal inputs need not come from algebraic ones. So $\mathrm{FRelPrinc}^{\rm bf}_4(\kappa)$ may be strictly stronger than what Theorem 12.42.13 needs.

Some things are no longer obstructions. The base field on the local route is not one (Theorem 12.42.2). The residue field extension at a separable closed point is not one (Proposition 12.42.14). And K5.2 is not needed on the local route, because Theorem 12.42.2 applies directly over a separably closed imperfect field (Corollary 12.42.3, part 2).

### Exercises

1. In Proposition 12.42.9, part 3, take $A = l[x]$ and $e = 1$. Write $v$ on the basis of $A \otimes_l l'$, and check that $v$ is not $l$-linear when $l \ne l^p$. Hint: $v(c \cdot 1) = c^p$ for $c \in l$.
2. Let $k'/k$ be a finite Galois extension with group $G \ne 1$, and let $X = \operatorname{Spec} k$. Show that every $g \in G$ fixes the only point of $X' = \operatorname{Spec} k'$, and that its inertia group is trivial. Show that $G \times X' \to X' \times_X X'$ is an isomorphism. Hint: $k' \otimes_k k' \cong \prod_{g \in G} k'$.
3. Let $k = \mathbb{F}_p(t)$, $X = \mathbb{A}^4_k$ with coordinates $x_1, \dots, x_4$, and let $s$ be the closed point $V(x_1^p - t, x_2, x_3, x_4)$. Show that $\kappa(s) = k(t^{1/p})$, and that no coefficient field of $\hat A = \hat{\mathcal{O}}_{X, s}$ contains $k$. So the isomorphism of Theorem 12.42.13, Step 2, is not $k$-linear. Hint: if $y \in \hat A$ satisfies $y^p = t$, write $y = x_1 + z$ with $z \in \hat{\mathfrak{m}}$. Then $z^p = t - x_1^p$, which lies in $\hat{\mathfrak{m}} \setminus \hat{\mathfrak{m}}^2$, while $z^p \in \hat{\mathfrak{m}}^2$.
4. Complete the proof of the direction "only if" in Remark 12.42.5. Let $k_1/k$ be a finite extension and $X$ a variety over $k_1$. Show that $X$ is a variety over $k$, and that $X \in \mathcal{R}(k)$ if and only if $X \in \mathcal{R}(k_1)$. Hint: a regular local ring is normal, so $k_1 \subseteq \mathcal{O}_{Y, y}$ for a regular modification $Y \to X$ and each $y \in Y$. A morphism of finite type over $k$ between $k_1$-schemes of finite type is of finite type over $k_1$.
5. In Proposition 12.42.14, assume that $\kappa(s)/k$ is Galois with group $H$. Show that the fibre of $X' \to X$ over $s$ has exactly $|H|$ points, all $k'$-rational, and that $H$ permutes them transitively through the automorphisms $f_h$. Hint: $k' \otimes_k k' \cong \prod_{h \in H} k'$.

### What this section does not prove

- $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for any field $k$ of characteristic $p$, or Target T8 unconditionally.
- The kernel K5: that $\mathrm{RelPrinc}_{4, \rm closed}(\bar k)$ or $\mathrm{T8}(\bar k)$ gives $\mathrm{T8}(k)$ (Remark 12.36.19, part 2, and Remark 12.42.4).
- That $\mathrm{T8}(\bar k)$ gives $\mathrm{RelPrinc}_{4, \rm closed}(\bar k)$, or that $\mathrm{RelPrinc}_{4, \rm closed}(\bar k)$ gives $\mathrm{RelPrinc}_{4, \rm closed}(k)$.
- The converse of Corollary 12.42.7: that K5 gives the equivariant statement $(\mathrm{Eq})$. It needs projective regular modifications (Remark 12.42.8, part 1).
- K5.2: the steps (a), (b) and (c) of Remark 12.42.11.
- That the local statement over $k$ gives the formal statement over the residue fields. The formal statement may be stronger (Remark 12.42.16, part 3).
- An equivariant or canonical resolution in characteristic $p$ and dimension 4, globally or formally (Remark 12.42.16, part 1).
- The reduction of Proposition 12.42.14 at a closed point with an inseparable residue field.

### Status

- Proposition 12.42.1 is proved here, as a reading of the proofs. The replacements it lists are written into Sections 3.24, 12.8, 12.16, 12.20, 12.23, 12.26, 12.32 and 12.36.
- Theorem 12.42.2 and Corollary 12.42.3 are proved here, as implications from $\mathrm{RelPrinc}_{4, \rm closed}(k)$. They rest on the inputs of Corollary 12.36.17, which are Theorem 12.21.2, Theorem 12.5.7, Theorem 12.35.1 and [Stacks, Tag 0C5R], and on Theorems 12.13.16 and 12.13.17. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open in characteristic $p$.
- Remark 12.42.5 restates Theorem 12.13.14, part 1, and adds the easy converse.
- Proposition 12.42.6 is proved here, given Lemma 12.13.20 and Proposition 12.13.24 with their inputs. Corollary 12.42.7 is proved here, as an implication. Its hypothesis is open.
- Proposition 12.42.9 is proved here. Corollary 12.42.10 is proved here, as an implication with open hypotheses.
- Theorem 12.42.13 is proved here, as an implication, with the completion step from Lemma 12.32.24 and Proposition 12.32.25. Proposition 12.42.14 is proved here.
- Remarks 12.42.4, 12.42.8, 12.42.11, 12.42.15 and 12.42.16 report what is known. Their claims of openness are as far as we know.
- No result of this section is in Lean.

The material comes from a research note of this project and a referee report on it. While we checked the note against the report and the text, we made these corrections. (1) The note claimed that K5 over a perfect field is equivalent to the equivariant statement. Only the direction of Corollary 12.42.7 is proved, and the equivariant statement must be asked over $k$ and over all its finite extensions. The converse needs a projective regular modification, which would follow from $\mathrm{Fund}_4$, not from $\mathrm{T8}$. (2) The audit of the note missed the citations of [Har, Chapter II, Proposition 7.16] in Proposition 12.16.2 and Lemma 12.16.34, and the citation in Proposition 12.8.7. They are in the table now. (3) The note ran the chain through Theorems 12.36.5, 12.36.9 and 12.36.16. The shorter chain through Corollary 12.36.17 suffices. (4) The maps of Proposition 12.42.9, part 3, are morphisms of schemes, not of $l$-schemes. (5) The note applied Lemma 12.13.8, part 1, to the fields $l^{1/p^e}$, which need not be finite over $l$. Corollary 12.42.10 uses the proof of that lemma instead. (6) The note called the Galois action free. It is free in the sense of schemes, with trivial inertia, but points can have nontrivial stabilizers. (7) The note claimed that an input spread out over a neighbourhood satisfies the hypothesis $\mathrm{H}$ automatically. We do not use or claim this.

### Notes and references

Section 12.36 proves the reduction of Target T8 to the local statement over an algebraically closed field, and Section 12.13 runs the route of Sections 12.1 and 12.7 over each field and reduces K5 to K5.1' and K5.2. This section checks that the local route of Section 12.36 needs no hypothesis on the field, and it records what the local route and the descent route say about K5. The completion step is Lemma 12.32.24 and Proposition 12.32.25. The cited results are these.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: Theorem 1.1, through Theorem 12.35.1, in Remark 12.42.15; Proposition 4.4, through Theorem 12.21.2, on the chain of Theorem 12.42.2. Cited in Remarks 12.42.8 and 12.42.11.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Exercise 3.20 (the dimension formula over any field), Exercise 4.9 (composites of projective morphisms), Proposition 7.10(b) (Proj over a base with an ample sheaf is projective), Proposition 7.13 (the blowup is birational) and Proposition 7.14 (the universal property of the blowup), in Proposition 12.42.1 and Theorem 12.42.13. Theorem 7.17 and Proposition 7.16 are discussed in Proposition 12.42.1 and not used.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Theorem 8.1.24, a projective birational morphism from an integral scheme to a scheme quasi-projective over a Noetherian ring is a blowup, in Proposition 12.42.1 and through Lemma 12.13.20.
- [Stacks] The Stacks Project Authors, The Stacks Project, https://stacks.math.columbia.edu. Used: Tag 0C0S (the Cohen structure theorem) in Theorem 12.42.13; Tag 031E (ascent of regularity along flat local maps) in Proposition 12.42.14; Tag 030W (separable extensions) in Propositions 12.42.9 and 12.42.14 and Remark 12.42.15; Tag 0C5R through Corollary 12.36.17; Tags 07PM and 0805 in Remark 12.42.16.
- [EGA4] A. Grothendieck and J. Dieudonné, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964-1967). Used: 8.8.2 and 8.10.5, through the proof of Lemma 12.13.8, in Corollary 12.42.10; 8.13.1, through Proposition 12.20.1.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Section 5 (Zariski's lemma), in the audit and in Theorem 12.42.13.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Cited: Proposition 9.1 (the action of a group lifts to the functorial resolution), in Remark 12.42.8, for comparison in characteristic 0.
- [Tem08] M. Temkin, Desingularization of quasi-excellent schemes in characteristic zero, Adv. Math. 219 (2008), 488 to 522. Cited: Proposition 2.3.4 and Question 3.3.3, in Remark 12.42.15, for comparison.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Cited: Theorem 1.3.2 and Corollary 1.3.3, in Remark 12.42.11, for comparison.
- [Tem17] M. Temkin, Tame distillation and desingularization by $p$-alterations, Ann. of Math. 186 (2017), 97-126, arXiv:1508.06255. Cited: Theorem 1.2.5, in Remark 12.42.11, for comparison.
