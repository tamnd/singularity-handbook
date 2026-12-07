---
title: The reduction theorem
nodes: [SG0V10080N, SG0V10080P]
sources: [Kat94]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction theorem

With the local hypothesis fixed, we can state the theorem that Part III proves. Its hypothesis is property (R) at every valuative point of every link frame of bounded effective dimension, and its conclusion is the one blowup form of resolution in that dimension. This section states the theorem and two consequences, and explains the proof in four steps, each with the chapter in which it is carried out. Nothing in the outline is used before Section 12.3, where the proof is completed.

**Theorem 8.5.1 (reduction theorem).** Let $k$ be an F-finite field of characteristic $p$ and $n \ge 0$, and assume Statement $\mathrm P_n(k)$ (Section 11.2). Assume further that every link frame $A$ over $k$ with $n(A) \le n$ has property (R) at every valuative point of $\mathcal L(A)$. Then $\mathrm{OB}_n(k)$ holds. In addition, for every pair $(X, B)$ over $k$ with $\dim X \le n$ and every coherent ideal $I \subseteq \mathcal O_X$ with $V(I) \subseteq B$, the strong resolution $J$ can be chosen so that, with $\sigma \colon W = \operatorname{Bl}_J X \to X$, the ideal $I\mathcal O_W$ is invertible and is generated at every point of $W$ by a monomial in local equations of the components of $\sigma^{-1}(B)$.

Node: SG0V10080N · Lean: none

The proof is in Section 12.3: Theorem 11.2.4, which assumes Statement $\mathrm P_n(k)$, turns the hypothesis on points into global property (R) for every link frame $A$ with $n(A) \le n$, and Theorem 12.3.1 deduces $\mathrm{OB}_n(k)$ from global property (R) of trivial frames. The second assertion then follows from the first by Corollary 8.1.7, which needs nothing but $\mathrm{OB}_n(k)$. Statement P collects the inputs of the triple induction of Chapter 11 that the book does not prove: positive answers to Questions 11.3.4, 11.3.5, 11.4.2, 11.4.6, 11.4.7 and 11.4.9, and the base change axiom (V5). It is open, and Theorem 8.5.1 is proved only under it; Theorem 12.3.1, the last step, needs no such hypothesis.

The hypotheses of Theorem 8.5.1 make no reference to Statements M, F and C. Property (R) at points is a statement about link frames, and it can be checked by hand in examples, as Example 8.4.6 began to do for E6. To connect the theorem to the local statements one needs a positive answer to Question 8.4.3, and we record the result in that form.

**Corollary 8.5.2.** Let $k$ be an F-finite field and $n \ge 0$. Assume Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$, and assume that Question 8.4.3 has a positive answer for $k$ and $n$. Then $\mathrm{OB}_n(k)$ holds, and every reduced separated scheme $X$ of finite type over $k$ with $\dim X \le n$ has a resolution by one blowup $\operatorname{Bl}_J X \to X$ with $V(J) = \operatorname{Sing} X$, in which the preimage of $\operatorname{Sing} X$ is an snc divisor.

Node: SG0V10080P · Lean: none

*Proof.* The positive answer to Question 8.4.3, applied with the three Statements, says that every link frame $A$ over $k$ with $n(A) \le n$ has property (R) at every valuative point. Theorem 8.5.1, with Statement $\mathrm P_n(k)$, gives $\mathrm{OB}_n(k)$, and Corollary 8.1.6 gives the resolution. $\square$

Neither the hypotheses of Corollary 8.5.2 nor the positive answer to Question 8.4.3 is proved in this book. The corollary records which inputs the method needs, and in which form.

### Outline of the proof of Theorem 8.5.1

*Idea of the proof.* The link $\mathcal L(X, \pi)$ of a boundary pair is compact, and its points are the places at which a blowup can fail to be regular (Lemma 8.2.4). Property (R) at a point says that near each level fibre some normalized blowup is as good as it can be for a given ideal. The proof glues these local blowups into one, by an argument on the compact space in which the gluing is done with ideals and not with schemes. Gluing needs the induction on frames of Chapter 11, because the hypotheses of the gluing theorem at one frame are statements about smaller frames. The result is one normalized blowup of the normalization whose local rings are log regular, and Chapter 12 turns it into one blowup of $X$ that is regular with snc boundary. We describe the four steps.

1. *The language of control (Chapter 9).* For stable ideals $I$, $J$ and a link point $w$, "$I$ controls $J$ at $w$" is defined by the log Taylor coefficients of $J$ at the centre of $w$ on the normalized blowup $X_I$. Control of $\mathcal O$ at $w$ means that $X_I$ is log regular at the centre of $w$. Chapter 9 proves that control is stable under products, sums and powers, that it can be refined, and that the set of points at which an ideal is controlled is closed in a suitable sense; it also shows that control at a point is not a condition on the centre alone.
2. *The abstract patching theorem (Chapter 10).* On a compact space with a family of models, log functions and a small set of axioms, Chapter 10 proves that a list of local and inductive hypotheses gives one model that sees a given log function everywhere, and that agrees with a given model on a region where that one already sees it. The proof is a finite induction over a cover by boxes, made possible by compactness.
3. *Frames and the triple induction (Chapter 11).* Each link frame gives a patching system. Some of the hypotheses of the patching theorem hold for every frame. Two of them are clauses (R1) and (R2) of property (R) at points. The remaining ones are global property (R) of round frames, which adjoin a coordinate at a critical radius of a flow, and of closure frames, which pass to the closure of a torus stable stratum; both are smaller than the given frame in the lexicographic order of the triple $(n, m, j)$ of effective dimension, codimension and torus rank, and clause (R3) is what lowers the codimension for round frames. Induction on $(n, m, j)$, with the inputs collected in Statement P, gives global property (R) for every frame with $n(A) \le n$ (Theorem 11.2.4).
4. *One blowup (Chapter 12).* Global property (R) of the trivial frame of the pair $(X_1, \pi)$ of Proposition 8.2.2, with $J = \mathcal O$, gives a stable ideal $I$ such that the normalized blowup of $X_1$ along $I$ is log regular at every point of the boundary. One more normalized blowup, toric and given by a regular subdivision (Section 6.5, after Kato [Kat94]), makes it regular with snc boundary. The composition lemma (Section 6.2) writes the two steps and the passage from the normalization $\tilde X$ to $X_1$ as one normalized blowup of $\tilde X$; a Veronese argument makes it an honest blowup; and the conductor argument of Proposition 8.1.10 (Proposition 12.2.6) descends it to one blowup of $X$.

The induction in Step 3 is where the effective dimension enters. A frame of effective dimension $n$ can have a function field of larger transcendence degree, because the torus coordinates do not count; this is why the hypothesis of Theorem 8.5.1 is about frames with $n(A) \le n$ and not about varieties of dimension at most $n$. Closure frames of strata have effective dimension at most $n$, and round frames keep it, so the induction stays inside the class to which the hypothesis applies.

**Remark 8.5.3 (what the theorem does not use).** The proof of Theorem 8.5.1 uses no factorization of birational maps, no Noetherian induction on a bad locus subject to a closure condition, and no valuations of rank greater than one. The valuations that occur are the points of the link, which are rank one seminorms, and the only global input is the compactness of the link (Section 7.4). The Notes of Chapter 10 explain where each of the three would enter an argument by gluing local resolutions, and why the patching on the link avoids it.
