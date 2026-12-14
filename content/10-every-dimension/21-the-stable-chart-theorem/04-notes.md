---
title: Notes
nodes: []
sources: [Mac36, Vaq07, Ber90, KKMS, Mat, Tem08, Per07, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Notes

*The method.* The formulation of Statement C, with stable charts over the Hahn field $\hat\Omega$, generic flows obtained by evaluating formal flows at Gauss parameters, translations with caps and radii, and the plan of a proof by induction on the corank through pushes, is the method of this book. Statement C is a hypothesis of the main theorem and of its corollaries in Part VI, and the book does not prove it. Section 21.3 records how far the proof has come.

*Key polynomials.* The levels of Example 21.2.3 and Worked example 20.4.6 are the steps of a chain of key polynomials for the valuation of $k(x, y)$ over $k(x)$. Key polynomials and their augmentations go back to MacLane [Mac36], who described the extensions of a discrete valuation to a rational function field by finite chains of augmentations. Vaquié [Vaq07] extended the theory to arbitrary valuations and introduced the limit augmentations that a point such as that of Example 18.3.9 requires, where the chain is infinite and its values converge without reaching the valuation. The push of Section 21.3 stops such a chain at a level determined by the radius of the new variable.

*Points of the Berkovich line.* Over a complete algebraically closed field [the points of the Berkovich affine line are of four types: classical points, the generic points of closed discs of radius in the value group and of radius outside it, and limits of decreasing sequences of discs with empty intersection]{.unproved latex-cmd="hbwarn"} [Ber90, Section 1.4]. Over the completion $\hat C$ of the algebraic closure of $k(x)$, the element $y$ of Example 18.3.9 defines a point of the fourth type: by Step 1 of its proof no element of $\hat C$ lies within $e^{-1}$ of $y$, so the decreasing discs of Figure 18.3.1 have empty intersection in $\hat C$. The element $y + u$ produced by the push is the generic element of the disc of radius $c$ around $y$, a point of the second or third type according as $\log c/\log|x|$ is rational or not. So on the line the push replaces a point of the fourth type by one of the second or third, and this is the drop of the corank in Section 21.3.

*Toric refinements.* The toric refinements of Definition 20.3.2 are the local form of the regular subdivisions of fans in the theory of toric and toroidal embeddings of Kempf, Knudsen, Mumford and Saint-Donat [KKMS]. Finding a refinement in which a given vector of values with $\mathbb Q$-independent coordinates is positive, as in Step 4 of Example 21.1.9, is a problem of simultaneous approximation, and [the unimodular matrices that solve it can be produced by multidimensional continued fractions in the sense of Perron]{.unproved latex-cmd="hbwarn"} [Per07].

*Completions.* At a point of corank $0$ [the completion of the local ring of a monomial chart is a ring of formal power series over its residue field]{.unproved latex-cmd="hbwarn"}, by Cohen's structure theorem for complete regular local rings containing a field [Mat, Theorem 29.7]. Over an imperfect ground field a completion of this kind can have no coefficient field that contains $k$: Worked example 20.3.8 gives such a point of corank $0$ over $\mathbb F_p(s)$, where the identification with power series over the residue field moves $s$. That point has an inseparable residue field and no monomial chart, so it says nothing directly about charts, at which the residue field is separable over $k$. It is the example behind the choice to require the generic flows of Statement C only to be near the identity on $k$ (Remark 21.1.6 (d)).

*Additive groups.* The description of closed subgroups of $\mathbb G_a^e$ in characteristic $p$ as zero sets of additive polynomials, used in Part 5 of Section 21.3, is in Demazure and Gabriel, *Groupes algébriques*, Tome I (Masson, 1970), Chapter IV, §3. Additive polynomials themselves go back to Ore (Theorem 5.4.2).

*Equivariance.* The equivariant action of Section 21.3 is close in spirit to the use of group actions in Temkin's functorial desingularization [Tem08]: there [a resolution that is functorial for regular morphisms is equivariant under smooth group actions, since the action and projection morphisms of a smooth group action are smooth, hence regular]{.unproved latex-cmd="hbwarn"}, while here the action is built first and the chart is then required to be stable under it.
