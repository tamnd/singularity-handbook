---
title: "The wild-tame splitting"
nodes: []
sources: [ATW20, BR19, dJ97, Lip78, CJS20, Liu, Stacks, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The wild-tame splitting

This section proves sub-target G9.4, the wild-tame splitting, in full (Theorem 9.1.12). Let $X'$ be a smooth variety with an action of a finite group $G$. If every stabilizer has a normal $p$-Sylow subgroup, and if the quotients of smooth schemes by $p$-groups have a resolution that is compatible with the natural étale maps, then $X'/G$ has a resolution. The proof divides the quotient stack $[X'/G]$ by its wild inertia only. The result is a tame stack $\mathcal{X}^t$ whose étale charts are the wild quotients $U/P$ (Proposition 9.1.8). The wild resolution descends to $\mathcal{X}^t$, and the tame destackification of Bergh and Rydh finishes the proof. There is no induction on the order of the group. The section then shows that the induction on the order of a $p$-group, which a proof of the wild hypothesis would like to use, cannot be made canonical (Proposition 9.1.17). So the induction problem belongs to sub-target G9.6 and not to G9.4. The source is project note 41, Section 1. It writes Proposition 2.5 of project note 04 as a theorem with a proof. We did not run Lean for this section.

### Setting

Throughout this section $k$ is a perfect field of characteristic $p > 0$. $X'$ is a smooth, quasi-projective, integral $k$-scheme of dimension $n$, and $G$ is a finite group that acts faithfully on $X'$ by $k$-automorphisms. The quotient $Z = X'/G$ exists and is a normal quasi-projective variety (Section 2.5, after Definition 2.5.1). We write $\mathcal{X} = [X'/G]$ for the quotient stack. It is a separated Deligne-Mumford stack with finite inertia, and $Z$ is its coarse space.

We use the statement $\mathrm{QRes}(p, n)$ of Definition 2.5.1, part 3: the quotient $X'/G$ has a regular modification, that is, a proper birational morphism $Y \to X'/G$ from a regular integral variety $Y$.

**Definition 9.1.1 (stabilizers and the normal $p$-Sylow condition).** Let $x$ be a geometric point of $X'$.

1. The *stabilizer* $I_x \subseteq G$ is the subgroup of the elements that fix $x$. Since $G$ acts faithfully on the integral scheme $X'$, $I_x$ acts faithfully on the strict henselization of $X'$ at $x$.
2. $P_x \subseteq I_x$ is the set of the $p$-elements of $I_x$, that is, the elements whose order is a power of $p$.
3. The condition (NpS) holds at $x$ if $P_x$ is a subgroup of $I_x$. Then $P_x$ is the unique $p$-Sylow subgroup of $I_x$, so it is normal, and conversely (Exercise 1).
4. $\mathrm{NpS}(p, n)$ is the statement: for each $X'$ and $G$ as in the Setting, there is a $G$-equivariant finite sequence of blowups $X'' \to X'$ in smooth $G$-stable centres such that (NpS) holds at every geometric point of $X''$.

Status: definitions. Part 4 is sub-target G9.2.

Lean: not in Lean.

The condition (NpS) is the local form of the statement "the group has a normal $p$-Sylow subgroup". Bergh and Rydh note that (NpS) holds at every point where the stackiness lies in a divisor with simple normal crossings [BR19, Theorem C and Remark 8.3]. They call the question whether (NpS) can be reached by smooth blowups open.

### The group theory

**Lemma 9.1.2 (the Sylow normal form).** Let $G$ be a finite group, let $H \le G$ be a subgroup of index $p^a$, and let $P$ be a $p$-Sylow subgroup of $G$. Then $G = PH$. In field form: let $L/K$ be a separable extension of degree $p^a$ with Galois closure $M$, let $G = \mathrm{Gal}(M/K)$, $H = \mathrm{Gal}(M/L)$ and $K' = M^P$. Then $[K' : K]$ is prime to $p$ and $[LK' : K'] = p^a$.

Status: proved here. It is Lemma 1.6 of project note 04, in group form.

Lean: not in Lean. Note 41, Section 6.4, proposes the name `sylow_mul_eq_top_of_index_pow`.

*Proof.* We have $|PH| = |P|\,|H| / |P \cap H|$. The group $P \cap H$ is a $p$-subgroup of $H$, so $|P \cap H| \le |H|_p$, where $|H|_p$ is the largest power of $p$ that divides $|H|$. Since $|G|_p = p^a |H|_p$ and $|P| = |G|_p$, we get
$$|PH| \ge \frac{p^a |H|_p\, |H|}{|H|_p} = p^a |H| = |G|.$$
So $PH = G$. For the field form, $[K' : K] = [G : P]$ is prime to $p$. The field $LK'$ is the fixed field of $P \cap H$, so $[LK' : K'] = [P : P \cap H] = |PH| / |H| = [G : H] = p^a$. $\square$

**Remark 9.1.3 (the global form does not suffice).** Globally, $X'/P \to X'/G$ has generic degree $[G : P]$, which is prime to $p$. But it is the quotient map of a group action only if $P$ is normal in $G$. So a resolution of the one wild quotient $X'/P$ gives only an alteration of $X'/G$ of degree prime to $p$. This is the situation of the theorems of Gabber and Temkin (Theorems 3.5.4 and 3.5.5). It is the reason why Theorem 9.1.12 needs the local condition (NpS) at every point and not one global Sylow subgroup. The global variant, a Galois alteration whose stabilizers all have a normal $p$-Sylow subgroup, is sub-target G9.11, and it is a conjecture. Lemma 9.1.2 enters Theorem 9.1.12 only through its local form, Lemma 9.1.4.

**Lemma 9.1.4 (the local Sylow normal form).** If (NpS) holds at $x$, then $I_x = P_x \rtimes H_x$ for a subgroup $H_x \cong I_x / P_x$ of order prime to $p$. Any two such complements are conjugate in $I_x$.

Status: known (cited). This is the theorem of Schur and Zassenhaus [Gorenstein, *Finite Groups*, Harper and Row (1968), Theorem 6.2.1]. The conjugacy is elementary here because $P_x$ is a $p$-group and so solvable.

Lean: not in Lean. Mathlib has the theorem of Schur and Zassenhaus. Note 41, Section 6.4, proposes the name `exists_complement_of_normal_sylow`.

**Lemma 9.1.5 (stabilizers near a point).** Let (NpS) hold at $x$. Let $U$ be an $I_x$-stable neighbourhood of $x$ in which every stabilizer satisfies $I_u \subseteq I_x$. (Proposition 9.1.8, part 3, gives such a $U$ étale locally.) Then for every $u \in U$:

1. $P_u = I_u \cap P_x$, and (NpS) holds at $u$;
2. the image of $I_u$ in $H_x = I_x / P_x$ is $I_u P_x / P_x$, and it is isomorphic to $I_u / P_u$.

Status: proved here. It is Lemma 2.3 of project note 04, with the openness.

Lean: not in Lean.

*Proof.* $P_x$ is the unique $p$-Sylow subgroup of $I_x$. Every $p$-subgroup of $I_x$ lies in some $p$-Sylow subgroup, so every $p$-element of $I_x$ lies in $P_x$. So the $p$-elements of $I_u \subseteq I_x$ are exactly the elements of $I_u \cap P_x$. This set is a subgroup, and it is normal in $I_u$. This is part 1. Part 2 is the second isomorphism theorem: $I_u P_x / P_x \cong I_u / (I_u \cap P_x) = I_u / P_u$. $\square$

So the set of points where (NpS) holds is open in the étale topology. At a point of this set, the quotient map $U/P_u \to U/P_x$ is étale at the image of $u$, because the quotient by the inertia group is étale over the quotient by the decomposition group at the given point (SGA 1, Exposé V, Proposition 2.2). Theorem 9.1.12 does not use this fact directly. It is the scheme form of Proposition 9.1.8, part 3.

### Coarsening morphisms

We use the coarsening morphisms of Abramovich, Temkin and Włodarczyk [ATW20], in the paper on toroidal orbifolds and destackification (arXiv 1709.03206, version 1). We cite the numbering of that version.

**Definition 9.1.6 (coarsening morphism).** A morphism of algebraic stacks $\mathcal{X} \to \mathcal{Y}$ is a *coarsening morphism* if for every flat morphism $T \to \mathcal{Y}$ from an algebraic space $T$, the base change $\mathcal{X} \times_{\mathcal{Y}} T \to T$ is the coarse space map of $\mathcal{X} \times_{\mathcal{Y}} T$. The *relative inertia* $I_{\mathcal{X}/\mathcal{Y}}$ is the kernel of $I_{\mathcal{X}} \to I_{\mathcal{Y}}$, and its fibre at a geometric point $x$ is the *relative stabilizer* at $x$.

Status: definition [ATW20, Definition 2.3.1 of arXiv 1709.03206].

**Theorem 9.1.7 (properties of coarsenings).** Let $\mathcal{X}$ be an algebraic stack with finite inertia.

1. The coarsenings of $\mathcal{X}$ form a partially ordered set: a morphism of coarsenings is unique if it exists, and a coarsening has no automorphism other than the identity.
2. Let $f \colon \mathcal{X} \to \mathcal{Y}$ be a coarsening and let $\varphi \colon \mathcal{X} \to \mathcal{Z}$ be a morphism. Then $\varphi$ factors through $f$ if and only if $I_{\mathcal{X}/\mathcal{Y}} \subseteq I_{\mathcal{X}/\mathcal{Z}}$. The factorization is unique up to a unique 2-isomorphism.
3. If $\mathcal{X}$ is Deligne-Mumford, a coarsening $\mathcal{X} \to \mathcal{Y}$ is determined by its geometric relative stabilizers.
4. (Local structure.) Let $\mathcal{X}$ be Deligne-Mumford, let $f \colon \mathcal{X} \to \mathcal{Y}$ be a coarsening, and let $x$ be a geometric point with stabilizer $G_x$. Then $G_x \to G_{f(x)}$ is surjective with a kernel $H$. There are an étale neighbourhood $Z' \to \mathcal{X}_{cs}$ of the image of $x$ and an affine $G_x$-scheme $U$ with $x$ fixed such that $\mathcal{X} \times_{\mathcal{X}_{cs}} Z' = [U/G_x]$ and $\mathcal{Y} \times_{\mathcal{X}_{cs}} Z' = [(U/H)/G_{f(x)}]$.
5. The formation of the coarse space commutes with flat base change.
6. Coarsenings are stable under flat base change, and the property of being a coarsening is local on the target.

Status: known (cited). Part 1 is [ATW20, Lemma 2.3.4(ii)] and the sentence after it. Part 2 is [ATW20, Theorem 2.3.6]. Part 3 is [ATW20, Lemma 2.3.9 and Corollary 2.3.10]. Part 4 is [ATW20, Theorem 2.4.1]. Part 5 is the theorem of Keel and Mori, in the form of [ATW20, 2.2.1]. Part 6 is [ATW20, 2.3.1]. All numbers are those of arXiv 1709.03206, version 1. We did not check the published version.

Lean: not in Lean. Mathlib has no algebraic stacks.

Bergh and Rydh state that the coarsenings $\mathcal{X} \to \mathcal{Y}$ with $\mathcal{Y}$ Deligne-Mumford with finite inertia correspond one to one to the open and closed subgroups of the inertia, and they cite "[ATW17, Appendix]" [BR19, Section 2.5]. The appendix of version 1 of arXiv 1709.03206 is about torification and does not contain this statement. The uniqueness half is Theorem 9.1.7, part 3. Proposition 9.1.8 proves the existence half directly for the subgroup that we need. So the argument here does not depend on that citation.

### The wild coarsening

**Proposition 9.1.8 (the wild coarsening).** Assume that (NpS) holds at every geometric point of $X'$. Then there is a Deligne-Mumford stack $\mathcal{X}^t$ with a coarsening morphism $c \colon \mathcal{X} \to \mathcal{X}^t$ with the following properties.

1. The geometric relative stabilizer of $c$ at $x$ is $P_x$.
2. $\mathcal{X}^t$ has finite inertia, its stabilizer at the image of $x$ is $H_x = I_x / P_x$, of order prime to $p$, so $\mathcal{X}^t$ is tame, and its coarse space is $Z = X'/G$.
3. Every geometric point $x$ has an étale neighbourhood $Z' \to Z$ of its image and an affine scheme $U$ with an action of $I_x$ that fixes $x$, such that $\mathcal{X} \times_Z Z' = [U/I_x]$ and $\mathcal{X}^t \times_Z Z' = [(U/P_x)/H_x]$. Every $u \in U$ has $I_u \subseteq I_x$.
4. The pair $(\mathcal{X}^t, c)$ is unique up to a unique isomorphism, and its formation commutes with étale base change $Z' \to Z$.
5. Over the open set $Z^{\mathrm{fr}} \subseteq Z$ of the points with trivial stabilizer, $\mathcal{X}^t$ is the scheme $Z^{\mathrm{fr}}$.

Status: proved here, given Theorem 9.1.7. The proof is from project note 41, Proposition 1.6. As far as we know the statement is new in this form, but it is elementary given [ATW20]. No outside reader has checked the proof.

Lean: not in Lean.

*Proof.* Charts. Apply Theorem 9.1.7, part 4, to the total coarsening $\mathcal{X} \to Z$. This is allowed, because $\mathcal{X}$ is Deligne-Mumford with finite inertia ($G$ is finite and $X'$ is separated). We get an étale cover $\{Z_i \to Z\}$ and affine schemes $U_i$ with actions of $I_i := I_{x_i}$ such that $\mathcal{X}_i := \mathcal{X} \times_Z Z_i = [U_i/I_i]$ and $Z_i = U_i/I_i$. The projection $\mathcal{X}_i \to \mathcal{X}$ is a base change of an étale map of algebraic spaces. So it is étale and stabilizer preserving (inert, [ATW20, 2.1.2]). Hence every stabilizer of $[U_i/I_i]$ is the stabilizer in $\mathcal{X}$, and $I_u \subseteq I_i$ for $u \in U_i$. Put $P_i = P_{x_i}$, $H_i = I_i/P_i$, $V_i = U_i/P_i$ and $\mathcal{X}^t_i = [V_i/H_i]$.

Local coarsening. The map $U_i \to V_i$ is equivariant along $I_i \to H_i$, so it gives a morphism $c_i \colon \mathcal{X}_i \to \mathcal{X}^t_i$. The base change of $c_i$ along the flat cover $V_i \to [V_i/H_i]$ is $[U_i/P_i] \to V_i$, which is the coarse space map. With Theorem 9.1.7, part 5, this shows that $c_i$ is a coarsening. Its relative stabilizer at $u$ is $\ker(I_u \to H_i) = I_u \cap P_i$, which is $P_u$ by Lemma 9.1.5. The stabilizer of $\mathcal{X}^t_i$ at the image of $u$ is $I_u P_i / P_i \cong I_u / P_u$, again by Lemma 9.1.5. The coarse space of $\mathcal{X}^t_i$ is $V_i/H_i = U_i/I_i = Z_i$.

Gluing. On $Z_{ij} = Z_i \times_Z Z_j$ there are two coarsenings of $\mathcal{X}_{ij} = \mathcal{X} \times_Z Z_{ij}$, the base changes of $c_i$ and of $c_j$. Both are coarsenings by Theorem 9.1.7, part 6, and relative inertia commutes with base change. Both have the geometric relative stabilizer $P_u$ at $u$, and this group depends only on the point, not on the chart. By Theorem 9.1.7, part 3, the two relative inertia groups are equal. By part 2 each coarsening factors through the other, uniquely, and by part 1 the two composites are identities. So there is a unique isomorphism $\phi_{ij}$ of coarsenings over $\mathcal{X}_{ij}$. On the triple overlaps $\phi_{jk} \phi_{ij} = \phi_{ik}$ by uniqueness, and the 2-morphisms are trivial by part 1. Stacks over $Z$ form a 2-stack for the étale topology. So the $\mathcal{X}^t_i$ glue to a stack $\mathcal{X}^t$, and the $c_i$ glue to a morphism $c$. (Alternatively, form the quotient of the inert groupoid as in [ATW20, Lemma 2.1.4].) By Theorem 9.1.7, part 6, $c$ is a coarsening.

The properties. Parts 1, 2 and 3 hold chart by chart. $\mathcal{X}^t$ is Deligne-Mumford, because étale locally it is the quotient of a scheme by a finite constant group. Its inertia is finite, because this holds on each chart. Part 4: the uniqueness is Theorem 9.1.7, part 3, and the compatibility with étale base change follows from the construction. Part 5: over $Z^{\mathrm{fr}}$ all the groups $I_u$ are trivial, so the charts are the schemes $Z_i$. $\square$

**Remark 9.1.9 (why a coarsening and not a rigidification).** The wild inertia $\mathcal{P} = \{(g, x) : g \in P_x\}$ is open and closed in $I_{\mathcal{X}}$. But it is not flat over $\mathcal{X}$, because $P_x$ jumps from point to point. So the rigidification of Abramovich, Olsson and Vistoli does not apply, and $\mathcal{X}^t$ is a coarsening in the sense of [BR19, Sections 2.4 and 2.5].

### The hypothesis on the wild part

Let $\mathcal{Q}_p^n$ be the class of separated algebraic spaces of finite type over $k$ that are étale locally of the form $U/P$, with $U$ smooth over $k$ of dimension at most $n$ and $P$ a finite $p$-group.

**Definition 9.1.10 (resolution functor; the statements $\mathrm{FWQ}$ and $\mathrm{FWQ}^{\mathrm{st}}$).** Let $\mathcal{C}$ be a class of reduced algebraic spaces, or of stacks with their coarse spaces, and let $\mathcal{M}$ be a class of morphisms in $\mathcal{C}$.

1. A *resolution functor* on $(\mathcal{C}, \mathcal{M})$ assigns to each $W$ in $\mathcal{C}$ a proper morphism $r_W \colon \mathcal{R}(W) \to W$ such that $\mathcal{R}(W)$ is regular, $r_W$ is an isomorphism over the regular locus $W^{\mathrm{reg}}$, and $r_W^{-1}(W^{\mathrm{reg}})$ is dense in $\mathcal{R}(W)$. It assigns to each $f \colon W' \to W$ in $\mathcal{M}$ an isomorphism $\mathcal{R}(W') \cong \mathcal{R}(W) \times_W W'$ over $W'$. For a stack $W$, $r_W$ is a resolution of the coarse space $W_{cs}$.
2. The functor is *projective* if each $r_W$ is a finite sequence of blowups of coherent ideals whose formation commutes with the morphisms in $\mathcal{M}$. Every known functorial resolution is projective in this sense.
3. $\mathrm{FWQ}(p, n)$: there is a resolution functor on $\mathcal{Q}_p^n$ with $\mathcal{M}$ the étale morphisms.
4. A *wild stack* of dimension at most $n$ is a separated smooth Deligne-Mumford stack $\mathcal{W}$ of finite type over $k$, of dimension at most $n$, with finite inertia, with all stabilizers $p$-groups, and with a dense open substack that is an algebraic space. Let $\mathcal{W}_p^n$ be the class of these stacks.
5. $\mathrm{FWQ}^{\mathrm{st}}(p, n)$: there is a resolution functor on $\mathcal{W}_p^n$ with $\mathcal{M}$ the inert étale morphisms, that is, the étale morphisms that preserve stabilizers.

Status: definitions. Part 3 is sub-target G9.6 in the form of project note 04 ($\mathrm{G}_{\mathrm{alt}}4$). Part 5 is the form of G9.6 that Theorem 9.1.12 uses.

Lean: not in Lean.

**Lemma 9.1.11 (uniqueness and comparison).**

1. Let $Y_1 \to W$ and $Y_2 \to W$ be proper, with $Y_1$ reduced and $Y_2$ separated over $W$. Assume that both are isomorphisms over a dense open set $W^\circ \subseteq W$ whose preimage in $Y_1$ is dense. Then there is at most one $W$-morphism $Y_1 \to Y_2$. So the compatibility isomorphisms of a resolution functor are unique, and they are compatible with composition.
2. $\mathrm{FWQ}(p, n)$ implies $\mathrm{FWQ}^{\mathrm{st}}(p, n)$.

Status: proved here, with cited standard inputs.

Lean: not in Lean.

*Proof.* Part 1. Two such morphisms agree on the preimage of $W^\circ$. Their equalizer is closed, because $Y_2 \to W$ is separated. It contains a dense open subset of the reduced space $Y_1$, so it is all of $Y_1$.

Part 2. Put $\mathcal{R}(\mathcal{W}) := \mathcal{R}(\mathcal{W}_{cs})$. By Theorem 9.1.7, part 4, $\mathcal{W}_{cs}$ is étale locally $U/G_x$ with $U$ étale over $\mathcal{W}$, so smooth, and $G_x$ a $p$-group. So $\mathcal{W}_{cs} \in \mathcal{Q}_p^n$. An inert étale morphism $\mathcal{W}' \to \mathcal{W}$ is the base change of $\mathcal{W}'_{cs} \to \mathcal{W}_{cs}$ [Abramovich-Vistoli, J. Amer. Math. Soc. 15 (2002), Lemma 2.2.2, quoted in ATW20, 2.2.1]. The map $\mathcal{W}'_{cs} \to \mathcal{W}_{cs}$ is étale: in the charts of Theorem 9.1.7, part 4, it is a map $U'/G \to U/G$ induced by an equivariant étale map that preserves stabilizers, and such a map is étale by SGA 1, Exposé V, Proposition 2.2, applied on both sides. So the functor of $\mathrm{FWQ}(p, n)$ gives the required isomorphisms. $\square$

$\mathrm{FWQ}^{\mathrm{st}}$ is weaker than $\mathrm{FWQ}$. A scheme $W \in \mathcal{Q}_p^n$ can have many presentations $U/P$ (Example 9.1.16 gives a smooth $W$ with a presentation by a non-trivial group), and $\mathrm{FWQ}^{\mathrm{st}}$ asks for compatibility only with maps of presentations. This is exactly what the gluing in Theorem 9.1.12 needs.

### The theorem

**Theorem 9.1.12 (G9.4, the wild-tame splitting).** Let $k$, $X'$ and $G$ be as in the Setting. Assume:

- (H1) (NpS) holds at every geometric point of $X'$;
- (H2) $\mathrm{FWQ}^{\mathrm{st}}(p, n)$ holds; for example, $\mathrm{FWQ}(p, n)$ holds (Lemma 9.1.11, part 2).

Then there is a proper birational morphism $Y \to X'/G$ with $Y$ a smooth algebraic space over $k$. If the functor in (H2) is projective, then $Y$ is a scheme and $Y \to X'/G$ is projective.

Status: proved here, given (H1), (H2) and the cited Theorem 9.1.7, [BR19, Theorems B and E] and standard descent. This is the full form of Proposition 2.5 of project note 04, from project note 41, Theorem 1.9. The status of G9.4 changes from "provable modulo checks" to "paper". No outside reader has checked the proof. The two hypotheses (H1) and (H2) are open for $n \ge 4$.

Lean: not in Lean. Note 41, Section 6.4, proposes `qres_of_npS_fwqst` in `Singularity/General/G9Descent/Assembly.lean`, with the cited inputs as hypotheses. It is not on main.

*Proof.* Step 1 (the wild coarsening). Let $c \colon \mathcal{X} \to \mathcal{X}^t$ be the coarsening of Proposition 9.1.8. It exists by (H1).

Step 2 (the wild charts). With the notation of the proof of Proposition 9.1.8, let $V = \bigsqcup_i V_i$. Each $V_i \to [V_i/H_i]$ is an $H_i$-torsor, so $V \to \mathcal{X}^t$ is étale and surjective. Let $R = V \times_{\mathcal{X}^t} V$, with projections $s, t \colon R \to V$. Put $\mathcal{W} := \mathcal{X} \times_{\mathcal{X}^t} V$ and $\mathcal{W}_R := \mathcal{X} \times_{\mathcal{X}^t} R$. On a chart,
$$[U_i/I_i] \times_{[V_i/H_i]} V_i = [U_i/I_i] \times_{BI_i} BP_i = [U_i/P_i],$$
because $\mathrm{pt} \times_{BH_i} BI_i = [H_i/I_i] = BP_i$: the group $I_i$ acts transitively on $H_i$ with stabilizer $P_i$. So $\mathcal{W} = \bigsqcup_i [U_i/P_i]$, and this is a wild stack in $\mathcal{W}_p^n$. Since $c$ is a coarsening and $V$ and $R$ are algebraic spaces flat over $\mathcal{X}^t$, we get $\mathcal{W}_{cs} = V$ and $(\mathcal{W}_R)_{cs} = R$. The two projections $\mathcal{W}_R = \mathcal{W} \times_{V, s} R \to \mathcal{W}$, and the same with $t$, are base changes of the étale maps $s$ and $t$ along a morphism to an algebraic space. So they are étale and inert: the inertia of $\mathcal{W} \times_V R$ is the pullback of $I_{\mathcal{W}}$, because $R$ is an algebraic space. Also $\mathcal{W}_R$ is a wild stack.

Step 3 (descent of the wild resolution). Hypothesis (H2) gives $r \colon \mathcal{R}(\mathcal{W}) \to V$ and isomorphisms
$$\mathcal{R}(\mathcal{W}) \times_{V, s} R \cong \mathcal{R}(\mathcal{W}_R) \cong \mathcal{R}(\mathcal{W}) \times_{V, t} R$$
over $R$. Their composite is a descent datum for $\mathcal{R}(\mathcal{W}) \to V$ relative to $V \to \mathcal{X}^t$. The cocycle condition on $R \times_V R$ holds by Lemma 9.1.11, part 1: both sides are morphisms over $R \times_V R$ between modifications that are isomorphisms over the regular locus. Algebraic spaces over $V$ with an étale descent datum descend to a representable morphism, because the representable morphisms to $\mathcal{X}^t$ form a stack for the étale topology [Stacks]. We get a representable proper morphism $\pi \colon \mathcal{Y} \to \mathcal{X}^t$ with $\mathcal{Y} \times_{\mathcal{X}^t} V = \mathcal{R}(\mathcal{W})$.

Step 4 (the properties of $\mathcal{Y}$). $\mathcal{Y}$ has the étale atlas $\mathcal{R}(\mathcal{W})$, which is regular, and $k$ is perfect, so $\mathcal{Y}$ is smooth over $k$. Since $\pi$ is representable and separated, $I_{\mathcal{Y}} \to \pi^\ast I_{\mathcal{X}^t}$ is a closed immersion. So $\mathcal{Y}$ is Deligne-Mumford with finite inertia, and its stabilizers are subgroups of the groups $H_x$, of order prime to $p$. So $\mathcal{Y}$ is a smooth, separated, tame Deligne-Mumford stack with finite inertia. By Proposition 9.1.8, part 5, $V$ is regular over $Z^{\mathrm{fr}}$, so $\pi$ is an isomorphism over $Z^{\mathrm{fr}}$, and the preimage of $Z^{\mathrm{fr}}$ is dense in $\mathcal{Y}$. So $\mathcal{Y}$ is integral and $\pi$ is birational.

Step 5 (coarse spaces). The coarse space $\mathcal{Y}_{cs}$ exists by the theorem of Keel and Mori. The map $\mathcal{Y}_{cs} \to Z$ is separated and of finite type. Its composite with the surjection $\mathcal{Y} \to \mathcal{Y}_{cs}$ is proper, so it is proper. It is an isomorphism over $Z^{\mathrm{fr}}$, so it is birational. By Theorem 9.1.7, part 4, applied to the total coarsening of $\mathcal{Y}$, the space $\mathcal{Y}_{cs}$ is étale locally $U''/G_y$ with $U''$ étale over $\mathcal{Y}$, so smooth, and $G_y$ a finite group of order prime to $p$, so linearly reductive. So $\mathcal{Y}_{cs}$ has finite tame quotient singularities in the sense of [BR19].

Step 6 (tame resolution). Apply the destackification theorem [BR19, Theorem B] to the standard pair $(\mathcal{Y}, \emptyset)$ over $S = \operatorname{Spec} k$. Its hypotheses hold: $S$ is quasi-compact, $(\mathcal{Y}, \emptyset)$ is a standard pair because $\mathcal{Y}$ is smooth over $S$, and $\mathcal{Y}$ has finite inertia and tame stabilizers. The theorem gives a sequence of stacky blowups $\mathcal{Y}_m \to \dots \to \mathcal{Y}$ whose last coarse space $Y := (\mathcal{Y}_m)_{cs}$ is smooth over $k$. The map $Y \to \mathcal{Y}_{cs}$ is projective and a composite of blowups [BR19, Remark 1.3; $S$ is quasi-separated]. The refinement of Kresch keeps all the stacks Deligne-Mumford [BR19, Remark 1.1]. Then $Y \to \mathcal{Y}_{cs} \to Z$ is proper and birational, and $Y$ is smooth.

Step 7 (projectivity). Assume that the functor in (H2) is projective. Then the ideals descend along $V \to \mathcal{X}^t$, and $\mathcal{Y}$ is a composite of blowups $\mathrm{Bl}_{\mathcal{J}}$ of coherent ideals on tame stacks. Consider one blowup $\mathcal{Y}' = \mathrm{Bl}_{\mathcal{J}} \mathcal{T} \to \mathcal{T}$, and let $\rho \colon \mathcal{T} \to \mathcal{T}_{cs}$ be the coarse space map. We claim
$$\mathcal{Y}'_{cs} = \mathrm{Proj}_{\mathcal{T}_{cs}} \bigoplus_{d \ge 0} \rho_\ast(\mathcal{J}^d).$$
Étale locally $\mathcal{T} = [V/H]$, and $\mathcal{J}$ is an $H$-stable ideal $J$. Then $\mathrm{Bl}_J V = \mathrm{Proj}\, S$ with $S = \bigoplus_d J^d$. For a finite group $H$ that acts on $S$ by graded automorphisms, $(\mathrm{Proj}\, S)/H = \mathrm{Proj}(S^H)$. Indeed, for a homogeneous $f$ of positive degree put $N(f) = \prod_{h \in H} h(f)$. The open sets $D_+(N(f))$ are $H$-stable and cover $\mathrm{Proj}\, S$, and on them the invariants of $(S_{N(f)})_0$ are $(S^H_{N(f)})_0$. The algebra $S^H$ is finitely generated by the theorem of Noether, so its Proj is projective over $V/H$ after a Veronese subring (EGA II, 2.1.6 and 3.1.10). These local descriptions glue by Theorem 9.1.7, part 5. So $\mathcal{Y}_{cs} \to Z$ is projective, $\mathcal{Y}_{cs}$ is a quasi-projective scheme, and $Y \to \mathcal{Y}_{cs}$ is projective by Step 6. (In this case one can also apply [BR19, Theorem E] to the variety $\mathcal{Y}_{cs}$, which has finite tame quotient singularities by Step 5. Theorem E goes through the canonical stack of Satriano [J. Pure Appl. Algebra 216 (2012), Theorem 1.10].) $\square$

**Corollary 9.1.13 (G9.4 in the form of the tree).** Let $n \ge 0$. Assume $\mathrm{NpS}(p, n)$, and assume $\mathrm{FWQ}^{\mathrm{st}}(p, n)$ with a projective functor. Then $\mathrm{QRes}(p, n)$ holds.

Status: proved here, given Theorem 9.1.12. This is the arrow $\mathrm{NpS} \wedge \text{tame destackification} \wedge \mathrm{FWQ} \Rightarrow \mathrm{QRes}$ of sub-target G9.4. Tame destackification is the cited Theorem 3.5.6.

Lean: not in Lean.

*Proof.* Let $X'$ and $G$ be as in Definition 2.5.1, part 3. Since $k$ is perfect, the regular variety $X'$ is smooth over $k$. By $\mathrm{NpS}(p, n)$ there is a $G$-equivariant sequence of blowups $X'' \to X'$ in smooth centres such that (NpS) holds on $X''$. The scheme $X''$ is smooth, integral and quasi-projective, and $G$ acts faithfully on it. The induced map $X''/G \to X'/G$ is projective and birational. Theorem 9.1.12 with a projective functor gives a projective birational morphism $Y \to X''/G$ with $Y$ a smooth scheme. Then $Y$ is a regular integral variety, and $Y \to X''/G \to X'/G$ is a regular modification. $\square$

**Remark 9.1.14 (what was missing in the sketch of note 04).**

1. Project note 04 glued the schemes $\mathcal{R}(U_y/P_y)/H_y$ directly and could not check the cocycle condition. The stack $\mathcal{X}^t$ removes this problem: the gluing is the descent of Step 3, and the cocycle condition holds by Lemma 9.1.11, part 1.
2. The hypothesis "étale functorial on $\mathcal{Q}_p^n$" can be weakened to $\mathrm{FWQ}^{\mathrm{st}}$.
3. No induction on the group occurs in Theorem 9.1.12. The induction problem of note 04, Remark 2.6, is internal to G9.6. The next subsection makes this precise.
4. The check of note 04 that the coarse space stays proper and birational over $X'/G$ is Step 5.
5. A version with a boundary, in which the preimage of a given closed set $Z_0 \subseteq Z$ becomes a divisor with simple normal crossings, should follow by the same proof with [BR19, Theorem B] for a standard pair $(\mathcal{Y}, \mathcal{D})$. It needs the functor in (H2) to make the preimage of $Z_0$ a divisor with simple normal crossings whose components are smooth on the stack. This version is not written out, and we do not claim it.

### The induction on the order of a $p$-group

The natural way to prove $\mathrm{FWQ}$ from the order $p$ problem G9.5 is an induction on $|P|$ through a central subgroup of order $p$. Proposition 9.1.15 shows that the induction works in one chart with choices. Proposition 9.1.17 shows that the choices cannot be made canonical, so the construction does not glue.

**Proposition 9.1.15 (the induction with choices).** Assume a functor $\mathrm{Res}_1$ that assigns to each regular $W$ of dimension at most $n$ with a faithful action of $\mathbb{Z}/p$ a resolution of $W/(\mathbb{Z}/p)$, compatible with isomorphisms of such pairs. Let $U$ be smooth with a faithful action of a $p$-group $P$, and fix a chain $1 = P_0 \subset P_1 \subset \dots \subset P_m = P$ of normal subgroups of $P$ such that $P_j/P_{j-1}$ has order $p$ and is central in $P/P_{j-1}$. Then $U/P$ has a resolution, and it is compatible with the $P$-equivariant étale maps that preserve the chain.

Status: proved here.

Lean: not in Lean.

*Proof.* Put $W_0 = U$. Let $j \ge 1$, and assume that $W_{j-1}$ is regular with a faithful action of $P/P_{j-1}$. Let $W_j = \mathrm{Res}_1(W_{j-1}, P_j/P_{j-1})$, a resolution of $W_{j-1}/(P_j/P_{j-1})$. Each $g \in P/P_{j-1}$ commutes with $P_j/P_{j-1}$, so it is an automorphism of the pair. By functoriality $P/P_j$ acts on $W_j$. It acts faithfully, because it acts faithfully on the generic point of $W_{j-1}/(P_j/P_{j-1})$. The map $W_j \to W_{j-1}/(P_j/P_{j-1})$ is $P/P_j$-equivariant, proper and birational. So $W_j/(P/P_j) \to W_{j-1}/(P/P_{j-1})$ is proper and birational. By induction $W_m \to U/P$ is proper and birational with $W_m$ regular, and it is an isomorphism over the regular locus because each step is. The compatibility follows from the functoriality of $\mathrm{Res}_1$ at each step. $\square$

To glue such constructions, the choice of $P_1$ must be étale local and invariant under all inert étale automorphisms. At a nearby point $u$ the stabilizer is $P_u \subseteq P$, and the induced choice is $P_1 \cap P_u$. So the choice must be an open and closed normal subgroup $\mathcal{N} \subseteq I_{\mathcal{W}}$ of the inertia of the wild stack. The next example shows that no such canonical choice exists.

**Example 9.1.16 (a $(\mathbb{Z}/p)^2$ action on $\mathbb{A}^3$).** Let $k \supseteq \mathbb{F}_{p^2}$, let $U = \mathbb{A}^3 = \operatorname{Spec} k[x, z, y]$, and let $P = (\mathbb{F}_{p^2}, +) \cong (\mathbb{Z}/p)^2$ act by
$$t_a(x, z, y) = (x, z, y + ax + a^p z).$$

1. For $a \ne 0$ the fixed locus of $t_a$ is the plane $H_a = \{ax + a^p z = 0\}$. It depends only on the line $\mathbb{F}_p a$. The $p + 1$ planes are distinct, and all contain the line $x = z = 0$, where the stabilizer is $P$. At the generic point of $H_a$ the stabilizer is $\mathbb{F}_p a$.
2. Let $\zeta$ generate $\mathbb{F}_{p^2}^\ast$ and let $\varphi^\ast(x, z, y) = (\zeta x, \zeta^p z, y)$. Then $\varphi^\ast t_a^\ast (\varphi^\ast)^{-1} = t_{\zeta a}^\ast$. So $\varphi$ normalizes $P$, acts on it by multiplication by $\zeta$, and fixes the origin. Multiplication by $\zeta$ permutes the $p + 1$ lines of $\mathbb{F}_{p^2}$ over $\mathbb{F}_p$ transitively.
3. $k[x, z, y]^P = k[x, z, N]$ with $N = \prod_{a \in \mathbb{F}_{p^2}} (y + ax + a^p z)$. So $U/P \cong \mathbb{A}^3$ is smooth.

Status: proved here.

*Proof.* Part 1. The point $(x, z, y)$ is fixed by $t_a$ if and only if $ax + a^p z = 0$. If $b = ca$ with $c \in \mathbb{F}_p$, then $bx + b^p z = c(ax + a^p z)$, so $H_b = H_a$. On $H_a$ we have $x = -a^{p-1} z$, so $bx + b^p z = z(b^p - b a^{p-1})$. This vanishes on $H_a$ if and only if $b = 0$ or $(b/a)^{p-1} = 1$, that is, $b \in \mathbb{F}_p a$. So the planes for different lines are distinct, and the stabilizer of the generic point of $H_a$ is $\mathbb{F}_p a$. On the line $x = z = 0$ every $t_a$ acts trivially. Part 2. The map $(\varphi^\ast)^{-1}$ fixes $y$, so $\varphi^\ast t_a^\ast (\varphi^\ast)^{-1}(y) = \varphi^\ast(y + ax + a^p z) = y + \zeta a x + a^p \zeta^p z = y + (\zeta a) x + (\zeta a)^p z$. On $x$ we get $\varphi^\ast t_a^\ast(\zeta^{-1} x) = x$, and in the same way $z \mapsto z$. So the composite is $t_{\zeta a}^\ast$. The group $\mathbb{F}_{p^2}^\ast$ is cyclic of order $p^2 - 1$ and acts on the set of the $p + 1$ lines through its quotient $\mathbb{F}_{p^2}^\ast / \mathbb{F}_p^\ast$, which is cyclic of order $p + 1$ and generated by the class of $\zeta$. This quotient acts simply transitively on the lines. Part 3. The element $N$ is invariant, because $t_b$ permutes the factors: $t_b^\ast(y + ax + a^p z) = y + (a + b)x + (a + b)^p z$. It is monic of degree $p^2$ in $y$. So $k[x, z, y]$ is a free module of rank $p^2 = |P|$ over $k[x, z, N]$. Hence $[k(x, z, y) : k(x, z, N)] = p^2 = [k(x, z, y) : k(x, z, y)^P]$, and $k(x, z, N) \subseteq k(x, z, y)^P$, so the two fields are equal. The ring $k[x, z, N]$ is a polynomial ring, so it is normal, and $k[x, z, y]^P$ is integral over it and lies in its fraction field. So $k[x, z, y]^P = k[x, z, N]$. $\square$

Every ideal $I_{t_a} = (ax + a^p z)$ is principal. So this example is consistent with the conjecture $\mathrm{KL}(P)$ of project note 04, a criterion of Király and Lütkebohmert type for $p$-groups (sub-target G9.6).

**Proposition 9.1.17 (no canonical intermediate quotient).** Let $\mathcal{N}$ be a rule that assigns to each wild stack $\mathcal{W} \in \mathcal{W}_p^3$ an open and closed normal subgroup $\mathcal{N}(\mathcal{W}) \subseteq I_{\mathcal{W}}$, compatible with inert étale morphisms, in particular with automorphisms. Then for $\mathcal{W} = [\mathbb{A}^3/P]$ of Example 9.1.16 the fibre of $\mathcal{N}(\mathcal{W})$ at the origin is $1$ or $P$.

Status: proved here.

Lean: not in Lean. Note 41, Section 6.4, proposes the finite statement in `NoCanonical.lean`: a $\zeta$-stable subgroup of $\mathbb{F}_{p^2}$ is $0$ or $\mathbb{F}_{p^2}$.

*Proof.* The inertia is $I_{\mathcal{W}} = \big[\big(\{1\} \times U \sqcup \bigsqcup_{a \ne 0} \{t_a\} \times H_a\big)/P\big]$, and each piece $\{t_a\} \times H_a$ is connected. So an open and closed subset contains $(t_a, 0)$ if and only if it contains $\{t_a\} \times H_a$. The automorphism of $\mathcal{W}$ induced by $\varphi$ fixes the origin and acts on its stabilizer $P$ by multiplication by $\zeta$. So the fibre $N_0$ at the origin is a $\zeta$-stable subgroup of $\mathbb{F}_{p^2}$, that is, a module over $\mathbb{F}_p[\zeta] = \mathbb{F}_{p^2}$. So $N_0 = 0$ or $N_0 = \mathbb{F}_{p^2}$. $\square$

So at the origin no canonical step of order $p$ exists. The same pair appears inside Theorem 9.1.12. For $X' = \mathbb{A}^3$ and $G = P \rtimes \langle \varphi \rangle$, of order $p^2(p^2 - 1)$, (NpS) holds at the origin with $P_0 = P$, and the gluing groupoid of $\mathcal{X}^t$ contains $\varphi$. We draw three consequences.

1. $\mathrm{FWQ}$ cannot follow from the order $p$ problem G9.5 by a formal induction on $|P|$. A proof must treat the family of ideals $(I_g)_{g \in P_u \setminus 1}$ at once, as note 04 suggested, or it must give outputs that do not depend on the choices.
2. In dimension 2 the second option is available, because the minimal resolution is canonical (Corollary 9.1.18).
3. In Example 9.1.16 the quotient is smooth. So the obstruction is to the method of induction, not to the statement $\mathrm{FWQ}$.

### Low dimensions

**Corollary 9.1.18 ($n = 2$).** $\mathrm{QRes}(p, 2)$ holds by the route of Theorem 9.1.12.

Status: proved here, with standard inputs. This is a check of consistency only, because resolution of surfaces is classical [Lip78].

Lean: not in Lean.

*Proof.* (NpS) is reached by $G$-equivariant point blowups. Indeed, canonical principalization on regular surfaces by point blowups [CJS20] makes the closure of the non-free locus a divisor whose preimage has simple normal crossings with components smooth on the stack, and then (NpS) holds by [BR19, Theorem C and Remark 8.3]. $\mathrm{FWQ}^{\mathrm{st}}(p, 2)$ holds with $\mathcal{R}(W)$ the minimal resolution of the normal surface $W$ [Lip78]. The minimal resolution is unique, and it commutes with étale base change, because minimality is the absence of exceptional curves $E$ with $E^2 < 0$ and $K \cdot E < 0$, and this is an étale local condition. It is projective. So Corollary 9.1.13 applies. $\square$

For $n = 3$, $\mathrm{Res}(p, 3)$ is known by the theorem of Cossart and Piltant [CP08, CP09], so $\mathrm{QRes}(p, 3)$ holds directly. Theorem 9.1.12 adds nothing there. We know no étale functorial resolution of all threefolds in characteristic $p$. The route matters for $n \ge 4$.

### Worked example

**Example 9.1.19 (the symmetric group on $\mathbb{A}^3$).** Let $G = S_3$ act on $X' = \mathbb{A}^3$ by permutation of the coordinates. Let $\Delta = \{x_1 = x_2 = x_3\}$ be the diagonal line.

1. The stabilizer of a point of $\Delta$ is $S_3$. The stabilizer of a point with exactly two equal coordinates is a group of order 2 generated by a transposition. The other points have trivial stabilizer.
2. Let $p = 3$. The 3-Sylow subgroup $A_3$ of $S_3$ is normal, so (NpS) holds at every point. At a point of $\Delta$ we have $P_x = A_3$ and $H_x = S_3/A_3$, of order 2. Near the origin, the tame stack of Proposition 9.1.8 is $[(\mathbb{A}^3/A_3)/(\mathbb{Z}/2)]$. The wild chart $\mathbb{A}^3/A_3$ is singular at the image of the origin. Indeed, $A_3$ contains no pseudoreflection (a 3-cycle fixes only the line $\Delta$), and a ring of invariants of a finite linear group that is a polynomial ring forces the group to be generated by pseudoreflections, by a theorem of Serre that holds in every characteristic (J.-P. Serre, Groupes finis d'automorphismes d'anneaux locaux réguliers, Colloque d'Algèbre, ENSJF, Paris, 1967). But the total quotient $\mathbb{A}^3/S_3 \cong \mathbb{A}^3$ is smooth: its ring of invariants is generated by the elementary symmetric polynomials, in every characteristic. So Theorem 9.1.12 resolves a singular wild chart and descends the result. The output is a regular modification of $\mathbb{A}^3$, which need not be an isomorphism. This is allowed: $\mathrm{QRes}$ asks only for a regular modification.
3. Let $p = 2$. The group $S_3$ has three 2-Sylow subgroups, so (NpS) fails at every point of $\Delta$. Blow up $\Delta$. The exceptional divisor is $\Delta \times \mathbb{P}(N)$, where $N = k^3 / k(1, 1, 1)$ is the normal space. A point of the exceptional divisor with stabilizer $S_3$ would be an $S_3$-stable line in $N$. A one dimensional representation of $S_3$ in characteristic 2 is trivial, because the sign is trivial. But $N$ has no non-zero fixed vector: if $(a, b, c)$ is fixed modulo $(1, 1, 1)$ by the transposition $(12)$, then $(b - a, a - b, 0) \in k(1, 1, 1)$, so $a = b$, and in the same way $b = c$. So every stabilizer on the blowup is a proper subgroup of $S_3$. Each proper subgroup of $S_3$ has a normal 2-Sylow subgroup, so (NpS) holds after one equivariant blowup in a smooth centre.

Status: proved here, with the theorem of Serre as a cited standard fact in part 2.

### Exercises

1. Show that the set $P_x$ of $p$-elements of a finite group $I_x$ is a subgroup if and only if $I_x$ has a normal $p$-Sylow subgroup, and that then $P_x$ is this subgroup.
2. Prove the field form of Lemma 9.1.2 directly from the group form. Where does the proof use that $L/K$ is separable?
3. Let $G = A_4$ act on a smooth variety, and let $p = 2$. Show that a point with stabilizer $A_4$ satisfies (NpS), and compute $H_x$. Do the same for $p = 3$ and show that (NpS) fails.
4. In Example 9.1.16, compute the stabilizer in $P$ of a point of $H_a \cap H_b$ for two different lines $\mathbb{F}_p a \ne \mathbb{F}_p b$, and show that $H_a \cap H_b$ is the line $x = z = 0$.
5. In the proof of Proposition 9.1.15, show that the action of $P/P_j$ on $W_j$ is faithful, and that $W_j/(P/P_j) \to W_{j-1}/(P/P_{j-1})$ is birational.
6. Let $G = P \rtimes \langle \varphi \rangle$ act on $\mathbb{A}^3$ as after Proposition 9.1.17. Show that (NpS) holds at every point, and compute the stabilizers $I_x$, $P_x$ and $H_x$ at the origin and at the generic point of a plane $H_a$.
7. In Step 2 of the proof of Theorem 9.1.12, show that $\mathrm{pt} \times_{BH} BI \cong BP$ for a surjection $I \to H$ with kernel $P$.

### What this section does not prove

- It does not prove $\mathrm{NpS}(p, n)$ (G9.2) or $\mathrm{FWQ}^{\mathrm{st}}(p, n)$ (G9.6) for any $n \ge 4$.
- It does not prove the version of Theorem 9.1.12 with a boundary (Remark 9.1.14, part 5).
- It does not give a canonical induction on the order of a $p$-group. Proposition 9.1.17 shows that a formal one does not exist.

### Status

- Definitions 9.1.1, 9.1.6 and 9.1.10 are definitions.
- Lemmas 9.1.2 and 9.1.5 are proved here. Lemma 9.1.4 and Theorem 9.1.7 are cited.
- Proposition 9.1.8 is proved here, given Theorem 9.1.7.
- Lemma 9.1.11 is proved here, with cited standard inputs.
- Theorem 9.1.12 (G9.4) is proved here, given (H1), (H2) and the cited inputs. Corollary 9.1.13 follows. G9.4 has the status "paper". The open hypotheses are exactly $\mathrm{NpS}(p, n)$ (G9.2) and $\mathrm{FWQ}^{\mathrm{st}}(p, n)$ (G9.6).
- Propositions 9.1.15 and 9.1.17 and Example 9.1.16 are proved here.
- Corollary 9.1.18 is proved here, with standard inputs.
- Example 9.1.19 is proved here, with one cited standard fact.
- The proofs come from project note 41, Section 1. No outside reader has checked them. None of these results is in Lean.

### Notes and references

- [ATW20] D. Abramovich, M. Temkin, J. Włodarczyk, Toroidal orbifolds, destackification, and Kummer blowings up, Algebra Number Theory 14 (2020), arXiv:1709.03206. Used: Definition 2.3.1, Lemma 2.3.4, Theorem 2.3.6, Lemma 2.3.9, Corollary 2.3.10, Theorem 2.4.1, and 2.1.2, 2.1.4, 2.2.1, 2.3.1, in the numbering of arXiv version 1.
- [BR19] D. Bergh, D. Rydh, Functorial destackification and weak factorization of orbifolds, arXiv:1905.00872. Used: Theorems B, C and E, Remarks 1.1, 1.3 and 8.3, Sections 2.4 and 2.5.
- [dJ97] A. J. de Jong, Families of curves and alterations, Ann. Inst. Fourier 47 (1997). The Galois alterations of Theorem 3.5.3 are the input $(X', G)$ of this section.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: the minimal resolution, in Corollary 9.1.18.
- [CJS20] V. Cossart, U. Jannsen, S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270 (2020). Used: canonical principalization on surfaces, in Corollary 9.1.18.
- [CP08], [CP09] V. Cossart, O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II, J. Algebra 320 (2008) and 321 (2009). Used: $\mathrm{Res}(p, 3)$, in the remark on $n = 3$.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves, Oxford (2002). Background on surfaces.
- [Stacks] The Stacks project. Used: étale descent of algebraic spaces and of representable morphisms. The tags were not checked for this edition.
- D. Gorenstein, Finite Groups, Harper and Row (1968), Theorem 6.2.1 (Schur-Zassenhaus). D. Abramovich, A. Vistoli, Compactifying the space of stable maps, J. Amer. Math. Soc. 15 (2002), Lemma 2.2.2. M. Satriano, The Chevalley-Shephard-Todd theorem for finite linearly reductive group schemes, J. Pure Appl. Algebra 216 (2012), Theorem 1.10. SGA 1, Exposé V, Proposition 2.2. These are not in the map.
- Theorem 9.1.12 is the full form of Proposition 2.5 of project note 04. The wild coarsening and the descent of Step 3 are from project note 41, Section 1. The group theory is classical.
