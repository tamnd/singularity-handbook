# The patching statement

This chapter treats Target T8, the patching statement in dimension 4, as one text for students. Let $p$ be a prime, let $k$ be a field of characteristic $p$, and let $X$ be an integral variety of dimension 4 over $k$. Target T8 says: if each valuation of $k(X)/k$ with a center on $X$ has local uniformization, then there is a proper birational morphism $X' \to X$ with $X'$ regular. This is Conjecture 2.9.7 ($\mathrm{Patch}_4$, Form 1), and in this chapter it is Conjecture 12.1.1. Target T8 is open for each prime $p$.

Section 2.9 is a survey with three small propositions, and the sections of Part 3 on the fundamental theorem of Zariski are research records. This chapter writes the global layer of the problem again from the start. It defines each object, it proves each step that is a theorem, and it states each open step as a named kernel with its known cases.

### What the chapter proves, and what it does not prove

The chapter does not prove Target T8. It does not prove local uniformization or resolution of singularities in characteristic $p$ and dimension 4, and it never uses them as facts. Under local uniformization in dimension 4 over $k$, Target T8 for all varieties of dimension 4 over $k$ is equivalent to resolution in dimension 4 over $k$ (Proposition 12.1.6). Corollary 12.4.5 adds the problem on two models, in each dimension $n$. So a proof of Target T8 is as hard as the global half of the open problem.

The chapter proves these steps in full. Section 12.2 proves the uniqueness of the center on a separated model, the existence of the center on a proper model, the description of birational morphisms by domination, the basic properties of the join, and the bound of codimension 2 for the fundamental locus of a rational map from a normal model to a proper model. Section 12.3 proves the quasi-compactness of the Zariski-Riemann space and the compactness step, Proposition 2.9.2, in full (Theorem 12.3.9). Section 12.1 proves that the fundamental theorem of Zariski in dimension 4, $\mathrm{Fund}_4$, gives Target T8 over an algebraically closed field (Proposition 12.1.7). Section 12.4 proves the bookkeeping of the forms in each dimension. Section 12.5 proves the factorization of birational morphisms of regular surfaces into blowups of points, and it deduces every form in dimension 2 from the theorem of Lipman. Section 12.6 proves the patching theorem of Cutkosky in dimension 3, given principalization on a regular 3-fold, and it deduces $\mathrm{Fund}_3$ over each algebraically closed field (Theorem 12.6.6 and Corollary 12.6.7). Section 12.7 proves the implications of the route through $\mathrm{Fund}_4$. The chapter quotes the valuative criteria from Hartshorne, the openness of the regular locus from Volume 1, Chow's lemma, the theorem of Lipman on surfaces, and principalization on a regular 3-fold (Theorem 12.6.3).

The open part is named by three kernels: K1, weak principalization on a regular 4-fold in characteristic $p$; K2, the condition (A$^{\rm w}$) along the fundamental curves; and K4, the change of the base field. K1 and K2 give $\mathrm{Fund}_4$, which the Lean work calls K3 (Proposition 12.1.12). These kernels are not the cell kernels K1, K2 and K3 of Section 2.7 (Remark 12.1.14). Over a field that is not algebraically closed, the chapter gives no route to Target T8 for one variety.

Lean: Target T8 in Form 1 is the statement `Singularity.T8Statements.PatchFour`, with the models of Zariski in place of varieties, and it is not proved. Over an algebraically closed field, `Singularity.T8Assembly.patchFourAlgClosed_of_kernels` (box A1 of tamnd/singularity-lean#686) proves Target T8 for one model from five named hypotheses: K1, Step 5 of the proof of Theorem 12.7.13, K2, and two known theorems that Lean does not prove yet. K1, Step 5 and K2 are open, so this is a conditional assembly, and Target T8 stays open in Lean. The global form, Conjecture 2.7.13, is the statement `Singularity.resolution_of_localUniformization_four`, which is not proved. Section 12.2 compares the models of this chapter with the models of Zariski in the Lean files `Singularity/Statements/Fundamental.lean` and `Singularity/Valuation/T8Statements.lean`, and Section 12.9 (the formal proof) gives the Lean names of all the statements.

### The sections

Section 12.1 states Target T8, the two layers of the problem, and the forms of local uniformization. It proves the comparison of the forms (Lemma 12.1.4), the relation with resolution (Proposition 12.1.6), and the route from $\mathrm{Fund}_4$ to Target T8 over an algebraically closed field (Proposition 12.1.7). It states the kernels K1, K2 and K4 as Conjectures 12.1.9 to 12.1.11, and it gives the map of the proof.

Section 12.2 defines models, centers, birational morphisms and joins. It proves the uniqueness and the existence of centers, it compares models with the finite sets of affine charts of Zariski that the Lean work uses, and it proves that the fundamental locus of a rational map from a normal model to a proper model has codimension at least 2 (Theorem 12.2.24).

Section 12.3 proves the quasi-compactness of the Zariski-Riemann space (Theorem 12.3.2), states the openness of the regular locus (Theorem 12.3.6), and gives the full proof of Proposition 2.9.2, parts 1 and 2 (Theorem 12.3.9), with two worked examples.

Section 12.4 states the problem on two models $\mathrm{E}_n$ and Forms 1 and 2 of the patching statement in each dimension $n$, and it proves that under $\mathrm{LU}_n(k)$ the problem on two models, Form 1 and the global form are each equivalent to $\mathrm{Res}_n(k)$ (Corollary 12.4.5). It also proves that Form 1 gives Form 2, and that in Target T8 it is enough to assume local uniformization for the valuations of rank one with a residue field algebraic over $k$ (Proposition 12.4.12).

Section 12.5 proves every form in dimension 2 over each field (Theorem 12.5.8), and this rests on the theorem of Lipman, which it cites (Theorem 12.5.7). It also proves the factorization of birational morphisms of regular surfaces into blowups of points (Theorems 12.5.4 and 12.5.5), and it works out Example 2.9.13 in full (Example 12.5.10).

Section 12.6 gives the patching step in dimension 3 in full. It proves the theorem of Cutkosky (Theorem 12.6.6), which gives $\mathrm{Fund}_3$ over each algebraically closed field (Corollary 12.6.7), and its consequences, a nonsingular projective model and a nonsingular modification of each 3-fold (Theorems 12.6.10 and 12.6.11). It compares this proof with the patching of Cossart and Piltant, and it marks the steps that need an open statement in dimension 4 (Remark 12.6.14).

Section 12.7 writes the route through the fundamental theorem in dimension 4 in full. It proves that $\mathrm{LU}_4^-$ and $\mathrm{Fund}_4$ give a regular projective modification of each 4-fold (Theorem 12.7.2), that weak principalization and the condition (A$^{\rm w}$) give $\mathrm{Fund}_4$ (Theorem 12.7.13), the chain criterion for (A$^{\rm w}$) (Theorem 12.7.15), and that embedded resolution of 3-folds with a boundary, in a form with an isomorphism clause, gives weak principalization (Theorem 12.7.29). Each of these is an implication. Its hypotheses are open.

Section 12.8 studies the open kernels K1, K2, K3 and K4. For each kernel it gives the precise statement, the known cases, and the place where each known method stops. It proves that the factorization statement $\mathrm{Fac}_3$ is false (Corollary 12.8.13), which is the reason why K2 is the condition (A$^{\rm w}$) and not a factorization statement. The kernels stay open.

Section 12.9 (the formal proof) is a guide to the Lean work on Target T8. For each statement of Sections 12.1 to 12.8 it gives the Lean name, the file and the status, and it lists what is still open in Lean.

Section 12.10 (the cases that are proved) collects the special cases of Target T8 with complete proofs. It proves that Target T8 holds for each variety with a regular modification, and that this class contains the toric 4-folds, the 4-folds smooth over a variety of dimension at most 3, the products of two varieties of dimension at most 3 over a perfect field, and the cones over regular 3-folds. It proves that each 4-fold has a proper birational model that is regular over the complement of a finite set of closed points (Theorem 12.10.11), so the global problem is local at finitely many closed points. It proves that a patching theorem for the Abhyankar valuations alone has the full conclusion of Target T8 (Proposition 12.10.16), and it explains why the inseparable form of Temkin and the alterations do not give Target T8. It ends with a table of the proved cases of K1, K2 and K3.

Section 12.11 computes the objects of the route by hand on explicit examples in dimension 4. It gives two regular models with a singular join and their fundamental locus, a finite cover of the Zariski-Riemann space by the open sets of the compactness theorem, a weak principalization by three blowups, a fundamental curve with a check of (A$^{\rm w}$), the toric pair where the naive choice fails, and two examples where the characteristic matters. It proves no new theorem.

Section 12.12 gives hints and complete solutions to the exercises of Sections 12.1 to 12.8. It does not treat the exercises of Sections 12.9 to 12.11.

Each section has exercises with hints. Each section ends with a list of what it does not prove, its status and its references.

### The proof of Target T8 at a glance

Over an algebraically closed field $k$ of characteristic $p$, the chain is short:

$$\text{K1 and K2} \;\Longrightarrow\; \mathrm{Fund}_4 \;\Longrightarrow\; \text{Target T8 over } k.$$

The first arrow is Theorem 12.7.13, which is Proposition 12.1.12. The second arrow is Proposition 12.1.7. Both arrows are proved. K1 and K2 are open, so Target T8 is open. The list below gives each arrow with its statement number. For each arrow it says whether the arrow is proved here, cited, or open.

1. The hypothesis of Target T8 (Conjecture 12.1.1) gives finitely many projective models $X_i \to X$ with open sets $U_i \subseteq \operatorname{Reg}(X_i)$ that cover $\operatorname{ZR}_X$ (Theorem 12.3.9). Proved here. The openness of the regular locus (Theorem 12.3.6) is cited from Volume 1.
2. These models can be made normal and projective over $k$, and $X$ can be taken quasi-projective (Proposition 12.1.7, Steps 1 and 2). Proved here. Chow's lemma and the finiteness of the normalization are cited.
3. $\mathrm{Emb}_3^{\rm bd,iso}$ gives K1 (Theorem 12.7.29). Proved here, with [CJS20] and a Bertini theorem cited. $\mathrm{Emb}_3^{\rm bd,iso}$ is open.
4. K1, weak principalization on a regular 4-fold (Conjecture 12.1.9). Open.
5. K2, the condition (A$^{\rm w}$) (Conjecture 12.1.10). Open. The chain criterion (Theorem 12.7.15) restates it as the absence of a bad chain. The criterion is proved here and in Lean.
6. K1 and K2 give $\mathrm{Fund}_4$ (Theorem 12.7.13, which is Proposition 12.1.12). Proved here. It uses the bound on the fundamental locus (Theorem 12.2.24), which is proved here.
7. $\mathrm{Fund}_4$ and items 1 and 2 give Target T8 over $k$ (Proposition 12.1.7, Steps 3 to 5). Proved here.
8. Items 4 to 7 together are Corollary 12.1.13. With item 3 they are Corollary 12.7.31. Both are proved here as implications, and their hypotheses are open.
9. Over a field that is not algebraically closed there is no arrow to Target T8 for one variety (Remark 12.1.15). Open. The Lean plan tamnd/singularity-lean#686 names this case the kernel K5, and no proved statement fills the gap.
10. For the global form, Conjecture 2.7.13 holds if and only if $\mathrm{Patch}_4^{\rm ac}$ and K4 hold (Proposition 12.1.8). Proved here and in Lean. K4 (Conjecture 12.1.11) is open. $\mathrm{Patch}_4^{\rm ac}$ asks for resolutions that are isomorphisms over the regular locus. Theorem 12.7.2 gives only a regular modification (proved here, from $\mathrm{LU}_4^-$ and $\mathrm{Fund}_4$), and the passage to a resolution is open (Proposition 12.7.4 and Remark 12.7.5). Target T8 does not need this passage.

In dimension 3 the same chain is complete. Principalization on a regular 3-fold (Theorem 12.6.3, cited) gives the patching theorem of Cutkosky (Theorem 12.6.6, proved here), and this gives $\mathrm{Fund}_3$ (Corollary 12.6.7). Section 12.6 marks the steps that need K1 or K2 in dimension 4 (Remark 12.6.14).
