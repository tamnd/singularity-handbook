---
title: The one blowup theorem and the proof of Theorem 8.5.1
nodes: [SG0V10120A, SG0V10120B, SG0V100802, SG0V10120C]
sources: [Mat86]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The one blowup theorem and the proof of Theorem 8.5.1

This section assembles Sections 12.1 and 12.2 into the one blowup theorem under global property (R) of the trivial frames. It adds monomial principalization of a given ideal, which costs one application of the step of Chapter 9, and it proves Theorem 8.5.1 from Theorem 11.2.4. It also makes precise the claim of Remark 8.2.3 that no gluing of local resolutions is used. The section ends with the cusp in the plane, where the ideal of the one blowup can be written down by hand.

We keep the notation of the previous sections: $(X, B)$ is a pair over $k$, $\nu \colon \tilde X \to X$ the normalization, $\pi = \mathcal I_B\mathcal O_{\tilde X}$, $X_1 = \operatorname{Bl}^\nu_\pi\tilde X$, and for an admissible ideal $I$ on $X_1$ we write $X_{1,I} = \operatorname{Bl}^\nu_I X_1$. Recall from Chapter 9 that control is defined for boundary pairs $(Y, \pi)$ whose boundary ideal is invertible, that an ideal $J$ on such a pair is *admissible* if $\pi \subseteq \sqrt J$, and that for admissible $I$ and $J$ the step $\mathrm{step}(I, J)$ of Proposition 9.3.5 is an admissible ideal which is a log refinement of $I$ (Definition 9.3.2).

### The theorem

**Theorem 12.3.1 (one blowup from global property (R)).** Let $k$ be an F-finite field and $(X, B)$ a pair over $k$, and assume that every trivial frame of $(X, B)$ (Definition 12.1.1) has global property (R). Then for every coherent ideal $\mathcal J \subseteq \mathcal O_X$ with $V(\mathcal J) \subseteq B$ there is a coherent ideal $\mathfrak a \subseteq \mathcal O_X$ with $V(\mathfrak a) = B$ such that, with $\sigma \colon W = \operatorname{Bl}_{\mathfrak a} X \to X$:

1. $W$ is regular and $D = \sigma^{-1}(B)$, with its reduced structure, is an snc divisor, so that $\mathfrak a$ is a strong resolution of $(X, B)$ by one blowup;
2. $\mathcal J\mathcal O_W$ is invertible and is generated at every point of $W$ by a monomial in local equations of the components of $D$ through that point;
3. $\sigma$ factors as $W \to X_{1,I} \to X_1 \to \tilde X \to X$ for a stable ideal $I$ of the trivial frames, where $W \to X_{1,I}$ is a composite of two normalized blowups, each along an ideal generated near every point by boundary sections.

Node: SG0V10120A · Lean: `Singularity.HasGlobalRTrivialFrames.oneBlowupMonomial`

Lean: with the hypothesis of the book, `Singularity.HasGlobalRTrivialFrames`, and the three named inputs bundled as `Singularity.OneBlowup.OneBlowupInputs`, as hypotheses: the cited results `Singularity.KatoChartNear` (A.3.2), `Singularity.KatoLogRefinement` (Proposition 9.1.2(c), A.3.3) and `Singularity.ToricResolutionOfLogRegular` (Theorem 12.1.3). Step 2 of the proof of Theorem 9.1.4, A.1.16 and Lemma 9.1.8 left the bundle when Lean proved them, Lemma 9.1.8 in characteristic $p$. Part (3) is the factorization `Singularity.IsStableFactorization` on the piece of $W$ over each component of $\tilde X$. Over one field in dimension at most $n$ the theorem without part (3) is `Singularity.GlobalRTrivialInDim.oneBlowupMonomialInDim`, and over every F-finite field `Singularity.OneBlowup.strongResolutionOfGlobalR_of_inputs`.

*Idea of the proof.* Global property (R), applied to the pullback $J$ of $\mathcal J$, gives a model on which $J$ is controlled everywhere. The step of Chapter 9 makes $J$ principal while keeping the model log regular, the toric step makes the model regular, and Section 12.2 descends the result to $X$. That the generator of $J$ is a monomial is unique factorization in a regular local ring.

*Proof.* Let $X_{1,1}, \dots, X_{1,m}$ be the connected components of $X_1$ and $A_1, \dots, A_m$ the trivial frames.

Step 1 (the ideal on the model is stable). Let $J = \mathcal J\mathcal O_{X_1}$. Since $V(\mathcal J) \subseteq B = V(\mathcal I_B)$, we have $\mathcal I_B \subseteq \sqrt{\mathcal J}$, and since $X$ is quasi-compact and $\mathcal I_B$ is coherent, $\mathcal I_B^M \subseteq \mathcal J$ for some $M \ge 1$. Pulling back, $\pi^M \subseteq J$ on $X_1$. So $\pi \subseteq \sqrt J$, and the restriction of $J$ to each $X_{1,i}$ is a stable ideal of $A_i$: for the trivial torus and the trivial chain, stable means admissible (Section 12.1).

Step 2 (a model that controls $J$). By the absolute form of global property (R) (the Remark after Definition 11.1.9 and Corollary 11.1.12), applied to each $A_i$ and the restriction of $J$, there is a stable ideal $I_i$ of $A_i$ with $I_i \rhd_w J$ for every $w \in \mathcal L(A_i)$. Let $I$ be the ideal on $X_1$ equal to $I_i$ on $X_{1,i}$. By Proposition 9.2.5(5), $I \rhd_w \mathcal O$ for every link point $w$, and the argument of Proposition 12.1.2, Steps 2 and 3, shows that $X_{1,I}$ is log regular for $\pi$ at every point of $V(\pi\mathcal O_{X_{1,I}})$ and regular at every other point.

Step 3 (the step makes $J$ principal). Let $I_1 = \mathrm{step}(I, J)$, formed on each component. By Lemma 12.3.2 below, whose proof uses only Chapter 9, Lemma 8.2.4 and Lemma 12.2.2, the ideal $J\mathcal O_{X_{1,I_1}}$ is invertible and generated near every point by a boundary section. Since $I_1$ is a log refinement of $I$ and every point of $X_{1,I}$ is log regular for $\pi$ (off $V(\pi)$ with the chart $Q = 0$), the morphism $X_{1,I_1} \to X_{1,I}$ is, everywhere, the normalized blowup of an ideal generated near every point by boundary sections. By Proposition 9.1.2(c), $X_{1,I_1}$ is log regular for $\pi$ at every point of $V(\pi)$. Off $V(\pi)$ the boundary sections are units, so the morphism is an isomorphism there, and $X_{1,I_1}$ is regular off $V(\pi)$.

Step 4 (the toric step). Apply Theorem 12.1.3 to $Y = X_{1,I_1}$, whose connected components are normal and connected, hence integral. It gives an ideal $I'$ on $Y$, generated near every point by boundary sections, such that $Y' = \operatorname{Bl}^\nu_{I'} Y$ is regular and $V(\pi\mathcal O_{Y'})_{\mathrm{red}}$ is an snc divisor. The ideal $J\mathcal O_{Y'}$ is invertible, as the pullback of an invertible ideal along a morphism that is dominant on each integral component.

Step 5 (one normalized blowup of $\tilde X$). The ideal $I_1$ is admissible on $X_1$, so $X_{1,I_1} = \operatorname{Bl}^\nu_{I_1}X_1$, and we have the chain
$$\tilde X \longleftarrow X_1 = \operatorname{Bl}^\nu_\pi\tilde X \longleftarrow X_{1,I_1} = \operatorname{Bl}^\nu_{I_1}X_1 \longleftarrow Y' = \operatorname{Bl}^\nu_{I'}X_{1,I_1}.$$
This is the chain of Proposition 12.1.4, Step 2, with $I_1$ in place of $I$, and the same two applications of Proposition 6.2.10 give a coherent ideal $J'$ on $\tilde X$ with $V(J') \subseteq V(\pi)$ and $\operatorname{Bl}^\nu_{J'}\tilde X = Y'$ over $\tilde X$. The morphism $Y' \to \tilde X$ factors through $X_1$.

Node: SG0V10120C · Lean: none

Lean: Steps 1 to 5 are not stated as one result. On each component of $\tilde X$ they are proved, with the chain of Step 5 through $X_1$, the normalized blowup along an admissible ideal $I$ that controls $J$ at every link point, and two normalized blowups along ideals generated by boundary sections, as `Singularity.TrivialFramesHaveGlobalR.exists_isBlowup_of_isIntegral` and `Singularity.HasGlobalRTrivialFrames.exists_isBlowup_component`, with the chain recorded as `Singularity.IsStableFactorization`, from the named inputs of `Singularity.OneBlowup.OneBlowupInputs`, among them the cited result `Singularity.KatoLogRefinement` (Proposition 9.1.2(c), A.3.3), which Lean does not prove. Inside Theorem 12.3.1 the components are glued by `Singularity.exists_isBlowup_sigma`. The parts used include the first normalized blowup $X_1$, `Singularity.exists_normalizedBlowup_model`, the step of Step 3 over the normalized blowup along $I$, `Singularity.exists_step_of_isNormalizedBlowup`, Steps 2 to 4, `Singularity.exists_regular_model`, and Step 5, `Singularity.IsNormalizedBlowup.exists_oneNormalizedBlowup`.

Step 6 (descent). Proposition 12.2.6 applies to $J'$: it gives a coherent ideal $\mathfrak a \subseteq \mathcal O_X$ with $V(\mathfrak a) = B$ and $\operatorname{Bl}_{\mathfrak a} X \cong Y'$ over $X$. Put $W = Y'$. Then $W$ is regular, and $D = \sigma^{-1}(B) = V(\pi\mathcal O_W)_{\mathrm{red}}$ is an snc divisor. This proves (1).

Step 7 (the monomial). The morphism $\sigma$ factors through $X_1$, so $\mathcal J\mathcal O_W = J\mathcal O_{Y'}$, which is invertible by Step 4. Its zero set is contained in $\sigma^{-1}(V(\mathcal J)) \subseteq \sigma^{-1}(B) = D$. At a point of $W$ off $D$ the ideal is the unit ideal, the monomial with all exponents $0$. At a point $x \in D$, the divisor $D$ is snc, and Lemma 12.3.3 writes a generator of $(\mathcal J\mathcal O_W)_x$ as a monomial in the local equations of the components of $D$ through $x$. This proves (2).

Step 8 (the factorization). By construction $W = Y' \to X_{1,I_1} \to X_{1,I} \to X_1 \to \tilde X \to X$, where $W \to X_{1,I_1}$ is the normalized blowup of $I'$ and $X_{1,I_1} \to X_{1,I}$ the normalized blowup of Step 3; both ideals are generated near every point by boundary sections. This proves (3). $\square$

The hypotheses enter as follows. Global property (R) is used in Step 2, and only there. The condition $V(\mathcal J) \subseteq B$ is used in Step 1, to make $J$ stable, and in Step 7, to place the zero set of $\mathcal J\mathcal O_W$ inside $D$. The field enters only through the objects of Chapters 9 to 11 that Steps 2 and 3 use: the link frames, global property (R) and the step are defined with log Taylor maps, which Chapter 9 constructs over F-finite fields from $p$-bases. Steps 4 to 7 hold over any field: the toric step makes no assumption on the field, and Section 12.2 needs only finiteness of normalization. In particular perfectness of $k$ is used nowhere in this chapter.

For $\mathcal J = \mathcal O$ the step is not needed: $J = \mathcal O$ is principal, one may take $I_1 = I$ in Step 3, and the proof reduces to Proposition 12.1.4 followed by Proposition 12.2.6. This case is the one blowup theorem itself. The general case adds monomial principalization of $\mathcal J$ by the same blowup.

Theorem 12.3.1 says nothing about embedded resolution. If $X$ is embedded in a regular scheme $M$, the blowup $W \to X$ is not induced by a blowup of $M$ after which the strict transform of $X$ is regular and meets the exceptional divisor with normal crossings; Remark 8.1.9 explains why the one blowup form does not give this by a short argument.

### Principalization and monomial generators

The next lemma is Step 3 of the proof above, stated for a single boundary pair. We isolate it because principalization of an ideal that is already controlled everywhere is used again in Chapter 22.

**Lemma 12.3.2 (control everywhere gives principalization).** Let $(Y, \pi)$ be a boundary pair whose boundary ideal $\pi$ is invertible, and let $I$, $J$ be admissible ideals with $I \rhd_w J$ for every $w \in \mathcal L(Y, \pi)$. Let $I_1 = \mathrm{step}(I, J)$. Then $J\mathcal O_{Y_{I_1}}$ is invertible, and near every point of $Y_{I_1}$ it is generated by a boundary section.

Node: SG0V10120B · Lean: `Singularity.IsBoundaryPair.exists_step_principalization`

Lean: `Singularity.IsBoundaryPair.exists_step_principalization`, from the cited results `Singularity.KatoChartNear` (A.3.2) and `Singularity.KatoLogRefinement` (Proposition 9.1.2(c), A.3.3); the general forms with the properties of the blowup as hypotheses are `Singularity.OneBlowup.exists_boundarySection_of_controls_everywhere` and `Singularity.OneBlowup.principal_of_controls_everywhere`.

*Proof.* Let $y$ be a point of $Y_{I_1}$ and $R' = \mathcal O_{Y_{I_1}, y}$, a normal local domain.

Suppose first that $y \notin V(\pi\mathcal O_{Y_{I_1}})$. Since $J$ is admissible, $V(J) \subseteq V(\pi)$, so $JR' = R'$, which is generated by the boundary section $1$.

Suppose next that $y \in V(\pi\mathcal O_{Y_{I_1}})$. The ideal $I_1$ is admissible, hence nonzero with $V(I_1) \subseteq V(\pi)$. By Lemma 12.2.2, $Y_{I_1} = \operatorname{Bl}_{\overline{I_1^d}}Y$ for $d$ large, an honest blowup of a nonzero ideal with zero set $V(I_1) \subseteq V(\pi)$. By Lemma 8.2.4(3), $y$ is the centre on $Y_{I_1}$ of a point $w \in \mathcal L(Y, \pi)$. By hypothesis $I \rhd_w J$. The "only if" direction of Proposition 9.3.5(3) says that the centre of $w$ on $Y_I$ is log regular and that $J$ is principal at the centre of $w$ on $Y_{I_1}$, which is $R'$: $JR' = (g)$. As $J$ is admissible it is nonzero, so $g \ne 0$, and $g$ is a nonzerodivisor of the domain $R'$. Since $I_1$ is a log refinement of $I$, $R'$ is log regular for $\pi$ (Proposition 9.1.2(c)). Finally $V(g) = V(JR') \subseteq V(\pi R')$, so by Lemma 9.1.8, $g = u\,e^a$ with $u$ a unit and $a$ in the chart monoid of $R'$: a boundary section. So $J\mathcal O_{Y_{I_1}}$ is locally generated by one nonzerodivisor, that is, invertible. $\square$

On a regular model with snc boundary, the boundary sections are the monomials in the local equations of the boundary components, and an ideal supported on the boundary that is invertible is generated by such a monomial. This is Lemma 8.1.2(2), which we recall with its proof.

**Lemma 12.3.3 (monomial generator).** Let $W$ be a regular scheme of finite type over a field, $x \in W$, and $D \subseteq W$ a closed subset with $\mathcal I_{D,x} = (z_1 \cdots z_r)$ for part $z_1, \dots, z_r$ of a regular system of parameters $z_1, \dots, z_d$ of $\mathcal O_{W,x}$. Let $\mathfrak g$ be a coherent ideal that is invertible at $x$ and satisfies $V(\mathfrak g) \subseteq D$ near $x$. Then $\mathfrak g_x = (z_1^{e_1} \cdots z_r^{e_r})$ for unique integers $e_1, \dots, e_r \ge 0$.

Node: SG0V100802 · Lean: `Singularity.existsUnique_span_prod_pow_of_isSncAt`

Lean: the lemma is `Singularity.existsUnique_span_prod_pow_of_isSncAt`, on a locally Noetherian $W$, with the uniqueness of the $e_i$ from `Singularity.IsRegularSystemOfParameters.eq_of_span_prod_pow_eq`. The existence of $e_1, \dots, e_r$, for $\mathcal O_{W,x}$ regular local and $\mathfrak g_x$ generated by a nonzerodivisor, is also `Singularity.OneBlowup.isMonomialIn_of_le_radical`, and in a factorial domain, for a finite set of primes in place of the $z_i$, it is `Singularity.OneBlowup.exists_span_eq_prod_pow`.

*Proof.* The local ring $R = \mathcal O_{W,x}$ is regular, hence factorial by the theorem of Auslander and Buchsbaum [Mat86, Theorem 20.3]. Each $z_i$ is a prime element, because $R/(z_i)$ is a regular local ring, hence a domain. Let $g$ generate $\mathfrak g_x$, and write $g = u\prod_l q_l^{f_l}$ with $u$ a unit and the $q_l$ pairwise non-associate primes. For each $l$, the hypothesis $V(\mathfrak g) \subseteq D$ near $x$ gives $V(q_l) \subseteq V(g) \subseteq V(z_1 \cdots z_r)$ in $\operatorname{Spec} R$, so $z_1 \cdots z_r \in \sqrt{(q_l)} = (q_l)$, and the prime $q_l$ divides some $z_i$. As $z_i$ is prime and $q_l$ is not a unit, $q_l$ and $z_i$ are associate. Collecting factors, $g$ is a unit times $z_1^{e_1} \cdots z_r^{e_r}$. The $z_i$ are pairwise non-associate primes, since $z_1, \dots, z_r$ are part of a regular system of parameters, so by unique factorization $e_i$ is the exponent of $z_i$ in $g$, which does not depend on the choice of generator. $\square$

### The proof of Theorem 8.5.1

Recall Theorem 8.5.1: let $k$ be an F-finite field of characteristic $p$ and $n \ge 0$, assume [Statement $\mathrm P_n(k)$]{.unproved latex-cmd="hbwarn"} (Section 11.2), and assume that every link frame $A$ over $k$ with $n(A) \le n$ has property (R) at every valuative point of $\mathcal L(A)$. Then $\mathrm{OB}_n(k)$ holds. In addition, for every pair $(X, B)$ over $k$ with $\dim X \le n$ and every coherent ideal $\mathcal J$ (there called $I$) with $V(\mathcal J) \subseteq B$, the strong resolution can be chosen so that $\mathcal J\mathcal O_W$ is invertible and generated at every point by a monomial in local equations of the components of the preimage of $B$.

*Proof of Theorem 8.5.1.* Let $(X, B)$ be a pair over $k$ with $\dim X \le n$, and let $\mathcal J$ be a coherent ideal with $V(\mathcal J) \subseteq B$; for the first assertion take $\mathcal J = \mathcal O_X$.

Step 1 (the trivial frames are in range). Proposition 8.2.2 gives $\tilde X$, $\pi$ and $X_1$, and by its item 4 every connected component $X_{1,i}$ of $X_1$ has $\dim X_{1,i} \le \dim X$. Each trivial frame $A_i$ of $(X, B)$ has $n(A_i) = \dim X_{1,i}$ (Definition 12.1.1 and Exercise 12.6.1), so $n(A_i) \le n$.

Step 2 (global property (R)). The hypotheses of Theorem 8.5.1, Statement $\mathrm P_n(k)$ and property (R) at every valuative point, are those of Theorem 11.2.4 for this $n$. So every link frame $A$ over $k$ with $n(A) \le n$ has global property (R), and in particular each $A_i$ has it.

Step 3 (one blowup). Theorem 12.3.1 gives a coherent ideal $\mathfrak a$ with $V(\mathfrak a) = B$ which is a strong resolution of $(X, B)$ by one blowup, with $\mathcal J\mathcal O_W$ invertible and monomial along the preimage of $B$. With $\mathcal J = \mathcal O_X$ this is $\mathrm{OB}_n(k)$, and the general case is the second assertion. $\square$

The second assertion also follows from the first by Corollary 8.1.7, as Section 8.5 notes; Theorem 12.3.1 gives it directly. The hypothesis on all frames with $n(A) \le n$, and not only on the trivial frames, is used inside Theorem 11.2.4: its triple induction passes through round frames and closure frames, which have a nontrivial torus or a nontrivial chain. The proof of Theorem 8.5.1 is complete once Theorem 11.2.4 is proved; this section adds nothing to Chapter 11 and uses nothing from it but the statement of Theorem 11.2.4.

**Remark 12.3.4 (no gluing, made precise).** In the proof of Theorem 12.3.1 every object is a coherent ideal on $X_1$, on $\tilde X$, on $X$, or on a normalized blowup of $X_1$, and each is defined globally. The only ideal that is not written down by a formula is the ideal $I$ of global property (R), and global property (R) is a statement about the compact link of a frame, obtained in Chapter 11 from the patching theorem of Chapter 10 (Theorem 11.2.4, under [Statement P]{.unproved latex-cmd="hbwarn"} and property (R) at every valuative point); it does not come from an open cover of $X$. The step, the toric step, the composition lemma, the Veronese lemma and the conductor lemma are global constructions. No completion or henselization of a local ring of $X$ appears, and no quasi-projectivity is used: the passage from $\tilde X$ to $X$ is Lemma 12.2.4, which needs only the finite morphism $\nu$. This is the precise content of Remark 8.2.3.

### The cusp in the plane

The last example of the section computes the ideal $\mathfrak a$ of Theorem 12.3.1 for a plane curve singularity, with $\mathcal J = \mathcal O$. The ideal is written down by hand rather than produced by global property (R): we exhibit a stable ideal with the conclusion of Proposition 12.1.2 and run the rest of the construction on it.

**Worked example 12.3.5 (the cusp in the plane).** Let $(X, B) = (\mathbb A^2, V(f))$ with $f = y^2 - x^3$, over a field $k$ of any characteristic. The plane is regular, so $\tilde X = X$, $\pi = (f)$ is invertible and $X_1 = \mathbb A^2$. The pair is not log regular at the origin: if a regular local ring is log regular for an invertible ideal $\pi$, then $V(\pi)$ is an snc divisor near its closed point (Exercise 12.6.16), and the cusp curve is singular at the origin.

Consider the simple complete ideals (complete means integrally closed; see the Notes)
$$P_1 = (x, y), \qquad P_2 = (x^2, y), \qquad P_3 = (x^3, x^2y, y^2) = \overline{(y^2, x^3)},$$
and their product $I = P_1P_2P_3$.

Step 1 (the product). We have $P_1P_2 = (x^3, xy, y^2)$, and multiplying by $P_3$ and discarding redundant generators,
$$I = P_1P_2P_3 = (x^6, x^4y, x^3y^2, xy^3, y^4).$$
Its Newton polygon has vertices $(0, 4)$, $(1, 3)$, $(4, 1)$, $(6, 0)$, with edges of slopes $-1$, $-2/3$ and $-1/2$. Every lattice point on or above the polygon is the exponent of a monomial of $I$. For the columns not occupied by a vertex: at $x = 2$ the polygon is at height $7/3$, and $x^2y^3 \in I$; at $x = 3$ it is at height $5/3$, and $x^3y^2 \in I$; at $x = 5$ it is at height $1/2$, and $x^5y \in I$. The integral closure of a monomial ideal is spanned by the monomials whose exponents lie on or above its Newton polygon, so $I$ is integrally closed. On a regular surface the powers of an integrally closed ideal are integrally closed (Section 12.2 and A.1.17), so the bound of Lemma 12.2.2 is $d_0 = 1$.

Step 2 (the fan). The inner normals of the three edges are $(1, 1)$, $(2, 3)$ and $(1, 2)$. Together with $(1, 0)$ and $(0, 1)$ they give the normal fan of the Newton polyhedron, with rays in the order
$$(1, 0),\quad (1, 1),\quad (2, 3),\quad (1, 2),\quad (0, 1),$$
and consecutive pairs have determinant $1$. By Proposition 6.4.6, $W = \operatorname{Bl}_I\mathbb A^2$ is the toric surface of this fan, which is regular. It is the composite of the three toric point blowups that insert the rays $(1, 1)$, then $(1, 2)$, then $(2, 3)$, the three blowups of the classical resolution of the cusp. We write $E_1$, $E_2$, $E_3$ for the exceptional curves of the rays $(1, 1)$, $(1, 2)$, $(2, 3)$: $E_1$ is the exceptional curve of the blowup of the origin, $E_2$ is the divisor with $v(x) = 1$, $v(y) = 2$, and $E_3$ the divisor with $v(x) = 2$, $v(y) = 3$.

Step 3 (the total transform). In each two dimensional cone the coordinates $u$, $v$ are the monomials of the dual basis, and the table lists them with the total transform of $f$.

| Cone | Coordinates | $x$, $y$ | $f$ | Exceptional curves |
|---|---|---|---|---|
| $\langle(1,0),(1,1)\rangle$ | $u = x/y$, $v = y$ | $x = uv$, $y = v$ | $v^2(1 - u^3v)$ | $E_1 = V(v)$ |
| $\langle(1,1),(2,3)\rangle$ | $u = x^3/y^2$, $v = y/x$ | $x = uv^2$, $y = uv^3$ | $u^2v^6(1 - u)$ | $E_1 = V(u)$, $E_3 = V(v)$ |
| $\langle(2,3),(1,2)\rangle$ | $u = x^2/y$, $v = y^2/x^3$ | $x = u^2v$, $y = u^3v^2$ | $u^6v^3(v - 1)$ | $E_3 = V(u)$, $E_2 = V(v)$ |
| $\langle(1,2),(0,1)\rangle$ | $u = x$, $v = y/x^2$ | $x = u$, $y = u^2v$ | $u^3(uv^2 - 1)$ | $E_2 = V(u)$ |

In the first and last charts the strict transform $V(1 - u^3v)$, respectively $V(uv^2 - 1)$, does not meet the exceptional curves. In the third chart the strict transform $C' = V(v - 1)$ meets $E_3 = V(u)$ transversally at the point $(u, v) = (0, 1)$, away from $E_2$; the second chart sees the same point as $(u, v) = (1, 0)$. So
$$\operatorname{div}(f\mathcal O_W) = 2E_1 + 3E_2 + 6E_3 + C',$$
and $V(f\mathcal O_W) = E_1 \cup E_2 \cup E_3 \cup C'$ is an snc divisor: the dual graph is the chain $E_1 - E_3 - E_2$ with $C'$ attached to $E_3$.

Step 4 (the construction). The model $X_{1,I} = \operatorname{Bl}^\nu_I\mathbb A^2 = W$ is regular with snc boundary, so it is log regular for $\pi$ with free charts (Proposition 6.3.4), and $I$ satisfies the conclusion of Proposition 12.1.2. The toric step has nothing to do. In Proposition 12.2.6 we have $J = I$ and $d = 1$. Since $X$ is normal, $\mathfrak e = \mathcal O$ and $N = 0$, so $s = \max(N, 1) = 1$ and
$$\mathfrak a = \mathfrak b = (f)\,P_1P_2P_3, \qquad V(\mathfrak a) = V(f) = B.$$
By Lemma 12.2.5, $\operatorname{Bl}_{\mathfrak a}\mathbb A^2 = \operatorname{Bl}_I\mathbb A^2 = W$, since $f\mathcal O_W$ is invertible. The three point blowups of the classical resolution are one blowup, and the centre of the one blowup is the whole curve $B$, with a non-reduced structure at the origin.

Two remarks complete the example. First, $P_3$ alone does not suffice. The Newton polygon of $P_3$ has the single edge from $(0, 2)$ to $(3, 0)$, with inner normal $(2, 3)$, so the fan of $\operatorname{Bl}_{P_3}\mathbb A^2$ has rays $(1, 0)$, $(2, 3)$, $(0, 1)$, with determinants $3$ and $2$. The surface has two singular points on the exceptional curve, and the boundary $V(f\mathcal O)$ is not log regular at either of them (Exercise 12.6.9): $P_3$ does not control $\mathcal O$ at the link points centred there. Second, no derivative was used, and the computation is the same in every characteristic, including $2$ and $3$.

### What has been proved

Theorem 8.5.1 is now proved from Theorem 11.2.4, with the monomial form of principalization, and Proposition 8.1.10 was proved in Section 12.2. Combined with Corollary 8.1.6, Theorem 8.5.1 gives resolution by one blowup in dimension at most $n$ over every F-finite field for which its hypotheses hold. Corollary 8.5.2 is the conditional form of this conclusion: it assumes [Statements $\mathrm M_n(k)$, $\mathrm F_n(k)$, $\mathrm C_n(k)$ and $\mathrm P_n(k)$ together with a positive answer to Question 8.4.3]{.unproved latex-cmd="hbwarn"}, which turns the three Statements into property (R) at every valuative point. Neither those hypotheses nor the answer to Question 8.4.3 is proved here. The book claims one blowup only in this conditional form, and it never claims embedded resolution.
