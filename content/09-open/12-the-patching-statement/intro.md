# The patching statement

This chapter treats Target T8, the patching statement in dimension 4, as one text for students. Let $p$ be a prime, let $k$ be a field of characteristic $p$, and let $X$ be an integral variety of dimension 4 over $k$. Target T8 says: if each valuation of $k(X)/k$ with a center on $X$ has local uniformization, then there is a proper birational morphism $X' \to X$ with $X'$ regular. This is Conjecture 2.9.7 ($\mathrm{Patch}_4$, Form 1), and in this chapter it is Conjecture 12.1.1. Target T8 is open for each prime $p$.

Section 2.9 is a survey with three small propositions, and the sections of Part 3 on the fundamental theorem of Zariski are research records. This chapter writes the global layer of the problem again from the start. It defines each object, it proves each step that is a theorem, and it states each open step as a named kernel with its known cases.

### What the chapter proves, and what it does not prove

The chapter does not prove Target T8. It does not prove local uniformization or resolution of singularities in characteristic $p$ and dimension 4, and it never uses them as facts. Under local uniformization in dimension 4 over $k$, Target T8 for all varieties of dimension 4 over $k$ is equivalent to resolution in dimension 4 over $k$ (Proposition 12.1.6). Corollary 12.4.5 adds the problem on two models, in each dimension $n$. So a proof of Target T8 is as hard as the global half of the open problem.

The chapter proves these steps in full. Section 12.2 proves the uniqueness of the center on a separated model, the existence of the center on a proper model, the description of birational morphisms by domination, the basic properties of the join, and the bound of codimension 2 for the fundamental locus of a rational map from a normal model to a proper model. Section 12.3 proves the quasi-compactness of the Zariski-Riemann space and the compactness step, Proposition 2.9.2, in full (Theorem 12.3.9). Section 12.1 proves that the fundamental theorem of Zariski in dimension 4, $\mathrm{Fund}_4$, gives Target T8 over an algebraically closed field (Proposition 12.1.7). Section 12.4 proves the bookkeeping of the forms in each dimension. Section 12.5 proves the factorization of birational morphisms of regular surfaces into blowups of points, and it deduces every form in dimension 2 from the theorem of Lipman. The chapter quotes the valuative criteria from Hartshorne, the openness of the regular locus from Volume 1, Chow's lemma, and the theorem of Lipman on surfaces.

The open part is named by three kernels: K1, weak principalization on a regular 4-fold in characteristic $p$; K2, the condition (A$^{\rm w}$) along the fundamental curves; and K4, the change of the base field. K1 and K2 give $\mathrm{Fund}_4$, which the Lean work calls K3 (Proposition 12.1.12). These kernels are not the cell kernels K1, K2 and K3 of Section 2.7 (Remark 12.1.14). Over a field that is not algebraically closed, the chapter gives no route to Target T8 for one variety.

Lean: Target T8 in Form 1 is not in Lean. The global form, Conjecture 2.7.13, is the statement `Singularity.resolution_of_localUniformization_four`, which is not proved. Section 12.2 compares the models of this chapter with the models of Zariski in the Lean file `Singularity/Statements/Fundamental.lean`.

### The sections

Section 12.1 states Target T8, the two layers of the problem, and the forms of local uniformization. It proves the comparison of the forms (Lemma 12.1.4), the relation with resolution (Proposition 12.1.6), and the route from $\mathrm{Fund}_4$ to Target T8 over an algebraically closed field (Proposition 12.1.7). It states the kernels K1, K2 and K4 as Conjectures 12.1.9 to 12.1.11, and it gives the map of the proof.

Section 12.2 defines models, centers, birational morphisms and joins. It proves the uniqueness and the existence of centers, it compares models with the finite sets of affine charts of Zariski that the Lean work uses, and it proves that the fundamental locus of a rational map from a normal model to a proper model has codimension at least 2 (Theorem 12.2.24).

Section 12.3 proves the quasi-compactness of the Zariski-Riemann space (Theorem 12.3.2), states the openness of the regular locus (Theorem 12.3.6), and gives the full proof of Proposition 2.9.2, parts 1 and 2 (Theorem 12.3.9), with two worked examples.

Section 12.4 states the problem on two models $\mathrm{E}_n$ and Forms 1 and 2 of the patching statement in each dimension $n$, and it proves that under $\mathrm{LU}_n(k)$ the problem on two models, Form 1 and the global form are each equivalent to $\mathrm{Res}_n(k)$ (Corollary 12.4.5). It also proves that Form 1 gives Form 2, and that in Target T8 it is enough to assume local uniformization for the valuations of rank one with a residue field algebraic over $k$ (Proposition 12.4.12).

Section 12.5 proves every form in dimension 2 over each field (Theorem 12.5.8), and this rests on the theorem of Lipman, which it cites (Theorem 12.5.7). It also proves the factorization of birational morphisms of regular surfaces into blowups of points (Theorems 12.5.4 and 12.5.5), and it works out Example 2.9.13 in full (Example 12.5.10).

Each section has exercises with hints. Each section ends with a list of what it does not prove, its status and its references.
