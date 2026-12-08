---
title: The open case of dimension four
nodes: [SG00000007, SG0000001H, SG0000001J, SG00000009, SG0000001X, SG00000014, SG00000015, SG00000016, SG00000017]
sources: [CP19, CP08, Moh87, HP19a, Hau10, Hir67, CJSch19, CSch21]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The open case of dimension four

This section says what a proof in dimension 4 along the lines of Cossart and Piltant would need, and it points to the statements of Volume 9. We prove one small result, Proposition 4.2.1, which is a consequence of Theorem 3.2.6. The rest of the section is a map of the gaps.

### The statements

Resolution of varieties of dimension 4 in characteristic $p$ is Conjecture 2.1.1 of Volume 9.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP`

The method of Zariski splits it into two statements: local uniformization in transcendence degree 4, Conjecture 2.3.1 of Volume 9, and the patching of local solutions in dimension 4, Conjecture 2.3.2 of Volume 9. Both are open.

Node: SG0000001H · Lean: `Singularity.LocalUniformizationFour` (the statement only)

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four` (the statement only)

The equations of Section 2.3 in four variables, $z^p + g(x_1, \dots, x_4)$, are the case $n = 4$ of the problem P1, Conjecture 1.5.1 and Conjecture 2.3.7 of Volume 9. By Theorem 1.5.5 of Volume 9, resolution in dimension 4 implies this case.

Node: SG00000009 · Lean: `Singularity.PurelyInseparableHypersurfaceResolution`

Node: SG0000001X · Lean: `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim`

### The plan of Cossart and Piltant in dimension four

We sort the proof of Theorem 1.1.3 into four parts, close to the plan of Section 1.2. For each part we say what is known when $n = 4$.

1. *The reduction to degree $p$.* The plan of proof of Proposition 2.2.1 has four steps. Step 2, the Noether normalization [Mat, Theorem 29.4], does not use the dimension. The ramification theory of valuations in Step 4 does not use it either, but [CP19] also applies the principalization of ideals in dimension 3 [CP19, Proposition 4.4, p. 141] in Step 4. In the proof of [CP19, Proposition 4.10, p. 150] this principalization is applied on p. 151 for Step 3 and on pp. 154 to 156 for Step 4. For varieties, Step 1, the patching, becomes Conjecture 2.3.2 of Volume 9 when $n = 4$. Steps 3 and 4 and condition (E) use principalization and embedded resolution in dimension 3 (Section 4.1). Their analogues in dimension 4 are open.
2. *The polyhedron and the invariants.* The polyhedron of Hironaka, the invariants $\delta$, $\epsilon$, $\omega$ and $\iota$, and Theorems 3.2.6 and 3.2.7 hold for each $n$ (Section 4.1). Both theorems assume condition (E), which for $n = 4$ is not known to be reachable.
3. *The decrease.* An analogue of the Projection Theorem for $n = 4$ is not known. The projection of [CP19] maps a polyhedron in $\mathbb{R}^3$ to a polygon in $\mathbb{R}^2$, and for $n = 4$ there is no known replacement. The phenomenon of Example 4.1.1 and the open questions of [CP19, Remark 3.19 and Section 9.2.1] enter here.
4. *Small multiplicity.* The step from multiplicity less than $p$ to a regular point is [CP14] for $n = 3$.

So part 2 is available, and parts 1, 3 and 4 need new theorems. In our view part 3 is the hardest part, since no analogue of the Projection Theorem is known for $n = 4$. A proof of an analogue of Theorem 1.2.6 for $n = 4$ would not be enough by itself, because the reduction of part 1 also uses dimension 3. Volume 9, Section 2.3, describes this route, the route of characteristic polyhedra, together with the other routes.

Node: SG00000014 · Lean: `Singularity.charPolyhedron` (the definition, invariance under $z \mapsto z + \psi$, and one direction of the vertex criterion) and Volume 7, Proposition 1.2.7, for $z^q + F$ with $F$ clean

Cossart, Jannsen and Schober prove that the characteristic polyhedron is intrinsic [CJSch19], and Cossart and Schober use it to build an invariant that drops for surfaces without completion [CSch21]. These results are steps toward a theory of the polyhedron that does not depend on the dimension 3.

### Degree p and the residual order

The reduction of Chapter 2 needs only equations of degree $p$. This is the reason why the examples of Volume 7 do not contradict the method of Cossart and Piltant. The kangaroo example, Example 1.4.2 of Volume 7, has degree $q = 4$, and the cycle of Hauser and Perlega, Theorem 1.4.3 of Volume 7, has degree $q = p^3$.

Node: SG00000016 · Lean: `Singularity.Examples.kangaroo` (the computation of Example 1.4.2 of Volume 7)

Node: SG00000017 · Lean: none yet (one cycle is certified, Example 1.4.5 of Volume 7)

For $q = p$, Moh's bound, Theorem 1.4.1 of Volume 7, allows an increase of the residual order by at most $1$ under a point blowup, and Example 3.3.1 shows such an increase. Proposition 3.2.4 shows that, for $X^p + f$ over a perfect field, the residual order is the invariant $\epsilon$ of Cossart and Piltant, and Theorem 3.2.6 shows that $\omega \in \{\epsilon - 1, \epsilon\}$ does not increase under its hypotheses. Both facts hold for each $n$, but Theorem 3.2.6 assumes condition (E), and for $n = 3$ Cossart and Piltant reach condition (E) with theorems on regular schemes of dimension 3 (Section 2.2). So for the equations $z^p + g(x_1, \dots, x_4)$ two things are missing: a way to reach condition (E), and a proof that the invariant decreases.

Node: SG00000015 · Lean: `Singularity.residualOrderAlong_pointChart_le` (for point blowups of polynomials)

Proposition 4.2.1 below says what Theorem 3.2.6 gives along a sequence of point blowups. It is a consequence of Theorem 3.2.6, and it holds for each $n$.

**Proposition 4.2.1.** Let $S_0$ be an excellent regular local ring of dimension $n \ge 1$ with residue field of characteristic $p$, let $h_0 \in S_0[X]$ be a reduced monic polynomial of degree $p$ that satisfies condition 1 or condition 2 of Theorem 1.2.6, and assume that $(S_0, h_0, E_0)$ satisfies condition (E). Let
$$(X_0, x_0) \leftarrow (X_1, x_1) \leftarrow (X_2, x_2) \leftarrow \cdots$$
be a finite or infinite sequence of local blowups, where $x_0$ is the point over $\mathfrak{m}_{S_0}$, each $x_r$ is the point over the maximal ideal of $S_r$, and $(X_{r+1}, x_{r+1})$ with the triple $(S_{r+1}, h_{r+1}, E_{r+1})$ is a local blowup of $(X_r, x_r)$ along the closed point $x_r$ (Section 3.2). Assume that $m(x_r) = p$ and $\omega(x_r) > 0$ for each $r$. Then these hold for each $r$.

1. $(S_r, h_r, E_r)$ and $x_r$ satisfy the hypotheses of Theorem 3.2.6.
2. $\iota(x_{r+1}) \le \iota(x_r)$, and $\omega(x_{r+1}) \le \omega(x_r) \le \omega(x_0)$.
3. If $\epsilon(x_{r+1}) > \epsilon(x_r)$, then $\epsilon(x_{r+1}) = \epsilon(x_r) + 1$ and $\epsilon(x_r) = \omega(x_r) = \omega(x_{r+1})$.
4. $\epsilon(x_r) \le \omega(x_0) + 1 \le \epsilon(x_0) + 1$.

Lean: not in Lean yet. The step of part 3 that gives $\epsilon(x_r) = \omega(x_r) = \omega(x_{r+1})$ is `Singularity.cpOmega_eq_of_lt`.

*Proof.* Part 1. We use induction on $r$. For $r = 0$ this is the assumption. Let the claim hold for $r$. The ring $S_{r+1}$ is the localization of a chart $B = S_r[\mathfrak{m}_{S_r}/u]$ of the blowup of $S_r$ at its maximal ideal, with $u \in \mathfrak{m}_{S_r} \setminus \mathfrak{m}_{S_r}^2$. By Volume 1, Theorem 1.10.6, $B$ is a Noetherian regular domain, so $S_{r+1}$ is a regular local ring. It is excellent by Volume 1, Theorem 5.2.8, since it is a localization of a finitely generated $S_r$-algebra. The element $u$ is a nonzero element of the maximal ideal of the domain $S_{r+1}$, so $\dim S_{r+1} \ge 1$. The residue field of $S_{r+1}$ contains the residue field of $S_r$, so it has characteristic $p$. Since $m(x_r) = p$, the center $\{x_r\}$ is Hironaka-permissible with respect to $E_r$, and it is permissible of the first kind [CP19, Definition 3.1, pp. 91 to 92]. So conditions (G) and (E) hold for $(S_{r+1}, h_{r+1}, E_{r+1})$ [CP19, Propositions 2.28 and 2.34] (Section 3.2). Condition (G) is condition 1 or condition 2 of Theorem 1.2.6. By [CP19, Proposition 2.22], the ring $S_{r+1}[X']/(h_{r+1})$ is a localization of the chart $A[\mathfrak{n}/u]$ of the blowup of $A = S_r[X]/(h_r)$ at the maximal ideal $\mathfrak{n}$ of $x_r$. This chart is a subring of the localization $A_u$, and $A$ is reduced by the induction hypothesis. So $A_u$, the chart and its localization are reduced, and $h_{r+1}$ is a reduced monic polynomial of degree $p$. With $m(x_{r+1}) = p$ and $\omega(x_{r+1}) > 0$, all the hypotheses of Theorem 3.2.6 hold at $x_{r+1}$.

Part 2. By part 1, Theorem 3.2.6 applies to the blowup along $\{x_r\}$, and it gives $\iota(x_{r+1}) \le \iota(x_r)$. The order on $\iota = (m, \omega, \kappa)$ is lexicographic, and $m(x_{r+1}) = m(x_r) = p$. So $\omega(x_{r+1}) \le \omega(x_r)$, and $\omega(x_r) \le \omega(x_0)$ follows by induction.

Part 3. The center is the point $x_r$, so its generic point is $y = x_r$. By the second statement of Theorem 3.2.6, $\epsilon(x_r) = \omega(x_r)$. The numbers $\epsilon$ are integers [CP19, Corollary 2.30, p. 39], and $\omega \in \{\epsilon - 1, \epsilon\}$ [CP19, Definition 2.68, p. 74] (Definition 3.2.5). So $\epsilon(x_{r+1}) \ge \epsilon(x_r) + 1$, and with part 2,
$$\epsilon(x_r) \le \epsilon(x_{r+1}) - 1 \le \omega(x_{r+1}) \le \omega(x_r) = \epsilon(x_r).$$
So all these numbers are equal. This gives $\epsilon(x_{r+1}) = \epsilon(x_r) + 1$ and $\omega(x_{r+1}) = \omega(x_r) = \epsilon(x_r)$.

Part 4. Since $\omega(x_r) \ge \epsilon(x_r) - 1$ and $\omega(x_0) \le \epsilon(x_0)$, part 2 gives $\epsilon(x_r) \le \omega(x_r) + 1 \le \omega(x_0) + 1 \le \epsilon(x_0) + 1$. $\square$

Part 3 gives the bound of Moh for $q = p$ again, now from Theorem 3.2.6 and under condition (E), and it adds that $\epsilon$ can go up only at a point with $\epsilon = \omega$. Part 4 is the bound $d_0 + p^{e-1}$ of the stability theorem of Moh in the case $e = 1$ (Volume 7, Section 1.4), for the invariant $\epsilon$ of Cossart and Piltant. So along a sequence of point blowups with $m = p$ and $\omega > 0$ the residual order cannot tend to infinity, as it does in the cycle of Hauser and Perlega with $q = p^3$ (Volume 7, Theorem 1.4.3). Proposition 4.2.1 has three limits. It needs condition (E) at the start, which for $n = 4$ is not known to be reachable. It needs $\omega > 0$ at each step, and it says nothing after a point with $\omega = 0$, where Theorem 3.2.7 applies instead. And it gives no decrease. Example 4.1.1 is a sequence of this kind in which $(m, \epsilon, \omega)$ does not change (Proposition 4.1.3(6)).

Hauser and Perlega study the residual order in all dimensions [HP19a], and Hauser explains why the equations $z^p + g$ are the core of the problem [Hau10]. Volume 7 develops this approach, and Volume 9, Section 1.5, states the problem P1 for these equations.

### Lean

The map has Lean statements for the conjectures of Volume 9 that we quote, and none of them is proved. The Lean work on the characteristic polyhedron and on Moh's bound belongs to other parts of the project. This volume does not claim a Lean proof of any statement in Chapters 3 and 4.

### Notes and references

For the open problems in dimension 4 and the other routes see Volume 9, Chapter 2. For the residual order see Volume 7, Chapter 1.
