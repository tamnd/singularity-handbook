---
title: The Zariski-Riemann space and compactness
nodes: [SG0000000X, SG0000000K, SG0000001J]
sources: [ZS2, Zar40, Cut09, CP19, Har, Mat, EGA4]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Zariski-Riemann space and compactness

This section proves the first step of each proof by patching: under local uniformization, finitely many models already give a regular center to each valuation. The tool is the quasi-compactness of the Zariski-Riemann space. The section proves this quasi-compactness, it recalls the openness of the regular locus, and it gives the full proof of Proposition 2.9.2, parts 1 and 2, as Theorem 12.3.9. The proof uses the centers and joins of Section 12.2. Two worked examples run the proof by hand.

In this section $k$ is a field and $F/k$ is a function field. We use the notation of Section 12.2. For an affine model $A$ and a valuation $\nu$ with $A \subseteq \mathcal{O}_\nu$, we write $A_\nu = A_{\mathfrak{m}_\nu \cap A}$.

### The space

Local uniformization gives one model for each valuation, and there are infinitely many valuations. To make the list finite, we put all the valuations into one space, and we show that this space is quasi-compact. If a valuation has a regular center on a model $X$, then the valuations near it also have regular centers on $X$, because the regular locus of $X$ is open (Corollary 12.3.7). So each valuation has an open neighborhood that one model serves, and finitely many of these neighborhoods cover the space. For example, if $F = k(t)$, the space $\operatorname{ZR}(F/k)$ is the trivial valuation together with one valuation for each closed point of $\mathbb{P}^1_k$, and the two charts $k[t]$ and $k[t^{-1}]$ already give a center to each of them.

**Definition 12.3.1 (the Zariski-Riemann space).** Let $A \subseteq F$ be a subring. The *Zariski-Riemann space* $\operatorname{ZR}(F/A)$ is the set of the valuation rings $\mathcal{O}$ of $F$ with $A \subseteq \mathcal{O}$. For a finite set $S \subseteq F$ put
$$U(S) = \{\mathcal{O} \in \operatorname{ZR}(F/A) : S \subseteq \mathcal{O}\}.$$
The *Zariski topology* on $\operatorname{ZR}(F/A)$ is the topology with the sets $U(S)$ as a basis of open sets. For a subring $B \subseteq F$ the *center map* $c_B \colon \operatorname{ZR}(F/B) \to \operatorname{Spec} B$ is $c_B(\mathcal{O}) = \mathfrak{m}_{\mathcal{O}} \cap B$.

This is Volume 3, Definition 1.5.1. The sets $U(S)$ form a basis, because $U(\emptyset)$ is the whole space and $U(S) \cap U(T) = U(S \cup T)$. If $k \subseteq A$, then $\operatorname{ZR}(F/A) \subseteq \operatorname{ZR}(F/k)$, and the topology of $\operatorname{ZR}(F/A)$ is the subspace topology, because its basic open sets are the traces of the basic open sets of $\operatorname{ZR}(F/k)$. If $B = k[s_1, \dots, s_n]$, then $\operatorname{ZR}(F/B) = U(\{s_1, \dots, s_n\})$ is open in $\operatorname{ZR}(F/k)$. If $B$ is an affine model, then $c_B(\nu)$ is the center of $\nu$ on $\operatorname{Spec} B$ (Lemma 12.2.3).

**Theorem 12.3.2 (Zariski).** Let $A \subseteq F$ be a subring. Then $\operatorname{ZR}(F/A)$ is quasi-compact. In particular $\operatorname{ZR}(F/k)$ is quasi-compact.

Node: SG0000000X · Lean: `Singularity.ZariskiRiemann.compactSpace`

Status: a classical theorem of Zariski [ZS2, Chapter VI, Section 17, Theorem 40]. It is also Volume 3, Theorem 1.5.3. The proof below is the standard proof by Tychonoff's theorem.

*Proof.* Give $\{0, 1\}$ the discrete topology, and give $P = \{0, 1\}^F$ the product topology. By Tychonoff's theorem $P$ is compact. Identify a subset $O \subseteq F$ with its indicator function $\chi_O \in P$. For $a \in F$ the set $\{\chi : \chi(a) = 1\}$ is open and closed in $P$, because it depends on one coordinate.

Let $Z \subseteq P$ be the set of the $\chi_O$ such that:

1. $a \in O$ for each $a \in A$;
2. for all $x, y \in F$, if $x \in O$ and $y \in O$, then $x + y \in O$, $-x \in O$ and $xy \in O$;
3. for each $x \in F^\times$, $x \in O$ or $x^{-1} \in O$.

A subset $O$ satisfies these conditions if and only if it is a subring of $F$ that contains $A$, and contains $x$ or $x^{-1}$ for each $x \ne 0$, that is, if and only if $O \in \operatorname{ZR}(F/A)$. (A subring contains $1$, and $1 \in A$.) Each single condition, for fixed $a$, or fixed $x$ and $y$, or fixed $x$, depends on at most five coordinates, so it defines a set that is open and closed in $P$. The set $Z$ is the intersection of these sets, so it is closed in $P$, and hence compact.

The map $\iota \colon \operatorname{ZR}(F/A) \to Z$, $\mathcal{O} \mapsto \chi_{\mathcal{O}}$, is a bijection. For a finite set $S$, the set $\iota(U(S)) = Z \cap \{\chi : \chi(s) = 1 \text{ for all } s \in S\}$ is open in $Z$. So each set that is open in the Zariski topology is mapped to an open set of $Z$. Let $\operatorname{ZR}(F/A) = \bigcup_\lambda W_\lambda$ be a cover by Zariski open sets. Then the sets $\iota(W_\lambda)$ are an open cover of the compact space $Z$, so finitely many of them cover $Z$. The corresponding $W_\lambda$ cover $\operatorname{ZR}(F/A)$. $\square$

The topology of $Z$ is finer than the Zariski topology. It is Hausdorff, and the Zariski topology is not (Example 12.3.4).

**Proposition 12.3.3 (the center map).** Let $B \subseteq F$ be a subring. Then $c_B$ is continuous and surjective.

Lean: `Singularity.ZariskiRiemann.continuous_and_surjective_centerMap`.

*Proof.* Let $f \in B$, $f \ne 0$. For $\mathcal{O} \in \operatorname{ZR}(F/B)$ we have $f \in \mathcal{O}$, so $f \notin \mathfrak{m}_{\mathcal{O}}$ if and only if $f$ is a unit of $\mathcal{O}$, that is, if and only if $f^{-1} \in \mathcal{O}$. So $c_B^{-1}(D(f)) = U(\{f^{-1}\})$, which is open. Also $c_B^{-1}(D(0)) = \emptyset$. The sets $D(f)$ form a basis of $\operatorname{Spec} B$, so $c_B$ is continuous. Let $Q$ be a prime of $B$. By Volume 3, Theorem 1.3.2, a valuation ring $\mathcal{O}$ of $F$ dominates the local ring $B_Q$. Then $B \subseteq \mathcal{O}$ and $\mathfrak{m}_{\mathcal{O}} \cap B = (\mathfrak{m}_{\mathcal{O}} \cap B_Q) \cap B = Q B_Q \cap B = Q$. So $c_B$ is surjective. This is Volume 3, Corollary 1.3.3. $\square$

**Example 12.3.4 (the space of a rational curve).** Let $F = k(x)$. The valuations of $F/k$ are the trivial valuation $\mathcal{O} = F$, the rings $k[x]_{(p)}$ for $p$ a monic irreducible polynomial, and the ring $k[x^{-1}]_{(x^{-1})}$ at infinity (Volume 3, Example 1.5.6). So $\operatorname{ZR}(F/k)$ is in bijection with the points of $\mathbb{P}^1_k$, and by Proposition 12.2.8 this bijection is the center map to $\mathbb{P}^1_k$. A nonzero $f \in F$ lies in all of these rings except finitely many, namely the poles of $f$. So each basic open set $U(S)$ is cofinite, and it contains the trivial valuation. Hence any two nonempty open sets meet, and $\operatorname{ZR}(F/k)$ is not Hausdorff. Here the center map is a homeomorphism onto $\mathbb{P}^1_k$, whose nonempty open sets are also the cofinite sets that contain the generic point.

### Models in the space

**Lemma 12.3.5 (the valuations of a model).** Let $X$ be a model of $F/k$, covered by affine open sets $\operatorname{Spec} B_1, \dots, \operatorname{Spec} B_r$. Then $\operatorname{ZR}_X = \bigcup_j \operatorname{ZR}(F/B_j)$. The set $\operatorname{ZR}_X$ is open and quasi-compact in $\operatorname{ZR}(F/k)$, and the map $c_X \colon \operatorname{ZR}_X \to X$ that sends $\nu$ to its center is continuous and surjective.

Lean: this statement is not in Lean.

*Proof.* If $\nu$ has its center $x$ in $\operatorname{Spec} B_j$, then $B_j \subseteq \mathcal{O}_{X,x} \subseteq \mathcal{O}_\nu$. Conversely, if $B_j \subseteq \mathcal{O}_\nu$, then $\nu$ has a center on $\operatorname{Spec} B_j$ by Lemma 12.2.3, and this point is a center on $X$. This proves the equality. Each $B_j$ is of finite type over $k$, so $\operatorname{ZR}(F/B_j)$ is a basic open set of $\operatorname{ZR}(F/k)$, and it is quasi-compact by Theorem 12.3.2. A finite union of open quasi-compact sets is open and quasi-compact. On $\operatorname{ZR}(F/B_j)$ the map $c_X$ is $c_{B_j}$ followed by the open immersion $\operatorname{Spec} B_j \subseteq X$, by Proposition 12.2.5. So $c_X$ is continuous on each set of an open cover, and hence continuous. Each $x \in X$ is the center of a valuation that dominates $\mathcal{O}_{X,x}$ (Volume 3, Theorem 1.3.2), so $c_X$ is surjective. $\square$

**Theorem 12.3.6 (the regular locus is open).** Let $X$ be a scheme locally of finite type over a field $k$. Then $\operatorname{Reg}(X)$ is open in $X$.

Node: SG0000000K · Lean: `Singularity.regularLocus_isOpen_of_field`

Status: proved in Volume 1, Theorem 1.9.5, for each field $k$, and in the Lean library of the project. In the literature it is [EGA4, Section 6.12]. It is also a case of Volume 1, Theorem 5.3.3, because $X$ is quasi-excellent.

We do not prove Theorem 12.3.6 again. Over a perfect field it follows from the Jacobian criterion. Over an imperfect field the Jacobian criterion describes the smooth locus, which can be smaller than the regular locus, and Volume 1 uses the flat descent of regularity.

**Corollary 12.3.7 (valuations with a regular center).** Let $A$ be an affine model of $F/k$, and let $G \subseteq \operatorname{Spec} A$ be open. Then $c_A^{-1}(G)$ is open in $\operatorname{ZR}(F/k)$. In particular, the set of the valuations $\nu$ with $A \subseteq \mathcal{O}_\nu$ and $A_\nu$ regular is open. For a model $X$, the set of the valuations with a regular center on $X$ is open in $\operatorname{ZR}(F/k)$.

Lean: `Singularity.isOpen_setOf_regularCenter`, with the openness of the regular locus of $A$ as a hypothesis. With no such hypothesis, the affine case is `Singularity.T8RegularLocus.isOpen_regularCenterSet`, and the case of a model of Zariski is `Singularity.T8RegularLocus.isOpen_setOf_hasRegularCenterOn_of_isModel`.

*Proof.* By Proposition 12.3.3, $c_A^{-1}(G)$ is open in $\operatorname{ZR}(F/A)$, which is open in $\operatorname{ZR}(F/k)$. Take $G = \operatorname{Reg}(\operatorname{Spec} A)$, which is open by Theorem 12.3.6. For a model $X$, the set is $c_X^{-1}(\operatorname{Reg}(X))$, which is open by Lemma 12.3.5 and Theorem 12.3.6. $\square$

**Lemma 12.3.8 (the principal locus is open).** Let $A$ be a Noetherian domain, and let $I \subseteq A$ be a nonzero ideal. Then the set of the primes $Q$ of $A$ with $I A_Q$ principal is open in $\operatorname{Spec} A$. On this set the ideal sheaf $\tilde I$ is invertible.

Lean: this statement is not in Lean. A related form in terms of valuations is box C2 of tamnd/singularity-lean#686 (pull request #762). For a finite subset $S$ of $F$ and a chart $A$, the set of the valuations at whose center on $\operatorname{Spec} A$ the set $S$ generates a principal ideal is open in $\operatorname{ZR}(F/k)$. This is `Singularity.T8CompactnessIdeal.isOpen_setOf_isPrincipalAtCenter`.

*Proof.* Let $g_1, \dots, g_q$ generate $I$, and let $I A_Q$ be principal. Then $I A_Q = g A_Q$ for some $g \in I$: if $I A_Q = h A_Q$ with $h = g/t$, $g \in I$ and $t \notin Q$, then $g A_Q = h A_Q$. So $g_i = g a_i / s_i$ with $a_i \in A$ and $s_i \in A \setminus Q$. Put $s = s_1 \cdots s_q$. Then each $g_i$ lies in $g A_s$, and $g \in I$, so $I A_s = g A_s$. For each prime $Q' \in D(s)$, the ideal $I A_{Q'}$ is principal. So the set is open. The ideal $I$ is nonzero, so $g \ne 0$, and in the domain $A_s$ the ideal $g A_s$ is isomorphic to $A_s$. So $\tilde I$ is invertible on $D(s)$. $\square$

### The compactness theorem

The next theorem is Proposition 2.9.2, parts 1 and 2. We give the proof again in full, with the results of Section 12.2 in place of the short arguments of Section 2.9. The forms of local uniformization are those of Definition 12.1.3.

**Theorem 12.3.9 (compactness).** Let $X$ be a model of $F/k$.

1. Assume that each $\nu \in \operatorname{ZR}_X$ has local uniformization. Then there are finitely many models $X_1, \dots, X_m$, projective birational morphisms $X_i \to X$, and open sets $U_i \subseteq \operatorname{Reg}(X_i)$ with this property: for each $\nu \in \operatorname{ZR}_X$ there is an $i$ such that the center of $\nu$ on $X_i$ lies in $U_i$. Each $U_i$ is isomorphic to an open subset of $\operatorname{Spec} A_i$ for an affine model $A_i$.
2. Let $\mathcal{I} \subseteq \mathcal{O}_X$ be a nonzero coherent ideal sheaf. Assume that each $\nu \in \operatorname{ZR}_X$ has the embedded form of local uniformization. Then the $X_i$ and $U_i$ of part 1 can be chosen such that, in addition, $\mathcal{I}\mathcal{O}_{X_i}$ is invertible on $U_i$ for each $i$.

Lean: part 1 is `Singularity.T8Compactness.exists_finset_regularCenter_of_isModel` and `Singularity.T8Compactness.exists_finset_isProperBirational_hasRegularCenterOn` (box C1 of tamnd/singularity-lean#686), for the models of Zariski and with proper morphisms in place of projective ones. Their only hypothesis is local uniformization for each valuation with a center on $X$. Part 2 is `Singularity.T8CompactnessIdeal.exists_finset_isProperBirational_isPrincipalAtCenter` and `Singularity.T8CompactnessIdeal.exists_finset_isProperBirational_isInvertibleAt` (box C2, pull request #762), in the same form. Their only hypothesis is the embedded form `Singularity.T8Statements.HasEmbeddedLocalUniformization` for each valuation with a center on $X$. The ideal sheaf is given by finitely many generators on each chart of $X$, and one of them is not zero (`Singularity.T8CompactnessIdeal.IsNonzeroIdealOn`). As in part 1, the open sets $U_i$ are given as sets of valuations: the set `Singularity.T8CompactnessIdeal.regularPrincipalCenterSet` is open by `Singularity.T8CompactnessIdeal.isOpen_regularPrincipalCenterSet`.

Status: a result of this project, first proved as Proposition 2.9.2. It is not yet in a journal. The statement is elementary, and we do not claim that it is new. It is the step of Volume 3, Proposition 4.1.2, of [Cut09, proof of Theorem 16.1] and of [CP19, proof of Proposition 4.6, Step 3]. It does not make the problem smaller: it puts the local solutions into a finite list, and it does not join them.

*Proof.* Cover $X$ by affine open sets $\operatorname{Spec} B_1, \dots, \operatorname{Spec} B_r$. In part 2 put $I_j = \mathcal{I}(\operatorname{Spec} B_j)$. Each $I_j$ is nonzero. Indeed, some stalk $\mathcal{I}_x$ is a nonzero ideal of the domain $\mathcal{O}_{X,x}$, so the stalk at the generic point $\eta$ is $\mathcal{I}_\eta = \mathcal{I}_x \otimes F \ne 0$, and $\mathcal{I}_\eta = I_j \otimes_{B_j} F$ for each $j$, because $\mathcal{I}$ is coherent.

Step 1 (good charts). Let $\nu \in \operatorname{ZR}_X$. We call an affine model $A$ a *good chart* for $\nu$ if, for some $j$, we have $B_j \subseteq A \subseteq \mathcal{O}_\nu$ and $A_\nu$ is regular, and, in part 2, also $I_j A_\nu$ is principal. We show that each $\nu \in \operatorname{ZR}_X$ has a good chart. Let $x$ be the center of $\nu$ on $X$, and choose $j$ with $x \in \operatorname{Spec} B_j$. In part 1, local uniformization gives a proper birational morphism $f \colon X' \to X$ such that the center $x'$ of $\nu$ on $X'$ is regular. In part 2, let $g_1, \dots, g_q$ be nonzero generators of $I_j$, numbered so that $\nu(g_1) \le \dots \le \nu(g_q)$. They lie in $\mathcal{O}_{X,x}$. The embedded form gives a proper birational morphism $f \colon X' \to X$ such that the center $x'$ of $\nu$ on $X'$ is regular and $g_1 \mid g_2 \mid \dots \mid g_q$ in $\mathcal{O}_{X',x'}$. Then $I_j \mathcal{O}_{X',x'} = g_1 \mathcal{O}_{X',x'}$. In both parts, $f(x') = x$ by Proposition 12.2.8, part 2. Choose an affine open set $\operatorname{Spec} A$ of $X'$ with $x' \in \operatorname{Spec} A \subseteq f^{-1}(\operatorname{Spec} B_j)$. The morphism $\operatorname{Spec} A \to \operatorname{Spec} B_j$ is birational, so $B_j \subseteq A$. Also $A \subseteq \mathcal{O}_{X',x'} \subseteq \mathcal{O}_\nu$, and $A_\nu = \mathcal{O}_{X',x'}$. So $A$ is a good chart.

Step 2 (one chart). Let $A$ be a good chart for $\nu$, with index $j$. Let $G_\nu$ be the set of the primes $Q \in \operatorname{Reg}(\operatorname{Spec} A)$, and in part 2 the set of the primes $Q \in \operatorname{Reg}(\operatorname{Spec} A)$ with $I_j A_Q$ principal. By Theorem 12.3.6 and Lemma 12.3.8, $G_\nu$ is open, and it contains $P = \mathfrak{m}_\nu \cap A$.

The ring $A$ is of finite type over $k$, so $\operatorname{Spec} A$ is a closed subscheme of some $\mathbb{A}^n_k \subseteq \mathbb{P}^n_k$. Let $Y$ be its closure in $\mathbb{P}^n_k$, with the reduced structure. Then $Y$ is integral and projective over $k$, and $\operatorname{Spec} A$ is a dense open subset of $Y$. So $Y$ is a model of $F/k$. Let $X_\nu$ be the join of $X$ and $Y$ over $\operatorname{Spec} k$, with the projections $q \colon X_\nu \to X$ and $q' \colon X_\nu \to Y$. By Proposition 12.2.19, $X_\nu$ is a model, and $q$ is birational and projective, because $Y$ is projective over $k$.

The open set $q'^{-1}(\operatorname{Spec} A) = X_\nu \cap (X \times_k \operatorname{Spec} A)$ is the closure of the generic point in the open set $X \times_k \operatorname{Spec} A$, with the reduced structure. So it is the join of $X$ and $\operatorname{Spec} A$ over $k$. The inclusion $B_j \subseteq A$ gives a birational morphism $\varphi \colon \operatorname{Spec} A \to \operatorname{Spec} B_j \subseteq X$. By Lemma 12.2.20, the projection $q'$ maps $q'^{-1}(\operatorname{Spec} A)$ isomorphically onto $\operatorname{Spec} A$, and under this isomorphism $q$ becomes $\varphi$.

Let $U_\nu = q'^{-1}(G_\nu)$. It is open in $X_\nu$, and it is isomorphic to $G_\nu$, so $U_\nu \subseteq \operatorname{Reg}(X_\nu)$. In part 2, the ideal $\mathcal{I}\mathcal{O}_{X_\nu}$ corresponds on $q'^{-1}(\operatorname{Spec} A)$ to the ideal $\mathcal{I}\mathcal{O}_{\operatorname{Spec} A} = \widetilde{I_j A}$, because $q$ becomes $\varphi$ and $\varphi$ maps into $\operatorname{Spec} B_j$. So $\mathcal{I}\mathcal{O}_{X_\nu}$ is invertible on $U_\nu$ by Lemma 12.3.8.

Let $N_\nu = c_A^{-1}(G_\nu)$, the set of the valuations $\mu$ with $A \subseteq \mathcal{O}_\mu$ and $\mathfrak{m}_\mu \cap A \in G_\nu$. It is open in $\operatorname{ZR}(F/k)$ by Corollary 12.3.7, and it contains $\nu$. It is contained in $\operatorname{ZR}_X$: if $A \subseteq \mathcal{O}_\mu$, then $B_j \subseteq \mathcal{O}_\mu$, and $\mu \in \operatorname{ZR}_X$ by Lemma 12.3.5. Let $\mu \in N_\nu$. Then $\mu$ has the center $\mathfrak{m}_\mu \cap A$ on $\operatorname{Spec} A$, so it has a center on the open set $q'^{-1}(\operatorname{Spec} A) \cong \operatorname{Spec} A$ of $X_\nu$, namely the point over $\mathfrak{m}_\mu \cap A$. By Proposition 12.2.5 this is the center of $\mu$ on $X_\nu$, and it lies in $U_\nu$.

Step 3 (finitely many charts). For each $\nu \in \operatorname{ZR}_X$ choose a good chart, and form $N_\nu$ as in Step 2. The open sets $N_\nu$ cover $\operatorname{ZR}_X$, because $\nu \in N_\nu \subseteq \operatorname{ZR}_X$. By Lemma 12.3.5, $\operatorname{ZR}_X$ is quasi-compact, so there are $\nu_1, \dots, \nu_m$ with $\operatorname{ZR}_X = N_{\nu_1} \cup \dots \cup N_{\nu_m}$. Put $X_i = X_{\nu_i}$, $U_i = U_{\nu_i}$, and let $A_i$ be the good chart of $\nu_i$. For $\nu \in \operatorname{ZR}_X$ choose $i$ with $\nu \in N_{\nu_i}$. By Step 2 the center of $\nu$ on $X_i$ lies in $U_i$. The set $U_i$ is isomorphic to the open set $G_{\nu_i}$ of $\operatorname{Spec} A_i$. In part 2, $\mathcal{I}\mathcal{O}_{X_i}$ is invertible on $U_i$. $\square$

**Corollary 12.3.10 (proper models).** Let $X$ be a model of $F/k$ that is proper over $k$, and assume that each valuation of $F/k$ has local uniformization. Then there are finitely many projective birational morphisms $X_i \to X$ from models $X_i$ such that each valuation of $F/k$ has a regular center on some $X_i$.

Lean: this statement is not in Lean.

*Proof.* By Proposition 12.2.8, part 1, $\operatorname{ZR}_X = \operatorname{ZR}(F/k)$. Apply Theorem 12.3.9, part 1. $\square$

This is Volume 3, Proposition 4.1.2, with projective morphisms in place of proper morphisms.

### Two worked examples

**Example 12.3.11 (the cusp).** Let $B = k[t^2, t^3]$, $X = \operatorname{Spec} B$ and $F = k(t)$. Let $\nu \in \operatorname{ZR}_X$. Then $B \subseteq \mathcal{O}_\nu$, and $t$ is a root of the monic polynomial $T^2 - t^2$ over $B$. A valuation ring is integrally closed, so $t \in \mathcal{O}_\nu$. So $A = k[t]$ satisfies $B \subseteq A \subseteq \mathcal{O}_\nu$, and $A_\nu$ is regular, because $A$ is a principal ideal domain. So $A$ is a good chart for each $\nu \in \operatorname{ZR}_X$, and $G_\nu = \operatorname{Spec} A$. (It comes from Step 1 with the normalization $\mathbb{A}^1_k \to X$, which is finite, hence proper, and birational.) Here $Y = \mathbb{P}^1_k$, and $N_\nu = \operatorname{ZR}(F/k[t])$, which is all of $\operatorname{ZR}_X$. So $m = 1$. In this case $X_1 = U_1$. Indeed, each point $z$ of $X_1$ is the center of a valuation $\mu$ (Volume 3, Theorem 1.3.2). By Proposition 12.2.19, part 4, $\mu \in \operatorname{ZR}_X$, so $t \in \mathcal{O}_\mu$, and $\mu$ has a center on $q'^{-1}(\mathbb{A}^1_k)$. By Proposition 12.2.5 this center is $z$. So $X_1 = q'^{-1}(\mathbb{A}^1_k) \cong \mathbb{A}^1_k$, and the theorem returns the normalization of the cusp.

**Example 12.3.12 (the plane and the ideal of the origin).** Let $X = \mathbb{A}^2_k = \operatorname{Spec} k[x, y]$, $F = k(x, y)$, and $\mathcal{I} = (x, y)$. We run part 2 with explicit good charts. Let $\nu \in \operatorname{ZR}_X$, so $\nu(x) \ge 0$ and $\nu(y) \ge 0$. If $\nu(x) \le \nu(y)$, take $A = k[x, y/x]$. Then $y/x \in \mathcal{O}_\nu$, so $k[x, y] \subseteq A \subseteq \mathcal{O}_\nu$. The ring $A$ is a polynomial ring in $x$ and $y/x$, so it is regular, and $(x, y)A = xA$ is principal. So $A$ is a good chart, and $G_\nu = \operatorname{Spec} A$. If $\nu(y) < \nu(x)$, take $A = k[x/y, y]$ in the same way. Two charts suffice: $N_{\nu_1} = \operatorname{ZR}(F/k[x, y/x])$ and $N_{\nu_2} = \operatorname{ZR}(F/k[x/y, y])$ cover $\operatorname{ZR}_X$. So $m = 2$. The model $X_1$ is the join of $\mathbb{A}^2_k$ with the closure $Y_1 = \mathbb{P}^2_k$ of $\operatorname{Spec} k[x, y/x] = \mathbb{A}^2_k$. It contains $U_1 \cong \operatorname{Spec} k[x, y/x]$ as an open set, and it has other points over $\mathbb{P}^2_k \setminus \mathbb{A}^2_k$, on which the theorem says nothing. The two charts are the two charts of the blowup $\operatorname{Bl}_O \mathbb{A}^2_k$, and this one model has the property of part 2 with $U = \operatorname{Bl}_O \mathbb{A}^2_k$. The theorem does not find it. To find one model is the problem of patching.

**Remark 12.3.13 (why the projective closure and the join).** A good chart $A$ gives a morphism $\operatorname{Spec} A \to X$, but this morphism is not proper in general, and Target T8 asks for a proper morphism. The projective closure $Y$ and the join make it projective, at a cost: the model $X_\nu$ has points outside $q'^{-1}(\operatorname{Spec} A)$, and we know nothing about them. This is why the theorem gives open sets $U_i$ and not regular models $X_i$. One could take the join of $X_1, \dots, X_m$ over $X$ to get one projective model over $X$, but the center of a valuation on the join need not be regular, even when its image in some $X_i$ lies in $U_i$ (Example 12.2.22 and Example 2.9.13). In dimension 4 the step from the finite list to one model is open. Over an algebraically closed field, $\mathrm{Fund}_4$ would give it (Proposition 12.1.7).

### Exercises

1. Let $F/k$ have transcendence degree at least 1. Show that each nonempty open set of $\operatorname{ZR}(F/k)$ contains the trivial valuation, and deduce that $\operatorname{ZR}(F/k)$ is not Hausdorff.
2. Let $F = k(t)$. Show that $\operatorname{ZR}_{\mathbb{A}^1_k}$ is open but not closed in $\operatorname{ZR}(F/k)$. Hint: its complement is the valuation at infinity of Example 12.2.9, and by Exercise 1 a single point that is not the trivial valuation is not open.
3. In Step 2 of the proof of Theorem 12.3.9, show directly from Lemma 12.2.3 that $N_\nu \subseteq \operatorname{ZR}_X$.
4. Let $A = k[x, y]$ and $I = (x^2, xy)$. Find the set of the primes $Q$ with $I A_Q$ principal. Hint: $I = x \cdot (x, y)$, and $(x, y) A_Q$ needs two generators at $Q = (x, y)$ by Nakayama's lemma.
5. Run the proof of Theorem 12.3.9 on $X = \mathbb{A}^1_k$, with $A = k[t]$ for each $\nu$. Show that $m = 1$ and that $X_1 \cong \mathbb{A}^1_k$. Hint: Lemma 12.2.20 and Example 12.3.11.
6. Let $\mathcal{O}_\mu \subseteq \mathcal{O}_\nu$ be two valuations of $F/k$. Show that each open set of $\operatorname{ZR}(F/k)$ that contains $\mu$ contains $\nu$. Deduce that the sets $N_\nu$ of Theorem 12.3.9 are stable under coarsening of the valuation. Compare with Volume 3, Proposition 1.5.5.

### What this section does not prove

- It does not prove the openness of the regular locus. This is Volume 1, Theorem 1.9.5.
- It does not join the models $X_1, \dots, X_m$ into one regular model. This is the open part of Target T8 in dimension 4.
- It does not prove Proposition 2.9.2, part 3, or the other statements of Section 2.9.
- It does not prove local uniformization in any dimension. The theorem takes it as a hypothesis.

### Status

- Theorem 12.3.2 is a classical theorem of Zariski, proved here by Tychonoff's theorem.
- Proposition 12.3.3, Lemmas 12.3.5 and 12.3.8, and Corollaries 12.3.7 and 12.3.10 are proved here. They are elementary, and we do not claim that they are new.
- Theorem 12.3.6 is proved in Volume 1 and cited here.
- Theorem 12.3.9 is Proposition 2.9.2, parts 1 and 2, a result of this project, proved here in full.
- Lean: part 1 of Theorem 12.3.9 is proved on `main` for the models of Zariski, with proper morphisms in place of projective ones (box C1). The openness of the regular locus of a chart is proved there too (box B6). Part 2 is proved on `main` in the same form (box C2). Section 12.9 gives the names.

### Notes and references

The quasi-compactness of the space of valuations is due to Zariski [Zar40], [ZS2, Chapter VI, Section 17]. The use of compactness to reduce resolution to finitely many local problems is the first step of the proofs in [Zar44], [Cut09] and [CP19].

- [ZS2] O. Zariski and P. Samuel, Commutative Algebra, Volume II, Van Nostrand 1960. Used: Chapter VI, Section 17, Theorem 40, the quasi-compactness. We did not check the number of the theorem against the book.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Cited only for the history.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: the proof of Theorem 16.1, the step of compactness. The numbers are those of the journal version, and the Notes of Section 12.6 map them to arXiv version 3.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: the proof of Proposition 4.6, Step 3.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: the language of Chapter II.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: as background for regular local rings.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHES. Used: Section 6.12, the openness of the regular locus, through Volume 1.
