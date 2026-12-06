# Patching

This chapter treats target G8, patching: $\mathrm{Patch}(p, n)$ for every prime $p$ and every $n$. Status: open for $n \ge 4$. Milestone: "G8. Patching".

In this edition the chapter has eleven sections. Sections 8.1 to 8.5 follow the route of Cutkosky through the fundamental theorem. Sections 8.6 to 8.11 follow a second route, the projective induction. Section 8.1 replaces $\mathrm{Patch}(p, n)$ by the step form $\mathrm{PatchStep}(p, n)$, which an induction on the dimension can use (Lemma 8.1.3), and proves in every dimension and over every field that local uniformization and the fundamental theorem $\mathrm{Fund}_n$ give a regular projective model and a regular modification of each variety (Theorem 8.1.5). It also shows that, under local uniformization, $\mathrm{Fund}_n$ is equivalent to projective regular modification in dimension $n$.

Section 8.2 writes the construction of Cutkosky in dimension $n$ and proves that weak principalization and the closure condition $(\mathrm{A}^{\mathrm{w}})$ give $\mathrm{Fund}_n$ (Theorem 8.2.6). The chain criterion (Theorem 8.2.5) turns the closure condition into the absence of bad chains of components of the fundamental locus.

Section 8.3 proves the codimension 2 lemma in every dimension (Lemma 8.3.2): with a strong principalization, no point of the fundamental locus over the regular locus maps to a point of codimension 2. So every bad chain starts at a component whose image has codimension $c$ with $3 \le c \le n - 1$ (Corollary 8.3.5).

Section 8.4 draws the consequences in dimensions 3 and 4. In dimension 3 the range is empty, and with the strong principalization of Cossart-Piltant this gives $\mathrm{Fund}_3$ over every field and over excellent bases (Corollary 8.4.2). In dimension 4 a bad chain can start only at a curve of $V_1$ through a singular point, and the toric pair of Volume 9 shows that this happens: the closure condition fails for one choice in the construction (Theorem 8.4.7).

Section 8.5 states the reduction of $\mathrm{PatchStep}(p, n)$ to three open problems in dimension $n$, the closure condition (G-a), strong principalization (G-b) and the isomorphism over the regular locus (G-c), with sub-problems that would close each, the circularity (G-d), and a comparison with the literature.

Section 8.6 proves the gluing criterion (Theorem 8.6.7): a projective regular modification whose non-isomorphism locus splits into a part in the regular locus and a disjoint rest can be changed into one that is an isomorphism away from the rest. So a variety has a projective resolution that is an isomorphism over its regular locus if and only if some projective regular modification satisfies a closure condition (Corollary 8.6.8).

Section 8.7 defines projective resolution with the isomorphism clause, $\mathrm{H}_m(K)$ and $\mathrm{H}(p, m)$, and shows that $\mathrm{H}(p, n - 1)$ moves the singular locus of a modification over finitely many closed points of the base (Proposition 8.7.4). It defines the residual statement $\mathrm{RelRes}_{n, \mathrm{closed}}$ and proves it in dimension 3 over every field (Theorem 8.7.8).

Section 8.8 defines the statement $\mathrm{SA}_n$ on strict transforms and proves its curve case in every dimension, over every field and over excellent local bases (Theorem 8.8.3), with point blowups, normalizations and the Smith normal form over a discrete valuation ring.

Section 8.9 proves $\mathrm{ISO}^{\mathrm{pr}}(p, 3)$ over every field from strong principalization and Abhyankar's theorem only (Theorem 8.9.4), the equivalence of $\mathrm{H}_3$, $\mathrm{LU}_3$ and $\mathrm{Res}^{\mathrm{pr}}_3$ (Theorem 8.9.6), and $\mathrm{H}(p, 3)$ for every $p$ (Corollary 8.9.7). The last result uses [CP19, Theorem 1.1(i)] as published, and so depends on the sketch in [CP19, Proposition 4.6, Step 4], but only for complete local rings (statement (M), Remark 8.9.8).

Section 8.10 shows that $\mathrm{H}$ gives the Lean statement $\mathrm{Res}$ (Theorem 8.10.1), and that under $\mathrm{H}(p, n - 1)$ the statement $\mathrm{H}_n(K)$ is equivalent to $\mathrm{RelRes}_{n, \mathrm{closed}}(K) \wedge \mathrm{LU}_n(K) \wedge \mathrm{SA}_n(K)$ (Theorem 8.10.6). This gives the projective step statement $\mathrm{PatchStep}^{\mathrm{pr}}(p, n)$, whose iteration gives $\mathrm{Patch}(p, n)$ (Corollary 8.10.9).

Section 8.11 treats dimension 4. It reduces $\mathrm{SA}_4$ to the statement $\mathrm{SA}^{\mathrm{surf, fib}}_4$ about one surface whose bad points lie over finitely many closed points (Theorem 8.11.5), collects the reductions of $\mathrm{RelRes}_{4, \mathrm{closed}}$, and states both as open problems (Problems 8.11.9 and 8.11.10).

Status of the chapter. $\mathrm{Patch}(p, n)$ is proved for $n \le 3$, given [CP19, Propositions 4.2 and 4.4] and Lipman's theorem (Corollary 8.10.9), and $\mathrm{H}(p, 3)$ and so $\mathrm{Res}(p, 3)$ hold over every field, with the caveat of Corollary 8.9.7. For $n \ge 4$, $\mathrm{Patch}(p, n)$ is open. In dimension 4 the projective induction needs, beyond local uniformization, exactly the two statements $\mathrm{RelRes}_{4, \mathrm{closed}}$ and $\mathrm{SA}^{\mathrm{surf, fib}}_4$.
