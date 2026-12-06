---
title: "Alteration reductions"
nodes: [SG0000004W, SG0000001K, SG0000001N, SG00000009]
sources: [dJ96, dJ97, BR19, Tem13, Tem17, AO, ATW24, Har, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Alteration reductions

This section treats sub-target G2.4, the reductions by alterations. Over a perfect field the known alterations (Section 3.5) give regular varieties that map to a given variety $X$ by proper, generically finite morphisms. The question is what one must add to get a resolution of $X$. We prove a weak form: resolution of quotients of regular varieties by finite groups, in the birational form, and resolution of the normalizations of regular varieties in purely inseparable extensions of degree $p$, again in the birational form, give a proper birational morphism from a regular variety to each integral variety over a perfect field (Theorem 2.5.6 and Corollary 2.5.8). The conclusion is $\mathrm{Res}^{\mathrm{bir}}$ of Definition 0.2.2, and not a resolution in the sense of Definition 0.2.1. The forms of the plan with a resolution as conclusion are open (Problem 2.5.9). The form with $p$-alterations is an equivalence with no content beyond the theorem of Temkin (Proposition 2.5.11). G2.4 is not in Lean.

### Setting

In this section $p$ is a prime, $k$ is a perfect field of characteristic $p$, and $n \ge 0$. A variety is a reduced separated scheme of finite type over $k$, as in Section 0.1. For an integral variety $X$ we write $k(X)$ for its function field. Alterations are those of Definition 3.5.1. An alteration $Y \to X$ is *purely inseparable* if the finite extension $k(Y)/k(X)$ is purely inseparable. A *regular modification* of an integral variety $X$ is a proper birational morphism $Y \to X$ from a regular integral variety $Y$. For an integral variety $W$ and a finite extension $L$ of $k(W)$, the *normalization of $W$ in $L$* is the scheme $W_L$ glued from the spectra of the integral closures of the rings $\mathcal{O}(V)$ in $L$, for $V \subseteq W$ affine open. It is finite over $W$, by the finiteness of integral closure [Har, Chapter I, Theorem 3.9A], so it is an integral variety with function field $L$.

**Definition 2.5.1 (the statements of this section).** Let $p$ be a prime and let $n \ge 0$. Each statement is about each perfect field $k$ of characteristic $p$.

1. $\mathrm{Mod}(p, n)$: each integral variety of dimension $n$ over $k$ has a regular modification.
2. $\mathrm{AO}(p, n)$: each integral variety of dimension $n$ over $k$ has a purely inseparable alteration $Y \to X$ with $Y$ regular.
3. $\mathrm{QRes}(p, n)$: let $X'$ be a regular integral variety of dimension $n$ over $k$ that is quasi-projective over $k$, and let $G$ be a finite group that acts faithfully on $X'$ by automorphisms over $k$. Then the quotient $X'/G$ has a regular modification.
4. $\mathrm{PIRes}(p, n)$: let $W$ be a regular integral variety of dimension $n$ over $k$, and let $L/k(W)$ be a purely inseparable extension of degree $p$. Then the normalization $W_L$ of $W$ in $L$ has a regular modification.

In part 3 the quotient exists. Since $X'$ is quasi-projective, each orbit of $G$ lies in an affine open set [Stacks, Tag 01ZY]. The intersection of the translates of this affine open set is affine and stable under $G$, because $X'$ is separated. So $X'/G$ is glued from the spectra of the rings of invariants (SGA 1, Exposé V, Proposition 1.8). The morphism $X' \to X'/G$ is finite and surjective, and $k(X'/G) = k(X')^G$.

The statement $\mathrm{AO}(p, n)$ is the conjecture of Abramovich and Oort [AO, 2.9] in dimension $n$ over perfect fields. Temkin states it as [Tem13, Conjecture 1.3.1] and calls it widely open. Its local form is the theorem of Temkin on inseparable local uniformization (Theorem 3.4.1). The statement $\mathrm{PIRes}(p, n)$ is the birational form of $\mathrm{PIRes}_n$ of the plan, for the normalization. Its relation with the Lean statement is in Remark 2.5.10.

### Two lemmas

**Lemma 2.5.2 (birational morphisms).** Let $f \colon Y \to X$ be a proper morphism of integral varieties over a field that maps the generic point of $Y$ to the generic point of $X$ and induces an isomorphism $k(X) \to k(Y)$. Then there is a dense open set $U \subseteq X$ such that $f^{-1}(U) \to U$ is an isomorphism, and $f^{-1}(U)$ is dense in $Y$.

Status: proved here, elementary.

Lean: not in Lean.

*Proof.* Choose an affine open $\operatorname{Spec} A \subseteq X$ and an affine open $\operatorname{Spec} B \subseteq f^{-1}(\operatorname{Spec} A)$. We identify $A \subseteq B \subseteq k(X)$. Write $B = A[b_1, \dots, b_m]$ with $b_i = a_i / s$ for some $a_i, s \in A$ and $s \ne 0$. Then $B_s = A_s$, so $V = \operatorname{Spec} B_s$ maps isomorphically onto $U_1 = \operatorname{Spec} A_s$. Let $T = f^{-1}(U_1) \setminus V$. It is closed in $f^{-1}(U_1)$, and $f(T)$ is closed in $U_1$, because $f$ is proper. A point $y \in Y$ over the generic point of $X$ has $k(X) \subseteq \kappa(y)$, so $\operatorname{tr.deg}_k \kappa(y) \ge \operatorname{tr.deg}_k k(X) = \dim Y$. So the closure of $y$ has the dimension of $Y$, and $y$ is the generic point of $Y$. The generic point of $Y$ lies in $V$, so $f(T)$ does not contain the generic point of $X$. Put $U = U_1 \setminus f(T)$. Then $f^{-1}(U) \subseteq V$, so $f^{-1}(U) \to U$ is an isomorphism. It is a non-empty open subset of the irreducible space $Y$, so it is dense. $\square$

**Lemma 2.5.3 (the Frobenius twist).** Let $W$ be a variety over the perfect field $k$, and let $q = p^e$ with $e \ge 0$. Let $\mathcal{O}_W^q \subseteq \mathcal{O}_W$ be the subsheaf of $q$-th powers, and let $W_{(q)}$ be the ringed space $(|W|, \mathcal{O}_W^q)$.

1. The map $a \mapsto a^q$ is an isomorphism of sheaves of rings $\mathcal{O}_W \to \mathcal{O}_W^q$. So $W_{(q)}$ is a scheme, isomorphic to $W$ as a scheme. In particular $W_{(q)}$ is regular if $W$ is regular.
2. With $k = k^q \subseteq \mathcal{O}_W^q$, the scheme $W_{(q)}$ is a variety over $k$. If $W$ is integral, then $k(W_{(q)}) = k(W)^q$.
3. The identity of $|W|$ and the inclusion $\mathcal{O}_W^q \subseteq \mathcal{O}_W$ define a finite morphism $W \to W_{(q)}$.
4. A proper morphism $g \colon W \to V$ of varieties over $k$ induces a proper morphism $g_{(q)} \colon W_{(q)} \to V_{(q)}$ over $k$, with the same map of spaces.

Status: proved here, elementary.

Lean: not in Lean.

*Proof.* Part 1. The sheaf $\mathcal{O}_W$ is reduced, so the map $a \mapsto a^q$ is injective on each ring of sections, and its image is $\mathcal{O}_W^q$ by definition. A ringed space isomorphic to a scheme is a scheme. Part 2. On an affine open set $\operatorname{Spec} A$ with $A = k[a_1, \dots, a_m]$, the ring of $\mathcal{O}_W^q$ is $A^q = k^q[a_1^q, \dots, a_m^q] = k[a_1^q, \dots, a_m^q]$, because $k$ is perfect. So $W_{(q)}$ is of finite type over $k$. It is reduced and separated, because it is isomorphic to $W$ as a scheme. The function field is $\operatorname{Frac}(A^q) = \operatorname{Frac}(A)^q$. Part 3. The ring $A$ is generated as an $A^q$-module by the monomials $a_1^{i_1} \cdots a_m^{i_m}$ with $0 \le i_j < q$. Part 4. The morphism $g$ maps $q$-th powers to $q$-th powers, so it induces $g_{(q)}$. Under the isomorphisms of part 1 for $W$ and $V$, the morphism $g_{(q)}$ corresponds to $g$, so it is proper. It is a morphism over $k$, because $g$ is the identity on $k$. $\square$

We also use a fact on fields. Let $L \subseteq M$ be fields of characteristic $p$ with $M/L$ finite and purely inseparable. Then there is a chain $L = L_0 \subsetneq L_1 \subsetneq \dots \subsetneq L_r = M$ with $[L_{i+1} : L_i] = p$ for each $i$. Indeed, write $M = L(c_1, \dots, c_s)$, and let $c_j^{p^{e_j}} \in L$. Adjoin, one at a time, the elements $c_1^{p^{e_1 - 1}}, c_1^{p^{e_1 - 2}}, \dots, c_1, c_2^{p^{e_2 - 1}}, \dots, c_s$. At each step the new element $c$ has $c^p$ in the field before the step $F$, so $[F(c) : F]$ is $1$ or $p$, because $T^p - c^p = (T - c)^p$ is either irreducible over $F$ or has a root in $F$. Remove the steps of degree 1.

### What is proved

**Theorem 2.5.4 (a purely inseparable alteration gives a regular modification).** Let $X$ be an integral variety of dimension $n$ over the perfect field $k$. Assume $\mathrm{PIRes}(p, n)$. If $X$ has a purely inseparable alteration $Y \to X$ with $Y$ regular, then $X$ has a regular modification.

Status: proved here. The Frobenius twist is the device of [ATW24, footnote 1]. There Abramovich, Temkin and Włodarczyk note that, over a perfect field, a purely inseparable alteration of $X$ and resolution of purely inseparable covers give a modification of $X$, by the Frobenius. The footnote speaks of a reduction of resolution, but the device gives a modification, as here. The rest is elementary.

Lean: not in Lean.

*Proof.* Let $f \colon Y \to X$ be the alteration. The extension $k(Y)/k(X)$ is finite and purely inseparable, so there is $q = p^e$ with $k(Y)^q \subseteq k(X)$. By Lemma 2.5.3, $Y_{(q)}$ is a regular integral variety with function field $L_0 = k(Y)^q$, and $f_{(q)} \colon Y_{(q)} \to X_{(q)}$ is proper. We have $k(X)^q \subseteq k(Y)^q \subseteq k(X)$, so $k(X)/L_0$ is purely inseparable. It is finite, because $k(X)$ is finite over $k(X)^q$ (Lemma 2.5.3, part 3). Choose a chain $L_0 \subsetneq L_1 \subsetneq \dots \subsetneq L_r = k(X)$ with steps of degree $p$.

Put $W_0 = Y_{(q)}$. Assume that $W_i$ is a regular integral variety of dimension $n$ with function field $L_i$, proper over $W_0$. Let $W'_{i+1}$ be the normalization of $W_i$ in $L_{i+1}$. By $\mathrm{PIRes}(p, n)$ it has a regular modification $W_{i+1} \to W'_{i+1}$. Then $W_{i+1}$ is a regular integral variety with function field $L_{i+1}$, of dimension $\operatorname{tr.deg}_k L_{i+1} = n$, and it is proper over $W_i$, hence over $W_0$. After $r$ steps we get a regular integral variety $W = W_r$ with function field $k(X)$ and a proper morphism $h \colon W \to X_{(q)}$, the composition of $W \to W_0$ and $f_{(q)}$. On function fields, $h$ induces the inclusion $k(X)^q \subseteq k(X)$.

Let $\nu \colon X^\nu \to X$ be the normalization of $X$. It is finite and birational [Har, Chapter I, Theorem 3.9A]. We show that $h$ factors through the composition $X^\nu \to X \to X_{(q)}$. Let $\operatorname{Spec} A \subseteq X$ be an affine open set. Its image in $X_{(q)}$ is the affine open set $\operatorname{Spec} A^q$, and its preimage in $X^\nu$ is $\operatorname{Spec} \tilde A$, where $\tilde A$ is the integral closure of $A$ in $k(X)$. Each element of $A$ is integral over $A^q$, so $\tilde A$ is also the integral closure of $A^q$ in $k(X)$. Let $\operatorname{Spec} C$ be an affine open subset of $h^{-1}(\operatorname{Spec} A^q)$. Then $A^q \subseteq C \subseteq k(X)$, and $C$ is integrally closed in $k(X)$, because $W$ is regular, hence normal. So $\tilde A \subseteq C$, and $\operatorname{Spec} C \to \operatorname{Spec} A^q$ factors through $\operatorname{Spec} \tilde A$. These factorizations are given by inclusions of subrings of $k(X)$, so they agree on overlaps and glue to a morphism $h' \colon W \to X^\nu$.

The morphism $h'$ is proper, because $h$ is proper and $X^\nu \to X_{(q)}$ is separated [Har, Chapter II, Corollary 4.8]. It induces the identity of $k(X)$. So $\nu \circ h' \colon W \to X$ is proper and induces an isomorphism of function fields. By Lemma 2.5.2 it is birational. So it is a regular modification of $X$. $\square$

**Proposition 2.5.5 (quotients give purely inseparable alterations).** Let $n \ge 0$. Assume $\mathrm{QRes}(p, n)$, and assume Theorem 3.5.3 in the form in which the regular scheme $X'$ is quasi-projective over $k$. Then $\mathrm{AO}(p, n)$ holds.

Status: proved here, given the cited Theorem 3.5.3 [dJ97, Corollary 5.15] in the form of [BR19, Theorem 1.4]. We take the quasi-projectivity of $X'$ from project note 41, which uses this form. The alterations of [dJ96] are open subsets of projective regular varieties (Theorem 3.5.2), and we expect the same for the Galois alterations, but we did not check this point in [dJ97] or [BR19].

Lean: not in Lean. Theorem 3.5.3 is the named proposition `Singularity.General.GaloisAndPAlterations` (tamnd/singularity-lean#1248).

*Proof.* Let $X$ be an integral variety of dimension $n$ over $k$. Theorem 3.5.3, with $Z = \emptyset$, gives a Galois alteration $(X', G) \to X$: an alteration $\pi \colon X' \to X$ with $X'$ regular and an action of a finite group $G$ on $X'$ over $X$ such that $k(X')^G / k(X)$ is purely inseparable. Replace $G$ by its image in the automorphism group of $X'$. This does not change the quotient, and the action becomes faithful. Since $X'$ is integral and of dimension $n$ and is quasi-projective, the quotient $Q = X'/G$ exists (after Definition 2.5.1), and $k(Q) = k(X')^G$. The morphism $\pi$ is constant on the orbits of $G$, so it factors as $X' \to Q \to X$. The morphism $Q \to X$ is separated and of finite type. It is universally closed: for a morphism $T \to X$, the map $X'_T \to Q_T$ is surjective, so the image in $T$ of a closed subset of $Q_T$ is the image of its preimage in $X'_T$, which is closed, because $X' \to X$ is proper. So $Q \to X$ is proper. By $\mathrm{QRes}(p, n)$ there is a regular modification $Y \to Q$. The composition $Y \to Q \to X$ is proper, $Y$ is regular, and $k(Y) = k(Q) = k(X')^G$ is finite and purely inseparable over $k(X)$. So $Y \to X$ is a purely inseparable alteration with $Y$ regular. $\square$

**Theorem 2.5.6 (the weak alteration reduction).** Let $n \ge 0$. Then $\mathrm{AO}(p, n)$ and $\mathrm{PIRes}(p, n)$ together are equivalent to $\mathrm{Mod}(p, n)$.

Status: proved here.

Lean: not in Lean.

*Proof.* If $\mathrm{AO}(p, n)$ and $\mathrm{PIRes}(p, n)$ hold, Theorem 2.5.4 gives $\mathrm{Mod}(p, n)$. Conversely, $\mathrm{Mod}(p, n)$ gives $\mathrm{PIRes}(p, n)$, because $W_L$ is an integral variety of dimension $n$. It gives $\mathrm{AO}(p, n)$, because a regular modification is a purely inseparable alteration of degree 1. $\square$

**Corollary 2.5.7 (quotients and covers of degree $p$).** Let $n \ge 0$, and assume Theorem 3.5.3 in the form of Proposition 2.5.5. Then $\mathrm{QRes}(p, n)$ and $\mathrm{PIRes}(p, n)$ together are equivalent to $\mathrm{Mod}(p, n)$.

Status: proved here, given the cited Theorem 3.5.3 as in Proposition 2.5.5 for one direction. The other direction is elementary.

Lean: not in Lean.

*Proof.* Proposition 2.5.5 and Theorem 2.5.6 give one direction. Conversely, $\mathrm{Mod}(p, n)$ gives $\mathrm{QRes}(p, n)$, because $X'/G$ is an integral variety of dimension $n$, and it gives $\mathrm{PIRes}(p, n)$ as in Theorem 2.5.6. $\square$

**Corollary 2.5.8 (the birational form of resolution over perfect fields).** Assume Theorem 3.5.3 in the form of Proposition 2.5.5. If $\mathrm{QRes}(p, m)$ and $\mathrm{PIRes}(p, m)$ hold for each $m \le n$, then each variety $X$ of dimension at most $n$ over a perfect field of characteristic $p$ has the property of $\mathrm{Res}^{\mathrm{bir}}(p, n)$ (Definition 0.2.2, part 1).

Status: proved here, given the cited Theorem 3.5.3 as in Proposition 2.5.5.

Lean: not in Lean.

*Proof.* Let $X_1, \dots, X_s$ be the irreducible components of $X$ with the reduced structure. By Corollary 2.5.7, each $X_j$ has a regular modification $\pi_j \colon Y_j \to X_j$. By Lemma 2.5.2 there is a dense open set $U_j \subseteq X_j$ over which $\pi_j$ is an isomorphism, and we may remove from $U_j$ the other components. Let $Y$ be the disjoint union of the $Y_j$, and let $U$ be the union of the sets $U_j$. Then $U$ is open and dense in $X$, the morphism $Y \to X$ is proper, $Y$ is regular, $Y \to X$ is an isomorphism over $U$, and the preimage of $U$ meets each $Y_j$ in a non-empty open set, so it is dense in $Y$. $\square$

### What is open

**Problem 2.5.9 (G2.4, parts (a) and (b), in the form of the plan).** Let $n \ge 1$.

1. Part (a): resolution of the quotients of regular varieties by finite groups and resolution of the purely inseparable covers give resolution over perfect fields, in dimension $n$.
2. Part (b): $\mathrm{AO}(p, n)$ and resolution of the purely inseparable covers of degree $p$ give $\mathrm{Res}(p, n)$ over perfect fields.

Here resolution means a resolution in the sense of Definition 0.2.1.

Status: open. The plan records part (a) with the status [S via note 04] and part (b) as project note 03, Corollary 2.10 of research note N02. This handbook has no proof of either part with a resolution as conclusion. With the birational forms in the hypotheses and in the conclusion, both parts are proved: Corollary 2.5.7 and Theorem 2.5.6. Even with resolutions in the hypotheses, the proof of Theorem 2.5.4 gives only a regular modification. The morphism $W \to X$ is built from modifications of the varieties $W'_i$, and a point of $W'_i$ over a point of $\operatorname{Reg}(X)$ can be singular, even when $X$ is smooth. So $W \to X$ can fail to be an isomorphism over $\operatorname{Reg}(X)$. Whether $\mathrm{G0}^{\mathrm{bir}}$ gives $\mathrm{G0}$ is unknown (Remark 0.2.5, part 3).

Lean: not in Lean. The plan puts the Lean form of part (a) in `Singularity/General/G9Alterations/Tree.lean`, which is not on main.

The plan names "de Jong's Galois alterations and resolution of purely inseparable covers" as the two inputs of part (a). The proof above needs a third input, the step from the Galois alteration to a purely inseparable alteration, which is $\mathrm{QRes}$ or $\mathrm{AO}$. A Galois alteration $X' \to X$ is not purely inseparable when $G \ne 1$, and the extension $k(X')/k(X')^G$ is Galois, not purely inseparable. So resolution of purely inseparable covers alone does not act on it.

**Remark 2.5.10 (the Lean form of $\mathrm{PIRes}$).** The Lean statement `Singularity.General.G10Invariants.PIResolutionInDim p n` (tamnd/singularity-lean#1308, first in Release 0.10.33) says: for each perfect field $k$ of characteristic $p$, each regular variety $Y$ over $k$ of dimension at most $n$ and each global function $f \in \Gamma(Y, \mathcal{O}_Y)$, if the closed subscheme $t^p + f = 0$ of $Y \times_k \mathbb{A}^1_k$ is reduced, then it has a resolution. It is the case $h = 0$ of `DegreePCoverResolutionInDim`. It differs from $\mathrm{PIRes}(p, n)$ in two points.

1. It treats the hypersurface $H = \{t^p + f = 0\}$, and $\mathrm{PIRes}$ treats the normalization $W_L$. If $H$ is integral with function field $L$, then a resolution $Z \to H$ factors through the normalization of $H$, which is $W_L$, by the argument of the proof of Theorem 2.5.4, and gives a regular modification of $W_L$. So the Lean form gives $\mathrm{PIRes}$ when $L = k(W)(a^{1/p})$ with $a$ a global function on $W$, for example when $W$ is affine.
2. In the proof of Theorem 2.5.4 the varieties $W_i$ come from regular modifications, and they are not affine in general. A purely inseparable extension of degree $p$ of $k(W_i)$ need not be generated by a $p$-th root of a global function. To pass from the affine case to the general case one must glue the local modifications, and this needs resolutions that agree on overlaps. We did not bridge this gap.

So `PIResolutionInDim` is a statement of the right kind, but the Lean statement does not give the hypothesis $\mathrm{PIRes}(p, n)$ of Theorem 2.5.4 as written. The map node of the purely inseparable hypersurfaces is SG00000009.

### The form with $p$-alterations

**Proposition 2.5.11 (G2.4, part (c)).** Let $n \ge 0$. The following two statements are equivalent.

1. Each integral variety of dimension $n$ over a perfect field of characteristic $p$ has a resolution.
2. Each integral variety $X$ of dimension $n$ over a perfect field of characteristic $p$ that has a separable alteration of degree a power of $p$ from a regular variety has a resolution.

Status: proved here, given the cited Theorem 3.5.5 [Tem17]. The plan records it as project note 04, Proposition 1.5.

Lean: not in Lean. Theorem 3.5.5 is part of the named proposition `Singularity.General.GaloisAndPAlterations`.

*Proof.* Part 1 gives part 2 at once. Conversely, let $X$ be an integral variety of dimension $n$ over a perfect field $k$ of characteristic $p$. By Theorem 3.5.5, with $S = \operatorname{Spec} k$ and $Z = \emptyset$, there is a separable alteration $X' \to X$ of degree a power of $p$ with $X'$ regular. So part 2 applies to $X$. $\square$

The proof shows that the hypothesis of part 2 holds for every $X$. So part 2 is part 1 in other words, and the descent along $p$-alterations is the whole problem. The plan says the same (Volume 10 outline, Section 9.1). The trace arguments that remove a degree prime to $p$ do not remove a degree that is a power of $p$ (Section 3.5).

### Worked examples

**Example 2.5.12 (the twist on a cone).** Let $p$ be a prime, let $k$ be perfect of characteristic $p$, and let $X = \{z^p = xy\} \subseteq \mathbb{A}^3_k$. The partial derivatives are $-y$, $-x$ and $0$, so $\operatorname{Sing}(X)$ is the origin, and $X$ is normal by the criterion of Serre, because it is a hypersurface with singular set of codimension 2. Let $Y = \mathbb{A}^2_k$ with coordinates $u, v$, and let $f \colon Y \to X$ be $x = u^p$, $y = v^p$, $z = uv$. Then $f$ is finite and surjective, $k(X) = k(u^p, v^p, uv)$, and $k(Y) = k(X)(u)$ with $u^p \in k(X)$ and $u \notin k(X)$. So $f$ is a purely inseparable alteration of degree $p$ with $Y$ regular.

Take $q = p$. Then $k(Y)^p = k(u^p, v^p) = k(x, y)$, and $Y_{(p)} = \operatorname{Spec} k[u^p, v^p]$ is the plane with coordinates $x, y$. The chain from $k(x, y)$ to $k(X)$ has one step, $L_1 = k(x, y)(z)$ with $z^p = xy$. The normalization of the plane in $L_1$ is the normalization of $k[x, y, z]/(z^p - xy)$, which is $X$ itself. So in this example the input $\mathrm{PIRes}$ is asked for $X$ itself. The reduction moves the problem to the covers of degree $p$ of regular varieties. It does not make the problem smaller. Here $X$ is toric, and toric blowups resolve it.

**Example 2.5.13 (why the quotient step is needed).** Let $p$ be odd, let $X' = \mathbb{A}^2_k$ with coordinates $u, v$, and let $G = \{1, \sigma\}$ with $\sigma(u, v) = (-u, -v)$. Then $X'/G = \operatorname{Spec} k[u^2, uv, v^2]$ is the cone $X = \{xz = y^2\}$, and $X' \to X$ is a separable alteration of degree 2. It is a Galois alteration with $k(X')^G = k(X)$. The extension $k(X')/k(X)$ is separable of degree 2, so no purely inseparable step touches it. The input $\mathrm{QRes}$ asks for a regular modification of $X'/G = X$, and the blowup of the vertex is one. So for quotient singularities the input $\mathrm{QRes}$ is again the original problem. The content of Corollary 2.5.7 is that the two classes of quotients and of covers of degree $p$ of regular varieties are enough.

### Exercises

1. Show that the morphism $W \to W_{(q)}$ of Lemma 2.5.3, part 3, is a homeomorphism, and compute it for $W = \mathbb{A}^1_k$.
2. Let $k(Y)/k(X)$ be a finite purely inseparable extension of fields of characteristic $p$. Show that there is $q = p^e$ with $k(Y)^q \subseteq k(X)$.
3. In Example 2.5.12, show that $[k(Y) : k(X)] = p$, and that the blowup of the origin of $X$ is regular when $p = 2$.
4. Show that $\mathrm{Mod}(p, n)$ implies $\mathrm{QRes}(p, n)$, $\mathrm{PIRes}(p, n)$ and $\mathrm{AO}(p, n)$, with no use of alterations.
5. Show that $X^\nu \to X$ is an isomorphism over $\operatorname{Reg}(X)$. Give a regular modification of $\mathbb{A}^2_k$ that is not an isomorphism, and explain why the hypotheses of Theorem 2.5.4 cannot exclude such a modification in its conclusion.

### Status

- Lemmas 2.5.2 and 2.5.3 are proved, elementary.
- Theorem 2.5.4 and Theorem 2.5.6 are proved.
- Proposition 2.5.5 and Corollaries 2.5.7 and 2.5.8 are proved, given the cited Theorem 3.5.3 [dJ97, Corollary 5.15], [BR19, Theorem 1.4], in the form with $X'$ quasi-projective, which we did not check in the papers.
- Problem 2.5.9 (G2.4, parts (a) and (b), with a resolution as conclusion) is open.
- Proposition 2.5.11 (G2.4, part (c)) is proved, given the cited Theorem 3.5.5 [Tem17]. It has no content beyond that theorem.
- $\mathrm{AO}(p, n)$ is open for $n \ge 4$ [AO, 2.9], [Tem13, Conjecture 1.3.1].
- G2.4 is not in Lean. Remark 2.5.10 compares $\mathrm{PIRes}$ with `PIResolutionInDim`.

### Notes and references

- [dJ96] A. J. de Jong, Smoothness, semi-stability and alterations, Publ. Math. IHÉS 83 (1996) 51 to 93. Cited: Theorem 4.1, through Theorem 3.5.2.
- [dJ97] A. J. de Jong, Families of curves and alterations, Ann. Inst. Fourier 47 (1997) 599 to 621. Cited: Corollary 5.15, through Theorem 3.5.3.
- [BR19] D. Bergh and D. Rydh, Functorial destackification and weak factorization of orbifolds, arXiv 1905.00872. Cited: Theorem 1.4, through Theorem 3.5.3.
- [Tem17] M. Temkin, Tame distillation and desingularization by $p$-alterations, Ann. of Math. 186 (2017) 97 to 126, arXiv 1508.06255. Cited: through Theorem 3.5.5, in Proposition 2.5.11.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv:0804.1554. Cited: Conjecture 1.3.1.
- [AO] D. Abramovich, F. Oort, Alterations and resolution of singularities, in: Resolution of Singularities (Obergurgl, 1997), Progr. Math. 181, Birkhäuser (2000), 39-108. Cited: 2.9, the conjecture $\mathrm{AO}$.
- [ATW24] D. Abramovich, M. Temkin and J. Włodarczyk, Functorial embedded resolution via weighted blowings up, Algebra Number Theory 18 (2024), arXiv:1906.07106. Cited: footnote 1, for the Frobenius twist. The paper is about characteristic 0, and the footnote is a remark on characteristic $p$.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter I, Theorem 3.9A; Chapter II, Corollary 4.8.
- [Stacks] The Stacks project. Used: Tag 01ZY (on a scheme with an ample invertible sheaf each finite set lies in an affine open set).
- SGA 1, Exposé V, Proposition 1.8, for quotients by finite groups.
- The plan: Volume 10 outline, Sections 2.4 and 9.8; project notes 03, 04 and 41.
