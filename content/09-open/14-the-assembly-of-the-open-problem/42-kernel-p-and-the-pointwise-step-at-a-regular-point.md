---
title: "Kernel P and the pointwise step at a regular point"
nodes: [SG0000001J]
sources: [AM69, Har, KK05, CP19, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Kernel P and the pointwise step at a regular point

Kernel P is the patching statement $\mathrm{P}(p) = \mathrm{Patch}(p, 4)$ of Definition 14.1.2: if $\mathrm{LU}(p, m)$ holds for each $m \le 4$, then $\mathrm{Res}(p, 4)$ holds. It is open for each prime $p$. This section does two things. First, it states what the handbook proves about $\mathrm{P}(p)$ and what is open (Remark 14.42.1). The two routes toward $\mathrm{P}(p)$ in the handbook, the route of Chapter 12 and the route of Volume 10, Chapter 8, both need the local statement $\mathrm{RelPrinc}_{4, \rm closed}$ of Definition 12.32.20 over each field of characteristic $p$. Section 12.38 splits this statement into a pointwise step and a patching step. Second, the section applies the punctual theory of Sections 14.38 to 14.41, which was written for kernel G, to the pointwise step. The results are these.

1. Let $v$ be a valuation centered at a closed point $s$ of a regular 4-fold $X$ over a field $k$, and put $A = \mathcal{O}_{X, s}$. If each finite subset of $\mathcal{O}_v$ lies in a regular ring $S_J$ with $J$ an ideal of $A$ that contains a power of the maximal ideal, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form for every input $Y$ at $s$. Conversely, if $v$ satisfies condition (C) of Lemma 12.38.15, then the pointwise step at $v$ for the inputs of Remark 12.32.21, part 4, already gives this property of $A$, also when the pointwise step is not in blowup form (Theorem 14.42.4). So, under (C), the pointwise step at $v$ is a statement about $A$ and $v$ alone, with no input and no ideal. It is the statement $\mathrm{PLU}$ of Definition 14.39.4 on an affine neighbourhood of $s$ (Lemma 14.42.3).
2. Let $v$ have rank one, and assume that the quadratic sequence of $A$ along $v$ reaches $\mathcal{O}_v$. This holds for each discrete valuation, and for each valuation with $\sum_i\delta_i = \infty$ in the notation of Section 14.40. Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form for every input $Y$, over every field $k$. For a discrete valuation the corollary gives an explicit level in the quadratic sequence (Corollary 14.42.6). These valuations include valuations with $\kappa_v = k$ that are not Abhyankar valuations, for example the arc valuations of Example 14.42.9. Section 12.38 proves the pointwise step only for Abhyankar valuations. So this is a new case of Problem 12.38.30, part 2.
3. In rank one, the pointwise step of kernel P and the statement $(\mathrm{Pt})$ of kernel G both follow from punctual local uniformization on the affine models above a regular model (Remark 14.42.7). For the discrete valuations both are proved. For the valuations of rank one with $d = 0$ and a value group that is not discrete, both are open in general.

The proof of point 2 is short. The base $X$ of an input is regular, so $A$ is a regular center of the kind that Proposition 14.40.2 asks for, and the input supplies it. The section does not prove the pointwise step for all the valuations of rank one whose value group is not discrete, or for the valuations of rank at least $2$ that are not Abhyankar valuations. It does not touch the patching step (Remark 14.42.8). $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for any field $k$ of characteristic $p$, kernel P, kernel G, kernel K3, Target T0 and $\mathrm{Res}(p, 4)$ stay open.

### The setting

We keep the Conventions of Section 12.38. So $k$ is a field, and an input over $k$ is as in Definition 12.32.20: an integral regular quasi-projective 4-fold $X$ over $k$, a nonzero coherent ideal $I \subseteq \mathcal{O}_X$ with non-invertible locus $Z$, a closed point $s \in Z$, and a projective birational morphism $f \colon Y \to X_s$ with $Y$ integral that satisfies (H1) and (H2). We write $A = \mathcal{O}_{X, s}$, $\mathfrak{m}$ for its maximal ideal, $K$ for its fraction field, $x_1, \dots, x_4$ for a regular system of parameters of $A$, and $\varphi_1, \dots, \varphi_q$ for generators of $I_s = IA$. A valuation $v$ of $K$ is centered at $s$ if $A \subseteq \mathcal{O}_v$ and $\mathfrak{m}_v \cap A = \mathfrak{m}$. Its center on $Y$ is $y_0 = c_Y(v)$, with local ring $R_0 = \mathcal{O}_{Y, y_0}$. Good points, admissible blowups, the relative local uniformization $\mathrm{LU}^{\rm rel}(v, Y)$ of Definition 12.38.1 and condition (C) of Lemma 12.38.15 are as there. As in Proposition 12.38.5, $B_Y = A[c_1, \dots, c_r]$ is the coordinate ring of an affine open neighbourhood of $y_0$ in $Y$.

From Sections 14.13, 14.21, 14.39 and 14.40 we use the following, with the function field $E/K$ of those sections replaced by $K/k$. For a Noetherian domain $C \subseteq \mathcal{O}_v$ and a nonzero ideal $J$ of $C$, $\mathcal{O}(C, J, v)$ is the local ring at the center of $v$ of the blow-up of $\operatorname{Spec} C$ along $J$ (Lemma 14.13.5, part 3). For an ideal $J$ of $A$ we write $S_J = \mathcal{O}(A, J, v)$. This is the ring $S_J$ of Section 12.38. An *affine model* of $v$ over $k$ is a finitely generated $k$-subalgebra of $\mathcal{O}_v$ with fraction field $K$. Punctual ideals and punctual local rings of a Noetherian domain are as in Definition 14.38.2, and the quadratic sequence $(R_i)$ of a Noetherian local domain along $v$, with the numbers $\delta_i$, is as in the setting of Section 14.40. A valuation is *discrete* if its value group is isomorphic to $\mathbb{Z}$, and then we normalize it so that $v(K^\times) = \mathbb{Z}$.

### Kernel P in this handbook

**Remark 14.42.1 (the state of kernel P).** Let $p$ be a prime. We first list what the handbook proves about $\mathrm{P}(p)$.

1. *The two layers.* $\mathrm{Res}(p, n)$ holds if and only if Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ hold (Proposition 14.2.5). $\mathrm{Patch}(p, n)$ holds for $n \le 3$ (Proposition 14.2.6, cited). Volume 10, Corollary 8.10.9, gives a patching proof of $\mathrm{Patch}(p, n)$ for $n \le 3$ from [CP19, Propositions 4.2 and 4.4] and Lipman's theorem, with no use of [CP19, Theorem 1.1]. Proposition 12.1.8 splits $\mathrm{P}(p)$ into its form $\mathrm{Patch}^{\rm ac}_4$ over algebraically closed fields and the kernel K4 of Conjecture 12.1.11, and Lean proves the split (`Singularity.resolution_of_localUniformization_four_iff`).
2. *The route of Volume 10, Chapter 8.* $\mathrm{P}(p)$ follows from $\mathrm{PatchStep}^{\mathrm{pr}}(p, 4)$ (Volume 10, Corollary 8.10.9, with $N = 4$). By Volume 10, Corollary 8.10.8, $\mathrm{PatchStep}^{\mathrm{pr}}(p, 4)$ is equivalent to this statement: if $\mathrm{LU}(p, m)$ holds for each $m \le 4$ and $\mathrm{H}(p, 3)$ holds, then $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ and $\mathrm{SA}_4(K)$ hold for each field $K$ of characteristic $p$. Under $\mathrm{LU}(p, 3)$, Volume 10, Theorem 8.9.6, gives $\mathrm{H}(p, 3)$, and Volume 10, Theorem 8.11.5, shows that $\mathrm{SA}_4(K)$ is equivalent to $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$. So, under the hypothesis of $\mathrm{P}(p)$, two statements over each field $K$ of characteristic $p$ give $\mathrm{Res}(p, 4)$: $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ and $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ (Volume 10, Section 8.11).
3. *The route of Chapter 12.* Let $k$ be a field of characteristic $p$. Then $\mathrm{RelPrinc}_{4, \rm closed}(k)$ implies $\mathrm{K1}(k)$ (Theorem 12.32.22), $\mathrm{K2}(k)$, $\mathrm{Fund}_4(k)$ and $\mathrm{T8}(k)$ (Theorem 12.36.16, Corollary 12.36.18 for $k$ algebraically closed, and Theorem 12.42.2 for each $k$). If $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds for each field $k$ of characteristic $p$, then no descent of the ground field is needed (Corollary 12.42.3). With $\mathrm{LU}(p, 4)$, Target T8 over each field gives a regular modification of each integral variety of dimension at most 4 (Proposition 14.2.7, part 2). The step from a regular modification to a resolution is the isomorphism over the regular locus, the kernel K6 over each field of Definition 12.17.1, part 3 (Remark 14.2.8, part 1). The kernel K6 of Remark 12.7.5, item 5, is the form over algebraically closed fields.
4. *The common local statement.* $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is equivalent to the local form of $\mathrm{RelRes}_{4, \rm closed}(k)$ (Proposition 12.36.3). Volume 10, Remark 8.7.7, states that the local form implies the global form of Volume 10, Definition 8.7.6, and it does not write out the argument. So $\mathrm{RelPrinc}_{4, \rm closed}$ over each field of characteristic $p$ is the input that both routes share.
5. *The pointwise step.* An input is good if and only if it is good at the center of each valuation centered at $s$ with $\kappa_v$ algebraic over $k$ (Lemma 12.38.2). $\mathrm{LU}^{\rm rel}(v, Y)$ is proved for the Abhyankar valuations that satisfy (C) with $\kappa_v$ separable over $k$ (Theorem 12.38.16 and Remark 12.38.20), in particular for each Abhyankar valuation of rank one over an algebraically closed field (Corollary 12.38.17). For toric inputs the local problem has a repair (Proposition 12.38.26).
6. *The punctual theory.* Sections 14.38 to 14.41 prove, for kernel G, results on punctual local rings in rank one: the composition of punctual blow-ups (Lemma 14.39.2), the reduction to good models (Theorem 14.39.6), quadratic sequences (Corollary 14.39.7, Lemma 14.40.1 and Proposition 14.40.2), and blow-ups over the singular locus (Theorem 14.41.2). This section uses them for kernel P.

The following parts are open.

1. $\mathrm{P}(p)$ itself, for each prime $p$.
2. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for each field $k$ of characteristic $p$. Inside it: the patching step (Problem 12.38.30, part 3), the pointwise step for the Abhyankar valuations that fail (C) with $\dim R_w \ge 2$ (part 1), and the pointwise step for the valuations that are not Abhyankar valuations (part 2). This section proves a case of part 2 (Corollary 14.42.6).
3. On the route of Volume 10: $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ (Volume 10, Problem 8.11.10). On the route of Chapter 12: the kernel K6 over each field.

The hypothesis $\mathrm{LU}(p, 4)$ of $\mathrm{P}(p)$ is not part of kernel P. Its open parts are the kernels G and K3.

Status: a summary of results proved elsewhere in the handbook, with the status that they have there. It proves nothing new.

Lean: `Singularity.resolution_of_localUniformization_four` is $\mathrm{P}(p)$, the statement only. `Singularity.resolution_of_localUniformization_four_iff` is proved. Nothing else in this remark is in Lean.

### Punctual local uniformization at a regular point

**Definition 14.42.2 (punctual local uniformization at $A$).** Let $v$ be a valuation of $K$ centered at $s$.

1. An ideal $J$ of $A$ is *punctual* if $\mathfrak{m}^N \subseteq J$ for some $N \ge 1$. So $J = A$ or $J$ is $\mathfrak{m}$-primary, and $S_A = A$. This is Definition 14.38.2 for the ring $A$.
2. $\mathrm{PLU}(A, v)$ holds if, for each finite set $\mathcal{F} \subseteq \mathcal{O}_v$, there is a punctual ideal $J$ of $A$ such that $S_J$ is regular and $\mathcal{F} \subseteq S_J$.

Status: definition.

Lean: not in Lean.

**Lemma 14.42.3 (PLU at $A$ and on a neighbourhood).** Let $v$ be a valuation of $K$ centered at $s$, and let $\operatorname{Spec} B$ be an affine open neighbourhood of $s$ in $X$. Then $B$ is an affine model of $v$ over $k$, its center is $\mathfrak{b} = \mathfrak{m} \cap B$, and $B_{\mathfrak{b}} = A$. The punctual local rings of $B$ are exactly the rings $S_J$ with $J$ a punctual ideal of $A$. So $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(B)$ of Definition 14.39.4 holds for $v$.

Status: proved here, given Lemma 14.21.4 and [AM69, Proposition 3.11].

Lean: not in Lean.

*Proof.* The ring $B$ is a finitely generated $k$-algebra and a domain with fraction field $K$, because $X$ is integral and of finite type over $k$. It lies in $A \subseteq \mathcal{O}_v$. Its center is $\mathfrak{m}_v \cap B = \mathfrak{m} \cap B$, the prime ideal of $s$, so $B_{\mathfrak{b}} = A$ and $\mathfrak{b}A = \mathfrak{m}$. Let $L$ be a nonzero ideal of $B$. By Lemma 14.21.4, $\mathcal{O}(B, L, v) = \mathcal{O}(A, LA, v) = S_{LA}$. The ideal $L$ is punctual if and only if $\mathfrak{b}^NA \subseteq LA$ for some $N$, that is, if and only if $LA$ is a punctual ideal of $A$. Conversely, let $J$ be a punctual ideal of $A$, and put $L = J \cap B$. Then $LA = J$ [AM69, Proposition 3.11], so $L \ne 0$, $L$ is punctual, and $\mathcal{O}(B, L, v) = S_J$. $\square$

### The pointwise step

**Theorem 14.42.4 (the pointwise step is punctual local uniformization at $A$).** Let $k$ be a field, let $X$ be an integral regular quasi-projective 4-fold over $k$, let $s$ be a closed point of $X$, put $A = \mathcal{O}_{X, s}$, and let $v$ be a valuation of $K$ centered at $s$.

1. Assume $\mathrm{PLU}(A, v)$. Let $(X, I, s, f \colon Y \to X_s)$ be an input over $k$ with this $X$ and this $s$. Then there is an $\mathfrak{m}$-primary ideal $J$ of $A$ with these properties. The morphism $Y' = \operatorname{Bl}_{J\mathcal{O}_Y} Y \to Y$ is an admissible blowup, the local ring $\mathcal{O}_{Y', c_{Y'}(v)}$ is $S_J$, it is regular, and $IS_J$ is generated by one of $\varphi_1, \dots, \varphi_q$. So $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form. One ideal $J$ works for finitely many inputs at the same time.
2. Let $\mathcal{J}_s \subseteq \mathcal{O}_X$ be the ideal of the reduced closed point $s$. For each $\mathfrak{m}$-primary ideal $J$ of $A$, $(X, \mathcal{J}_s, s, \operatorname{Bl}_J X_s \to X_s)$ is an input (Remark 12.32.21, part 4). Assume that $v$ satisfies (C), and that $\mathrm{LU}^{\rm rel}(v, Y)$ holds for each of these inputs, in blowup form or not. Then $\mathrm{PLU}(A, v)$ holds.
3. Let $v$ satisfy (C). Then the following statements are equivalent.
   1. $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form for every input $Y$ with this $X$ and this $s$.
   2. $\mathrm{LU}^{\rm rel}(v, Y)$ holds for every input $Y$ with this $X$ and this $s$.
   3. $\mathrm{LU}^{\rm rel}(v, Y)$ holds for the inputs of part 2.
   4. $\mathrm{PLU}(A, v)$ holds.
   5. $\mathrm{PLU}(B)$ holds for $v$, for one affine open neighbourhood $\operatorname{Spec} B$ of $s$, or for each.

Part 1 needs no hypothesis on the rank of $v$ and no condition (C).

Status: proved here, given Lemma 12.7.6, Corollary 12.32.14, Lemma 12.38.7, Lemma 12.38.15, Lemma 14.13.5, Lemma 14.41.1, Lemma 14.42.3, [AM69, Proposition 7.14] and [Har, Chapter II, Exercise 4.9].

Lean: not in Lean.

*Proof.* 1. Since $X$ is integral and $I \ne 0$, the ideal $I_s$ is not zero. Choose $j_0$ such that $\varphi_{j_0} \ne 0$ and $v(\varphi_{j_0}) \le v(\varphi_j)$ for each $j$. Put
$$\mathcal{F} = \{c_1, \dots, c_r\} \cup \{\varphi_j/\varphi_{j_0} : 1 \le j \le q\}.$$
This is a finite subset of $\mathcal{O}_v$: the $c_i$ lie in $B_Y \subseteq R_0 \subseteq \mathcal{O}_v$, and $v(\varphi_j/\varphi_{j_0}) \ge 0$. By $\mathrm{PLU}(A, v)$ there is a punctual ideal $J$ of $A$ with $S_J$ regular and $\mathcal{F} \subseteq S_J$. Then $B_Y = A[c_1, \dots, c_r] \subseteq S_J$. An element of $B_Y$ outside the prime ideal of $y_0$ has value $0$, because $v$ is centered at $y_0$. So it is not in $\mathfrak{m}_v \cap S_J$, which is the maximal ideal of $S_J$, and it is a unit of $S_J$. Hence $R_0 \subseteq S_J$. Each $\varphi_j = \varphi_{j_0} \cdot (\varphi_j/\varphi_{j_0})$ lies in $\varphi_{j_0}S_J$, so $I_sS_J = \varphi_{j_0}S_J$. If $J = A$, then $S_J = A$, and $I_s = \varphi_{j_0}A$ is a nonzero principal ideal of the domain $A$. Then $I$ is invertible at $s$, which contradicts $s \in Z$. So $J$ is $\mathfrak{m}$-primary. By Lemma 12.38.7, $Y' \to Y$ is an admissible blowup and $\mathcal{O}_{Y', c_{Y'}(v)} = S_J$. This ring is regular, and the stalk of $I\mathcal{O}_{Y'}$ at $c_{Y'}(v)$ is $I_sS_J = \varphi_{j_0}S_J$. So $Y'$ is good at $c_{Y'}(v)$. For finitely many inputs, apply $\mathrm{PLU}(A, v)$ to the union of their sets $\mathcal{F}$.

2. Let $\mathcal{F} = \{z_1, \dots, z_r\} \subseteq \mathcal{O}_v$ be finite. Write $z_l = g_l/h$ with $g_l, h \in A$ and $h \ne 0$. After we multiply $h$ and each $g_l$ by $x_1$, we can assume $h \in \mathfrak{m}$. Then $v(g_l) \ge v(h) > 0$, so $g_l \in \mathfrak{m}$. By Lemma 12.38.15, part 3, there is an $N \ge 1$ with $v(x_i^N) > v(h)$ for $i = 1, \dots, 4$. The ideal $\mathfrak{m}^{4N}$ is generated by the monomials $x^\alpha$ with $|\alpha| = 4N$, and each of them has an exponent $\alpha_i \ge N$. So each element of $\mathfrak{m}^{4N}$ has value greater than $v(h)$. Put
$$J = (h, g_1, \dots, g_r) + \mathfrak{m}^{4N}.$$
Then $J$ is $\mathfrak{m}$-primary, $h$ is $v$-minimal in $J$, and $z_l = g_l/h \in C' = A[J/h]$. Let $Y = \operatorname{Bl}_J X_s$, an input of part 2. The center $y_0$ of $v$ on $Y$ lies in the chart $\operatorname{Spec} C'$, and $R_0 = S_J$ contains $\mathcal{F}$ (Lemma 14.13.5, parts 1 and 3). By hypothesis there is a coherent ideal $\mathcal{K} \subseteq \mathcal{O}_Y$ with $V(\mathcal{K}) \subseteq f^{-1}(s)$ such that $Y' = \operatorname{Bl}_{\mathcal{K}} Y$ is good at $c_{Y'}(v)$. Let $K' \subseteq C'$ be the ideal of $\mathcal{K}$ on $\operatorname{Spec} C'$. It is not zero, because $V(K') \subseteq V(\mathfrak{m}C') \ne \operatorname{Spec} C'$. Since $C'$ is Noetherian and $\mathfrak{m}C'$ lies in the radical of $K'$, there is an $M \ge 1$ with $\mathfrak{m}^MC' \subseteq K'$ [AM69, Proposition 7.14]. So $\mathfrak{m}^MS_J \subseteq K'S_J$. The local ring $T$ of $Y'$ at $c_{Y'}(v)$ is the local ring at the center of $v$ of $\operatorname{Bl}_{K'} \operatorname{Spec} C'$, that is, $T = \mathcal{O}(C', K', v)$. Now apply Lemma 14.41.1, part 2, to $C = A$, $\mathfrak{a} = \mathfrak{m}$, the punctual ideal $J$, $f = h$, $C' = A[J/h]$, $S = S_J$ and $I = K'$. It gives a punctual ideal $H'$ of $A$ with $T = \mathcal{O}(A, H', v) = S_{H'}$. The ring $T$ is regular, because $Y'$ is good at $c_{Y'}(v)$, and $T \supseteq R_0 \supseteq \mathcal{F}$. So $\mathrm{PLU}(A, v)$ holds.

Now assume only that there is a projective birational morphism $g \colon M \to Y$ with $M$ integral, $g$ an isomorphism over $Y^* = f^{-1}(X_s^*)$, and $M$ good at $c_M(v)$. The morphism $f \colon Y \to X_s$ is an isomorphism over $X_s^*$, because $J$ is $\mathfrak{m}$-primary. So $f \circ g \colon M \to X_s$ is projective (a composite of projective morphisms over the affine Noetherian scheme $X_s$ [Har, Chapter II, Exercise 4.9]), birational, and an isomorphism over $X_s^* = X_s \setminus \{s\}$. The scheme $X_s$ is regular, and $\{s\}$ has codimension $4$. So the proof of Lemma 12.7.6 applies to $X_s$ with $G = \{s\}$, with Corollary 12.32.14 in place of [Har, Chapter II, Theorem 7.17]. It gives $M \cong \operatorname{Bl}_{H'} X_s$ over $X_s$ for an ideal $H'$ of $A$ with $V(H') \subseteq \{s\}$, that is, for a punctual ideal $H'$. Hence the local ring $T$ of $M$ at $c_M(v)$ is $S_{H'}$ (Lemma 14.13.5, part 3, and $S_A = A$). It is regular, because $M$ is good at $c_M(v)$. It contains $R_0$, because $g$ maps $c_M(v)$ to $y_0$. So $T \supseteq \mathcal{F}$, and $\mathrm{PLU}(A, v)$ holds again. This argument does not show that $M$ is an admissible blowup of $Y$ (Remark 12.32.27). It does not need this.

3. Statement 1 implies statement 2, because an admissible blowup $\operatorname{Bl}_{\mathcal{K}} Y$ with $V(\mathcal{K}) \subseteq f^{-1}(s)$ is integral, projective and birational over $Y$, and an isomorphism over $Y^*$. Statement 2 implies statement 3. Statement 3 implies statement 4 by part 2. Statement 4 implies statement 1 by part 1. Statements 4 and 5 are equivalent by Lemma 14.42.3. $\square$

Lemma 14.41.1, part 2, does not use that $v$ has rank one (the remark after Theorem 14.41.2). Condition (C) enters part 2 only to find $N$. For the inputs of part 2 the blowup form is no restriction, because the base $X_s$ is regular and the repair is an isomorphism outside the closed point. Part 1 uses the input only through the finite set $\mathcal{F}$. This is why the input disappears in part 3. Remark 12.38.28, (M2), shows that under (C) the blowups of $\mathfrak{m}$-primary ideals reach each element of $\mathcal{O}_v$, and it says that in rank one the difficulty is to arrive exactly at a regular ring. Theorem 14.42.4 makes this precise: under (C), the pointwise step at $v$, in blowup form or in the projective form of Definition 12.38.1, is equivalent to $\mathrm{PLU}(A, v)$.

**Remark 14.42.5 (the valuations that fail (C)).** Let $v$ fail (C), and let $w$ and $\mathfrak{p}_w$ be as before Proposition 12.38.22. If $\operatorname{ht}\mathfrak{p}_w \ge 2$, then the rings $S_J$ with $J$ an $\mathfrak{m}$-primary ideal of $A$ never exhaust $\mathcal{O}_v$ (Proposition 12.38.22, part 4). So $\mathrm{PLU}(A, v)$ fails, and Theorem 14.42.4, part 1, does not apply. For these valuations a repair must use admissible ideals of $\mathcal{O}_Y$ that do not come from $A$. This is Problem 12.38.30, part 1, and this section says nothing new about it. If $\operatorname{ht}\mathfrak{p}_w = 1$, then $A_{\mathfrak{p}_w} = \mathcal{O}_w$ (Proposition 12.38.22, part 5), and Theorem 14.42.4, part 1, applies whenever $\mathrm{PLU}(A, v)$ holds. For these valuations part 2 holds, and the five statements of part 3 are equivalent, over every field (Corollary 12.57.3). So among the valuations that fail (C), the rings $S_J$ exhaust $\mathcal{O}_v$ if and only if $\operatorname{ht}\mathfrak{p}_w = 1$.

### Quadratic sequences and discrete valuations

**Corollary 14.42.6 (valuations of rank one with a reaching quadratic sequence).** Let $k$ be a field, let $X$, $s$ and $A$ be as in Theorem 14.42.4, and let $v$ be a valuation of $K$ of rank one centered at $s$. Let $(R_i)$ be the quadratic sequence of $A$ along $v$, and assume that it reaches $\mathcal{O}_v$. This holds if $\sum_i\delta_i = \infty$, in particular if $v$ is discrete (Lemma 14.40.1, parts 2 and 3).

1. For each $i$ there is a punctual ideal $J_i$ of $A$ with $R_i = S_{J_i}$, and $R_i$ is regular. $\mathrm{PLU}(A, v)$ holds.
2. Let $Y$ be an input with this $X$ and this $s$, and let $\mathcal{F}$ be the set in the proof of Theorem 14.42.4, part 1. If $\mathcal{F} \subseteq R_i$, then $J_i$ is $\mathfrak{m}$-primary, $Y' = \operatorname{Bl}_{J_i\mathcal{O}_Y} Y$ is an admissible blowup of $Y$, and $Y'$ is good at $c_{Y'}(v)$, with local ring $R_i$ there. Such an $i$ exists. So $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form.
3. Let $v$ be discrete. Write $c_l = f_l/g_0$ with $f_l, g_0 \in A$ and $g_0 \ne 0$, and let $j_0$ be as in the proof of Theorem 14.42.4, part 1. Then $\mathcal{F} \subseteq R_i$ for each $i \ge \max(v(g_0), v(\varphi_{j_0}))$.

Status: proved here, given Theorem 14.42.4, Lemma 14.42.3, Lemma 14.39.2 and Lemma 14.40.1. Part 1 is Corollary 14.39.7, part 1, for the model $B$ of Lemma 14.42.3.

Lean: not in Lean.

*Proof.* 1. Let $\operatorname{Spec} B$ be an affine open neighbourhood of $s$. By Lemma 14.42.3, $B$ is an affine model with $B_{\mathfrak{b}} = A$, which is regular, and $\mathfrak{b} \ne 0$. By Lemma 14.39.2, part 2, each $R_i$ is a punctual local ring of $B$, so $R_i = S_{J_i}$ for a punctual ideal $J_i$ of $A$ by Lemma 14.42.3. By Lemma 14.40.1, part 4, $R_i$ is regular. Let $\mathcal{F}' \subseteq \mathcal{O}_v$ be finite. Since $\bigcup_iR_i = \mathcal{O}_v$ and the $R_i$ increase, $\mathcal{F}' \subseteq R_i$ for some $i$. So $\mathrm{PLU}(A, v)$ holds.

2. This is the proof of Theorem 14.42.4, part 1, with $J = J_i$. An $i$ with $\mathcal{F} \subseteq R_i$ exists by part 1.

3. By Lemma 14.40.1, part 3, applied to $R = A$, we get $c_l = f_l/g_0 \in R_{v(g_0)}$ and $\varphi_j/\varphi_{j_0} \in R_{v(\varphi_{j_0})}$. The $R_i$ increase. $\square$

By Lemma 12.38.2 the pointwise step concerns the valuations centered at $s$ with $\kappa_v$ algebraic over $k$. A discrete valuation of this kind has rational rank $1$ and residue transcendence degree $0$. So it is not an Abhyankar valuation, and it is not divisorial. Section 12.38 does not treat it, and over an algebraically closed field it is in the class of Problem 12.38.30, part 2. Such valuations exist (Example 14.42.9). The valuation of Example 12.38.29 has rational rank $3$, so for it $\sum_i\delta_i$ converges on each regular model (Proposition 14.41.3), and Lemma 14.40.1, part 2, does not apply. We do not know whether the quadratic sequence of $A$ along it reaches $\mathcal{O}_v$, so we do not know whether Corollary 14.42.6 applies to it. Section 12.48 proves $\mathrm{PLU}(A, v)$ for this valuation by another route, through the quadratic sequence of a surface ring and a punctual toric chart (Corollary 12.48.7). So the pointwise step holds for it, and the question about the quadratic sequence of $A$ stays open (Problem 12.48.11, item 2). The hypothesis of Corollary 14.42.6 is not necessary for its conclusion. For the valuation of Corollary 12.51.12, of rank one with value group $\mathbb{Z}[1/p]$ and residue field $k$, the quadratic sequence of $A$ does not reach $\mathcal{O}_v$ (Proposition 12.51.11), and $\mathrm{PLU}(A, v)$ holds all the same (Corollary 12.51.12, part 6).

**Remark 14.42.7 (the closed points of Lemma 12.38.2, and kernel G).** Let $v$ be centered at $s$ with $\kappa_v$ algebraic over $k$. By Abhyankar's inequality, $\operatorname{rr}(v) \le 4$, and the rank of $v$ is at most $\operatorname{rr}(v)$. We sort these valuations.

1. *Abhyankar valuations.* Theorem 12.38.16 and Remark 12.38.20 give the pointwise step under (C) with $\kappa_v$ separable over $k$. In rank one there is a second proof through the punctual theory, if $k$ is perfect and algebraically closed in $K$: Theorem 14.39.9 shows that $v$ is punctually uniformized at each affine model, Theorem 14.39.6, part 3, gives $\mathrm{PLU}(B)$ for the model $B$ of Lemma 14.42.3, and Theorem 14.42.4, part 1, gives $\mathrm{LU}^{\rm rel}(v, Y)$. Both proofs rest on [KK05, Theorem 1.1]. Theorem 12.55.2 removes the hypotheses on $k$ and on $\kappa_v$ in rank one, from [Cut20], and Corollary 12.55.3 gives $\mathrm{PLU}(A, v)$ and the pointwise step for every Abhyankar valuation with (C), in every rank.
2. *Rank one, rational rank at most $3$.* Then $d = 0$, and the value group is $\mathbb{Z}$, or it has rational rank $1$ and is not finitely generated, or it has rational rank $2$ or $3$. The first case is Corollary 14.42.6. In the other cases the pointwise step is equivalent to $\mathrm{PLU}(A, v)$ (Theorem 14.42.4, part 3), and it is open in general. For rational rank $2$ or $3$ the sum $\sum_i\delta_i$ converges (Proposition 14.41.3), so Lemma 14.40.1, part 2, does not apply. If the quadratic sequence of $A$ reaches $\mathcal{O}_v$ with a convergent sum, as in Example 14.40.9 in dimension $2$, Corollary 14.42.6 still applies.
3. *Rank at least $2$, not Abhyankar.* Under (C), the pointwise step is again equivalent to $\mathrm{PLU}(A, v)$, and it is open. Sections 14.39 to 14.41 treat rank one only. Without (C), see Remark 14.42.5.

Now compare with kernel G. The statement $(\mathrm{Pt})$ of Corollary 14.38.7 is the reduction of the split step of kernel G. For a valuation of rank one, Theorem 14.39.6, part 3, shows that punctual uniformization at each affine model above a model $C_0$ is equivalent to $\mathrm{PLU}(C)$ at each affine model $C \supseteq C_0$, and part 4 relates this to $(\mathrm{Pt})$. Take $C_0 = B$ as in Lemma 14.42.3. Then these equivalent statements contain $\mathrm{PLU}(B)$, which is the pointwise step at $v$ by Lemma 14.42.3 and Theorem 14.42.4. So, for a valuation of rank one centered at a regular point, one statement serves both kernels: punctual local uniformization on the affine models above a regular model. The classes of valuations that matter have the same shape. For kernel G they are the valuations of reduced type: rank one, $d = 0$ and $1 \le r \le 3$, outside the complete case with $\kappa_\nu/k$ separable (Section 14.39). For kernel P over an algebraically closed field they are the valuations of item 2 and item 3. In rank one, for the discrete valuations, $(\mathrm{Pt})$ holds at each affine model (Corollary 14.40.6, part 2), and the pointwise step holds (Corollary 14.42.6). For a value group that is not discrete both are open in general. So a proof of punctual local uniformization above a regular model, for one of these valuations, would serve both kernels at the same time.

Status: a comparison. The second proof in item 1 is proved here, given Theorem 14.39.9, Theorem 14.39.6 and Theorem 14.42.4. It is not new as a result, because Corollary 12.38.17 and Remark 12.38.20 contain it.

Lean: not in Lean.

**Remark 14.42.8 (the patching step).** Theorem 14.42.4 and Corollary 14.42.6 are pointwise statements, one valuation at a time. The ideal $J$ of Theorem 14.42.4, part 1, depends on $v$. For two ideals $J$ and $J'$, the blowup of $JJ'\mathcal{O}_Y$ dominates both blowups, and its local ring at the center of $v$ is $S_{JJ'}$, which contains $S_J$ (Lemma 14.13.5, part 4). A local ring that contains a regular local ring $S_J$ and is dominated by $v$ need not be regular: take $J = A$. So the join of two local repairs need not be good at either center (Remark 12.38.3, item 4). To make one model good at all the centers of Lemma 12.38.2 is the patching step, Problem 12.38.30, part 3. This section proves nothing about it.

Status: a description of what is missing.

Lean: not in Lean.

### Examples

**Example 14.42.9 (arc valuations at the origin of $\mathbb{A}^4$).** Let $k$ be a countable field, for example the algebraic closure of $\mathbb{F}_p$. Let $X = \mathbb{A}^4_k$, let $s$ be the origin, and let $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. The field $k(t)$ is countable, so the algebraic closure of each countable subfield of $k((t))$ inside $k((t))$ is countable, while $tk[[t]]$ is not countable. So we can choose $\varphi_2, \varphi_3, \varphi_4 \in tk[[t]]$ such that $t, \varphi_2, \varphi_3, \varphi_4$ are algebraically independent over $k$. Then the $k$-algebra map $k[x_1, \dots, x_4] \to k[[t]]$ with $x_1 \mapsto t$ and $x_j \mapsto \varphi_j$ is injective, and it extends to a field embedding $K \to k((t))$. Let $v$ be the order in $t$, restricted to $K$. Then $v(x_1) = 1$, so $v(K^\times) = \mathbb{Z}$. The residue field of $v$ embeds in $k$, so $\kappa_v = k$. Each $x_i$ maps into $tk[[t]]$, so $v$ is centered at $s$. So $v$ is discrete, it is not an Abhyankar valuation, and it is one of the valuations of Lemma 12.38.2. For $k$ algebraically closed, it is in the class of Problem 12.38.30, part 2.

The quadratic sequence is explicit. Let $a_{j, n} \in k$ be the coefficient of $t^n$ in $\varphi_j$, put $P_{j, i}(T) = \sum_{n=1}^ia_{j, n}T^n$, and put
$$y^{(i)}_j = \frac{x_j - P_{j, i}(x_1)}{x_1^i}\qquad (j = 2, 3, 4,\ i \ge 0).$$
Let $D_i = k[x_1, y^{(i)}_2, y^{(i)}_3, y^{(i)}_4]$. Since $x_j = P_{j, i}(x_1) + x_1^iy^{(i)}_j$, the ring $D_i$ contains $k[x_1, \dots, x_4]$, so it is a polynomial ring in four variables with fraction field $K$. Also $v(y^{(i)}_j) = v_t(\varphi_j - P_{j, i}(t)) - i \ge 1$. So the center of $v$ on $D_i$ is $\mathfrak{n}_i = (x_1, y^{(i)}_2, y^{(i)}_3, y^{(i)}_4)$, and $(D_i)_{\mathfrak{n}_i}$ is regular of dimension $4$. We claim that $R_i = (D_i)_{\mathfrak{n}_i}$, and that $R_i = S_{J_i}$ for
$$J_i = \big(x_1^i,\ x_2 - P_{2, i}(x_1),\ x_3 - P_{3, i}(x_1),\ x_4 - P_{4, i}(x_1)\big)\qquad (i \ge 1).$$
For the second claim: $v(x_1^i) = i$ and $v(x_j - P_{j, i}(x_1)) \ge i + 1$, so $x_1^i$ is $v$-minimal in $J_i$, and $A[J_i/x_1^i] = A[y^{(i)}_2, y^{(i)}_3, y^{(i)}_4]$. This ring contains $D_i$. It lies in $(D_i)_{\mathfrak{n}_i}$, because an element of $k[x_1, \dots, x_4]$ outside $(x_1, \dots, x_4)$ has value $0$, so it lies outside $\mathfrak{n}_i$. The intermediate ring lemma (Lemma 14.13.5, part 2) gives $S_{J_i} = (D_i)_{\mathfrak{n}_i}$. For the first claim we use induction on $i$, and $i = 0$ is clear. The maximal ideal of $(D_i)_{\mathfrak{n}_i}$ is generated by $x_1$ and the $y^{(i)}_j$, and $x_1$ has the least value among them. Since $y^{(i)}_j/x_1 = y^{(i+1)}_j + a_{j, i+1}$, the chart is $(D_i)_{\mathfrak{n}_i}[y^{(i+1)}_2, y^{(i+1)}_3, y^{(i+1)}_4]$. It contains $D_{i+1}$ and lies in $(D_{i+1})_{\mathfrak{n}_{i+1}}$, because $D_i \subseteq D_{i+1}$ and $\mathfrak{n}_{i+1} \cap D_i = \mathfrak{n}_i$. The intermediate ring lemma gives $R_{i+1} = (D_{i+1})_{\mathfrak{n}_{i+1}}$. Note that $J_1 = \mathfrak{m}$, and that each $J_i$ is $\mathfrak{m}$-primary, because $x_1 \in \sqrt{J_i}$ and then $x_j \in \sqrt{J_i}$ for $j = 2, 3, 4$.

So, for each input $Y$ at the origin, Corollary 14.42.6 gives the repair $\operatorname{Bl}_{J_i\mathcal{O}_Y} Y$ at $v$, with the complete intersection ideal $J_i$ and $i = \max(v(g_0), v(\varphi_{j_0}))$.

**Example 14.42.10 (the level of Corollary 14.42.6 can be attained).** Keep Example 14.42.9, and assume that $a_{j, 1} = 0$ for $j = 2, 3, 4$, that is, $v(x_j) \ge 2$. Let $I \subseteq \mathcal{O}_X$ be the ideal generated by $x_1^2, x_2, x_3, x_4$. Its non-invertible locus is $\{s\}$, and $Y = X_s$ with $f$ the identity is an input. Here $B_Y = A$, so $r = 0$ and we take $g_0 = 1$. The generator of least value is $\varphi_{j_0} = x_1^2$, with $v(x_1^2) = 2$. So Corollary 14.42.6, part 3, gives the level $i = 2$. Indeed $x_j = a_{j, 2}x_1^2 + x_1^2y^{(2)}_j$, so $IR_2 = x_1^2R_2$, and $\operatorname{Bl}_{J_2} X_s$ is good at the center of $v$. The level $1$ is not enough. We have $y^{(1)}_j = x_j/x_1$, so $IR_1 = x_1(x_1, y^{(1)}_2, y^{(1)}_3, y^{(1)}_4)R_1 = x_1\mathfrak{m}_{R_1}$. Since $x_1$ is not a zero divisor, $x_1\mathfrak{m}_{R_1} \cong \mathfrak{m}_{R_1}$ as $R_1$-modules, and $\mathfrak{m}_{R_1}$ needs four generators. So $IR_1$ is not principal, and $R_0 = A$ is not good either.

### What stays open

1. $\mathrm{PLU}(A, v)$ for the valuations of rank one centered at $s$ with $\kappa_v$ algebraic over $k$ and a value group that is not discrete: rational rank $1$ with a value group that is not finitely generated, and rational rank $2$ or $3$. By Theorem 14.42.4, part 3, this is the pointwise step for them. Theorem 14.41.2 and Proposition 14.41.6 give two sufficient conditions. Section 12.48 proves $\mathrm{PLU}(A, v)$ for the product valuations whose factor has a reaching quadratic sequence, in particular for the valuation of Example 12.38.29 (Theorem 12.48.6 and Corollary 12.48.7). The valuations of rational rank $1$, and those of rational rank $2$ or $3$ that are not product valuations, stay open (Problem 12.48.11).
2. $\mathrm{PLU}(A, v)$ for the valuations of rank at least $2$ that satisfy (C) and are not Abhyankar valuations.
3. The pointwise step for the Abhyankar valuations that fail (C) with $\dim R_w \ge 2$. There $\mathrm{PLU}(A, v)$ fails (Remark 14.42.5), so a repair must use ideals that do not come from $A$ (Problem 12.38.30, part 1).
4. The patching step (Problem 12.38.30, part 3, and Remark 14.42.8).
5. $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ (Volume 10, Problem 8.11.10) and the kernel K6 over each field.
6. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for any field $k$ of characteristic $p$, and $\mathrm{P}(p)$.

### Exercises

1. Show that an ideal $J$ of $A$ is punctual if and only if $J = A$ or $J$ is $\mathfrak{m}$-primary, and that $S_A = A$.
2. In Example 14.42.9, let $I = \mathcal{J}_s$ be the ideal of the origin, and let $Y = \operatorname{Bl}_{(x_1^2, x_2^2, x_3^2, x_4^2)} X_s$. Show that $Y$ is an input, that the chart of $x_1^2$ contains the center of $v$, and that Corollary 14.42.6, part 3, gives the level $2$. Then show that the level $1$ is already enough. (Hint: $x_j^2/x_1^2 = (y^{(1)}_j + a_{j, 1})^2$.)
3. Let $v$ be the order valuation of $A$, given by $v(g) = \max\{n : g \in \mathfrak{m}^n\}$. Show that $R_1 = \mathcal{O}_v$ and that $R_i = R_1$ for $i \ge 1$. Check Corollary 14.42.6 directly for this $v$, and explain why Lemma 12.38.2 does not need it.
4. Let $v$ be the monomial valuation of $A$ with values $v(x_1) = (0, 1)$ and $v(x_2) = v(x_3) = v(x_4) = (1, 0)$ in $\mathbb{Z}^2$ with the lexicographic order. Show that $v$ fails (C), that $\mathfrak{p}_w = (x_2, x_3, x_4)$, and that $x_2/x_3 \in \mathcal{O}_v$ does not lie in $A_{\mathfrak{p}_w}$. Deduce directly that $\mathrm{PLU}(A, v)$ fails.
5. In the proof of Theorem 14.42.4, part 2, explain why we cannot take $J = (h, g_1, \dots, g_r)$ without the term $\mathfrak{m}^{4N}$. (Hint: the ideal must be $\mathfrak{m}$-primary, so that $\operatorname{Bl}_J X_s$ is an input.)

### What this section does not prove

- It does not prove $\mathrm{P}(p)$, and it proves no part of $\mathrm{P}(p)$ beyond the pointwise statements of Theorem 14.42.4 and Corollary 14.42.6.
- It does not prove $\mathrm{RelPrinc}_{4, \rm closed}(k)$ or $\mathrm{RelRes}_{4, \rm closed}(K)$ for any field of characteristic $p$, and it does not prove Target T8.
- It does not prove the pointwise step for all the valuations of rank one whose value group is not discrete, for the valuations of rank at least $2$ that are not Abhyankar valuations, or for the Abhyankar valuations that fail (C) with $\dim R_w \ge 2$.
- It does not prove the patching step, and it states no relative form of Theorem 12.19.11.
- It does not prove the converse of Theorem 14.42.4, part 1, without (C).
- It does not prove $\mathrm{SA}^{\mathrm{surf, fib}}_4$, the kernel K6, the kernel K4, kernel G, kernel K3, Target T0 or $\mathrm{Res}(p, 4)$.
- Remark 14.42.1 is a summary. It does not change the status of any result that it lists.
- Nothing in this section is in Lean.

### Status

- Remark 14.42.1: a summary of results proved elsewhere, with their status there.
- Definition 14.42.2: definition.
- Lemma 14.42.3: proved here, given Lemma 14.21.4 and [AM69, Proposition 3.11].
- Theorem 14.42.4: proved here, given Lemma 12.7.6, Corollary 12.32.14, Lemmas 12.38.7, 12.38.15, 14.13.5, 14.41.1 and 14.42.3, [AM69, Proposition 7.14] and [Har, Chapter II, Exercise 4.9].
- Remark 14.42.5: a consequence of Proposition 12.38.22 and of Corollary 12.57.3.
- Corollary 14.42.6: proved here, given Theorem 14.42.4, Lemma 14.42.3, Lemma 14.39.2 and Lemma 14.40.1. Lemma 14.40.1, part 3, is the argument of [HLOST, Corollary 3.9].
- Remark 14.42.7: a comparison. Its item 1 gives a second proof of a case of Corollary 12.38.17, given [KK05, Theorem 1.1] through Theorem 14.39.9.
- Remark 14.42.8: a description of what is missing.
- Examples 14.42.9 and 14.42.10: computed here.
- The row P of the ledger stays open for each prime $p$. Problem 12.38.30 stays open: Corollary 14.42.6 proves the case of its part 2 in which $v$ has rank one and the quadratic sequence of $A$ reaches $\mathcal{O}_v$, in particular each discrete valuation, over every field. Corollary 12.48.7 proves part 2 for the valuation of Example 12.38.29. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Theorem 14.42.4 joins the relative setting of Section 12.38 to the punctual theory of Sections 14.38 to 14.41. Its proof uses the chart lemma 12.38.7, the composition of punctual blow-ups and, for the projective form, the argument of Lemma 12.7.6. Corollary 14.42.6 then follows from the classical fact that a quadratic sequence along a discrete valuation of rank one reaches the valuation ring, in the form of Lemma 14.40.1. We know no source that states the relative form.

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Proposition 3.11 (every ideal of a ring of fractions is extended), in Lemma 14.42.3, and Proposition 7.14 (in a Noetherian ring an ideal contains a power of its radical), in Theorem 14.42.4.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Chapter II, Exercise 4.9 (a composite of projective morphisms is projective), in Theorem 14.42.4, part 2.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Cited for Theorem 1.1, through Theorem 12.38.4 and Theorem 14.39.9, in Remark 14.42.7.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), no. 4, 859 to 891, doi 10.1307/mmj/20205888, arXiv:2003.06374. Cited through Theorem 12.55.2 and Corollary 12.55.3, in Remark 14.42.7, item 1.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Cited through Volume 10, Corollary 8.10.9, in Remark 14.42.1.
- [HLOST] W. Heinzer, K. A. Loper, B. Olberding, H. Schoutens and M. Toeniskoetter, Ideal theory of infinite directed unions of local quadratic transforms, J. Algebra 474 (2017), 213-239, arXiv 1505.06445. Cited for Corollary 3.9, through Lemma 14.40.1. It is not in the map of the project.
