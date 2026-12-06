# The ground field

This chapter treats target G7, the ground field: $\mathrm{GF}_m(p)$ for every prime $p$ and every $m$, that is $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies $\mathrm{LU}(p, m)$. Status: open for $m \ge 4$. Milestone: "G7. Ground field".

In this edition the chapter has four sections. Section 7.1 states $\mathrm{GF}_m(p)$ and its variants with their Lean names, and splits the step into descents along the constants: the inseparable descent along one $p$-th root of a constant, and the Galois descent over a perfect field, which splits again into an inert part and a split part (Theorem 7.1.7). It also shows that each step is a descent along a torsor under a finite group scheme.

Section 7.2 treats the Galois half. The Galois step has trivial inertia, so ramification theory gives nothing. The inert step is local uniformization that is equivariant for a free action of the Galois group, and the split step lies in the henselization, so it is an instance of the henselian descent HD of target G6.4.

Section 7.3 treats the inseparable half. Its main result, Theorem 7.3.4, proved with the theorem of Kimura-Niitsuma, says that descent at one uniformizing model holds if and only if the saturated derivation of the step does not vanish at the center. For valuations with separable residue field the inseparable half is local uniformization that is equivariant for $\alpha_p$.

Section 7.4 states the gap as four open problems, SL1 to SL4, and proves that they close it in dimension 4, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$. It treats rational places, a test from the model theory of large fields, spreading out over perfect fields, and the quasi-excellent route. The test is a consequence of Theorem 5 of the preprint [KK26] of Knaf and Kuhlmann, which we read in its first arXiv version.

Volume 9, Sections 14.10, 14.12, 14.13 and 14.20, state the same results in transcendence degree 4, in the language of the descents of $\mathrm{G}(p)$, and give the proofs in full. Each section of this chapter points to the matching statements there.
