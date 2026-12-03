---
title: From varieties to models
nodes: [SG0000001J, SG000000CC]
sources: [Har, Mat, Stacks, ZS2, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## From varieties to models

The proof of Theorem 12.7.13 uses weak principalization with its isomorphism clause once, in Step 5. The Lean work states Step 5 for the models of Zariski, that is, for finite sets of affine charts inside the function field (Definition 12.2.14). The kernel K1 is a statement about schemes and ideal sheaves (Definition 12.7.10). So the Lean plan tamnd/singularity-lean#686 needs a bridge from the scheme form of K1 to a form in the language of Zariski models. The plan splits Step 5 into two boxes. Box S5a derives Step 5 from a model form of K1, `WeakPrincipalizationFourModel`. Box S5b derives the model form from the scheme form. This section proves the statement of box S5b in full (Theorem 12.14.14).

The bridge is known mathematics, and no single step is deep. It has four parts, and each part needs some care. First, a Zariski model glues to a variety, and each notion of the Lean statement has a meaning on the variety. Section 12.2 proves the direction from varieties to Zariski models, and it cites [ZS2] for the gluing. Here we prove the gluing (Proposition 12.14.3) and the dictionary (Proposition 12.14.5). Second, the model form allows any finite set $F \subseteq K$, and the scheme form needs an ideal sheaf. A twist by an effective Cartier divisor, the polar divisor of $F$, turns $F$ into an ideal sheaf with the same points of non-invertibility (Lemma 12.14.6). Third, the model form asks that one element of $F$ generates the ideal at each point. Nakayama's lemma gives this from invertibility (Lemma 12.14.8). Fourth, the scheme form gives a morphism to the regular open set $U$ only, and the model form asks for a complete model over the whole model $X$. We glue the morphism with the complement of a closed set and compactify by the theorem of Nagata in its relative form (Proposition 12.14.11).

The proof uses a proper morphism from K1 and complete models only. No step needs a projective morphism, so the projective form of Definition 12.7.10 plays no role (Remark 12.14.15).

### Conventions

In this section $k$ is a field and $K/k$ is a function field. From Theorem 12.14.14 on, $k$ is algebraically closed and $\operatorname{trdeg}_k K = 4$. Models, affine models, centers and birational morphisms are as in Definitions 12.2.1 and 12.2.2, with $K$ in place of $F$, because here the letter $F$ names a finite subset of $K$. A valuation is a valuation of $K/k$, and $\mathcal{O}_\nu$ and $\mathfrak{m}_\nu$ are its ring and its maximal ideal. For an affine model $A$ with $A \subseteq \mathcal{O}_\nu$ we write $A_\nu$ for the local ring of the center of $\nu$ on $\operatorname{Spec} A$ (Lemma 12.2.3). If $\nu$ has a center on a model $X$, we write $c_X(\nu)$ for it. It is unique by Proposition 12.2.5.

We write Zariski models with calligraphic letters $\mathcal{X}$, $\mathcal{U}$, $\mathcal{W}$, and we call their members *charts*. A Zariski model is nonempty, as in `Singularity.T8Statements.IsModel`. We use one fact from Volume 3, Theorem 1.3.2 (Chevalley): each local subring $R$ of $K$ with $k \subseteq R$ is dominated by a valuation of $K/k$. We use it in this form: for each point $x$ of a model $X$ there is a valuation $\nu$ with $c_X(\nu) = x$. For a point $x$ of a scheme, $\overline{\{x\}}$ is its closure.

### The two forms of K1

**Definition 12.14.1 (the notions of the model form).** Let $\mathcal{X}$ and $\mathcal{U}$ be Zariski models of $K/k$, let $F \subseteq K$ be a finite set, and let $\nu$ and $\mu$ be valuations.

1. $\mathcal{U}$ is *regular* if $A_P$ is a regular local ring for each chart $A \in \mathcal{U}$ and each prime $P$ of $A$.
2. $\mathcal{U}$ *has its local rings in* $\mathcal{X}$ if for each chart $D \in \mathcal{U}$ and each $\nu$ with $D \subseteq \mathcal{O}_\nu$ there is a chart $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$ and $C_\nu = D_\nu$.
3. Let $A$ be an affine model with $A \subseteq \mathcal{O}_\nu$. The set $F$ is *principal at the center of $\nu$ on $A$* if there is $f \in F$ with $f \ne 0$ and $g/f \in A_\nu$ for each $g \in F$.
4. The center of $\nu$ on $\mathcal{X}$ *specializes* the center of $\mu$ if there are charts $C, C' \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$, $C' \subseteq \mathcal{O}_\mu$ and $C_\nu \subseteq C'_\mu$.
5. The valuation $\nu$ lies in the *non-principal closure* of $(\mathcal{U}, \mathcal{X}, F)$ if there are a valuation $\mu$ and a chart $A \in \mathcal{U}$ with $A \subseteq \mathcal{O}_\mu$, such that $F$ is not principal at the center of $\mu$ on $A$, and such that the center of $\nu$ on $\mathcal{X}$ specializes the center of $\mu$.

Lean: part 1 is `Singularity.T8Statements.IsRegularModel`, part 2 is `Singularity.T8Reductions.HasLocalRingsIn`, part 3 is `Singularity.T8CompactnessIdeal.IsPrincipalAtCenter`, part 4 is `Singularity.T8FundamentalRoute.CenterSpecializes`, and part 5 is `Singularity.T8RemovalModel.IsInNonPrincipalClosure`.

Part 3 depends only on the ring $A_\nu$. If $A$ and $A'$ are charts of one Zariski model and both lie in $\mathcal{O}_\nu$, then $A_\nu = A'_\nu$ (Definition 12.2.14), so the condition holds for $A$ if and only if it holds for $A'$. For a point $u$ of a model $U$ we say that $F$ is *principal at* $u$ if there is $f \in F$ with $f \ne 0$ and $g/f \in \mathcal{O}_{U,u}$ for each $g \in F$.

**Definition 12.14.2 (the scheme form and the model form of K1).** Let $k$ be a field.

1. The *scheme form* $\mathrm{K1}(k)$. Let $U$ be a regular scheme, separated and of finite type over $k$, of dimension at most 4, and let $I \subseteq \mathcal{O}_U$ be a coherent ideal such that $V(I)$ contains no nonempty open subset of $U$. Let $U^{\rm inv}$ be the set of the points $u$ where $I$ is *invertible*, that is, where $I_u$ is generated by one nonzerodivisor of $\mathcal{O}_{U,u}$. Then there is a morphism $\sigma \colon W \to U$ such that $W$ is regular, $\sigma$ is proper and surjective, $\sigma$ is an isomorphism over $U^{\rm inv}$, the set $\sigma^{-1}(U^{\rm inv})$ is dense in $W$, and $I \mathcal{O}_W$ is invertible at each point of $W$.
2. Let $K/k$ be a function field. The *model form* $\mathrm{K1}^{\rm mod}(k, K)$. Let $\mathcal{X}$ be a complete normal Zariski model, let $\mathcal{U}$ be a regular Zariski model with its local rings in $\mathcal{X}$, and let $F \subseteq K$ be a finite set with a nonzero element. Then there is a complete normal Zariski model $\mathcal{W}$ that dominates $\mathcal{X}$ (Remark 12.2.17) with two properties. First, if $\nu$ has a center on $\mathcal{U}$, then $\nu$ has a regular center on $\mathcal{W}$, and $F$ is principal at the center of $\nu$ on each chart $C \in \mathcal{W}$ with $C \subseteq \mathcal{O}_\nu$. Second, if $\nu$ is not in the non-principal closure of $(\mathcal{U}, \mathcal{X}, F)$, then $C_\nu = D_\nu$ for each $C \in \mathcal{W}$ and each $D \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$ and $D \subseteq \mathcal{O}_\nu$.

Lean: part 1 is `Singularity.WeakPrincipalizationFour`, with the conclusion `Singularity.IsWeakPrincipalization`. Part 2 is `Singularity.T8RemovalModel.WeakPrincipalizationFourModel`.

The scheme form is the Lean form of K1. It differs from Definition 12.7.10, part 1, in three ways. The scheme $U$ need only be separated, and not quasi-projective. The morphism $\sigma$ need only be proper and surjective, and not projective and birational. The ideal is asked to vanish on no nonempty open set. If $U$ is integral, this means $I \ne 0$. On a regular variety, $U^{\rm inv} = U \setminus V(I')$ in the notation of Lemma 12.7.9, so $U^{\rm inv}$ is open.

In the model form, $\mathcal{X}$ plays the role of $V_2$ in Step 5 of the proof of Theorem 12.7.13, and $\mathcal{U}$ plays the role of the regular open set $\tilde U_2$. The first property says that $\mathcal{W}$ is regular over $\mathcal{U}$ and makes $F$ principal there. The second property says that $\mathcal{W} \to \mathcal{X}$ is an isomorphism outside the closure of the set of the points of $\mathcal{U}$ where $F$ is not principal. We make these two readings precise below.

### The dictionary between models and varieties

**Proposition 12.14.3 (the variety of a Zariski model).** Let $\mathcal{M} = \{A_1, \dots, A_m\}$ be a Zariski model of $K/k$, and put $X_i = \operatorname{Spec} A_i$.

1. For each $i$ and $j$ the set $O_{ij} = \{P \in X_i : A_j \subseteq (A_i)_P\}$ is open in $X_i$. The inclusion $A_i \subseteq A_iA_j$ gives an isomorphism of $\operatorname{Spec}(A_iA_j)$ onto the open subscheme $O_{ij}$ of $X_i$, and $(A_iA_j)_Q = (A_i)_{Q \cap A_i}$ for each prime $Q$ of $A_iA_j$.
2. The schemes $X_i$ glue along the isomorphisms $O_{ij} \cong \operatorname{Spec}(A_iA_j) \cong O_{ji}$ to a model $X_{\mathcal{M}}$ of $K/k$. The sets $X_i$ are affine open subsets that cover $X_{\mathcal{M}}$, the ring of sections over $X_i$ is $A_i$ inside $K$, and the local ring at the point $P \in X_i$ is $(A_i)_P$.
3. Let $X$ be a model, and let $\mathcal{M}$ come from a cover of $X$ by nonempty affine open sets $U_i = \operatorname{Spec} A_i$, as in Proposition 12.2.15. Then the inclusions $X_i = U_i \subseteq X$ glue to an isomorphism $X_{\mathcal{M}} \to X$ that induces the identity of $K$.

Lean: parts 1 and 2 are formal for charts that are finitely generated over $k$. The file `Singularity/Valuation/T8ModelGlue.lean` (pull request #784) defines the overlap $O_{ij}$ as `Singularity.T8ModelGlue.overlap`, proves that it is open (`isOpen_overlap`), and proves that for two charts of a model it is the set of part 1 (`overlap_eq_of_isModel`). The file `Singularity/Valuation/T8ModelSchemeGlue.lean` (pull request #788) gives the isomorphism $O_{ij} \cong O_{ji}$ of open subschemes through the join $A_iA_j$ (`Singularity.T8ModelSchemeGlue.overlapIso`). The file `Singularity/Valuation/T8ModelSchemeData.lean` (pull request #790) proves the cocycle condition and builds the glued scheme `Singularity.T8ModelSchemeData.modelScheme`. The file `Singularity/Valuation/T8ModelSchemeSeparated.lean` (pull request #795) proves that $X_{\mathcal{M}}$ is a model of $K/k$. The theorem `Singularity.T8ModelSchemeSeparated.isSeparated_modelToSpec` says that $X_{\mathcal{M}}$ is separated over $k$, `isVariety_modelScheme` says that it is a variety over $k$, `isIntegral_modelScheme` says that it is integral, and `modelFunctionFieldEquiv` identifies its function field with $K$. Part 3 is not in Lean.

Status: proved here. [ZS2, Chapter VI, Section 17] gives the same result in the language of local rings.

*Proof.* Part 1. Let $Q$ be a prime of $A_iA_j$ and put $P = Q \cap A_i$. By Volume 3, Theorem 1.3.2, a valuation $\nu$ dominates $(A_iA_j)_Q$. Then $A_i \subseteq \mathcal{O}_\nu$, $A_j \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_\nu \cap A_iA_j = Q$, so $\mathfrak{m}_\nu \cap A_i = P$ and $(A_i)_\nu = (A_i)_P$. The separation condition gives $A_j \subseteq (A_i)_P$. Lemma 12.2.12, applied to the affine model $A_i$, its prime $P$ and the affine model $A_j \subseteq (A_i)_P$, gives $s \in A_i \setminus P$ with $A_j \subseteq (A_i)_s$. Then $A_i \subseteq A_iA_j \subseteq (A_i)_s$, so $(A_iA_j)_s = (A_i)_s$, and $s \notin Q$. So the morphism $\phi \colon \operatorname{Spec}(A_iA_j) \to X_i$ maps the open neighborhood $D(s)$ of $Q$ isomorphically onto the open set $D(s)$ of $X_i$. In particular $(A_iA_j)_Q = (A_i)_P$. If two primes $Q$ and $Q'$ of $A_iA_j$ have the same image $P$, then $(A_iA_j)_Q = (A_i)_P = (A_iA_j)_{Q'}$, and $Q = Q(A_iA_j)_Q \cap A_iA_j = Q'$. So $\phi$ is injective. An injective morphism that is a local isomorphism is an open immersion. Its image is $O_{ij}$. Indeed, if $P = Q \cap A_i$, then $A_j \subseteq (A_iA_j)_Q = (A_i)_P$. Conversely, if $A_j \subseteq (A_i)_P$, then $A_iA_j \subseteq (A_i)_P$, and $Q = P(A_i)_P \cap A_iA_j$ is a prime of $A_iA_j$ with $Q \cap A_i = P$. So $O_{ij}$ is open.

Part 2. Let $\varphi_{ij} \colon O_{ij} \to O_{ji}$ be the inverse of the isomorphism $\operatorname{Spec}(A_iA_j) \to O_{ij}$ of part 1, followed by the isomorphism $\operatorname{Spec}(A_jA_i) \to O_{ji}$. All the ring maps here are inclusions into $K$, so $\varphi_{ij}$ is a birational morphism of models, and $\varphi_{ii}$ is the identity. By part 1, if $\varphi_{ij}(P) = P'$, then $(A_i)_P = (A_j)_{P'}$. So $P \in O_{ik}$ if and only if $A_k \subseteq (A_i)_P = (A_j)_{P'}$, that is, if and only if $P' \in O_{jk}$. Thus $\varphi_{ij}(O_{ij} \cap O_{ik}) = O_{ji} \cap O_{jk}$. The open set $O_{ij} \cap O_{ik}$ contains the generic point $(0)$, so it is a model. The morphisms $\varphi_{ik}$ and $\varphi_{jk} \circ \varphi_{ij}$ from it to the model $X_k$ are birational, so they are equal by Lemma 12.2.11. This is the cocycle condition, and the gluing lemma [Har, Chapter II, Exercise 2.12] gives a scheme $X_{\mathcal{M}}$ covered by open subschemes isomorphic to the $X_i$, with $X_i \cap X_j = O_{ij}$.

The scheme $X_{\mathcal{M}}$ is of finite type over $k$, because finitely many spectra of finitely generated $k$-algebras cover it. It is reduced, because each $A_i$ is a domain. The generic points of the $X_i$ are identified with each other, because $\varphi_{ij}((0)) = (0)$. So each $X_i$ is an irreducible open set that contains one common point $\xi$, and the closure of $\xi$ contains each $X_i$. So $X_{\mathcal{M}}$ is irreducible, hence integral, with function field $(A_i)_{(0)} = K$. The gluing maps induce the identity of $K$, so this identification does not depend on $i$, and the ring of sections over $X_i$ is $A_i \subseteq K$. Last, $X_{\mathcal{M}}$ is separated. Let $\Delta$ be its diagonal. The open sets $X_i \times_k X_j = \operatorname{Spec}(A_i \otimes_k A_j)$ cover $X_{\mathcal{M}} \times_k X_{\mathcal{M}}$, and $\Delta^{-1}(X_i \times_k X_j) = X_i \cap X_j = O_{ij} \cong \operatorname{Spec}(A_iA_j)$. On this set $\Delta$ is given by the ring map $A_i \otimes_k A_j \to A_iA_j$, $a \otimes b \mapsto ab$, because the two projections are given by the inclusions of $A_i$ and $A_j$ into $A_iA_j$. This map is surjective, so the restriction of $\Delta$ is a closed immersion. To be a closed immersion is local on the target, so $\Delta$ is a closed immersion. Thus $X_{\mathcal{M}}$ is a model.

Part 3. Let $\iota_i \colon X_i \to X$ be the inclusion. By Lemma 12.2.4, $U_i \cap U_j = \operatorname{Spec}(A_iA_j)$, and its points are the points of $U_i$ whose local ring contains $A_j$, that is, the set $O_{ij}$. On $O_{ij}$ the morphisms $\iota_i$ and $\iota_j \circ \varphi_{ij}$ are birational morphisms to $X$, so they are equal by Lemma 12.2.11. So the $\iota_i$ glue to a birational morphism $\iota \colon X_{\mathcal{M}} \to X$. It is surjective, because the $U_i$ cover $X$. It is injective: two points with the same image have the same local ring, and they are equal by Proposition 12.2.15, part 2, applied to $X_{\mathcal{M}}$ and its cover by the $X_i$. On each $X_i$ the morphism $\iota$ is an open immersion. A bijective morphism that is an open immersion on each set of an open cover is an isomorphism. $\square$

**Lemma 12.14.4 (specialization and local rings).** Let $X$ be a model of $K/k$ and let $x, y \in X$. Then $\mathcal{O}_{X,x} \subseteq \mathcal{O}_{X,y}$ if and only if $x \in \overline{\{y\}}$.

Lean: this statement is not in Lean. `Singularity.T8FundamentalRoute.CenterSpecializes` uses the inclusion of local rings as its definition.

Status: proved here.

*Proof.* Let $x \in \overline{\{y\}}$, and let $\operatorname{Spec} A$ be an affine open neighborhood of $x$. It contains $y$, because each open set that contains $x$ contains each point whose closure contains $x$. If $P_x$ and $P_y$ are the primes of $x$ and $y$, then $P_y \subseteq P_x$, so $A_{P_x} \subseteq A_{P_y}$.

Conversely, let $\mathcal{O}_{X,x} \subseteq \mathcal{O}_{X,y}$, and let $\operatorname{Spec} A$ be an affine open neighborhood of $x$ with prime $P_x$. Put $\mathfrak{p} = \mathfrak{m}_{X,y} \cap A$, a prime of $A$. Each $s \in A \setminus P_x$ is a unit of $\mathcal{O}_{X,x}$, hence of $\mathcal{O}_{X,y}$, so $s \notin \mathfrak{p}$. Thus $\mathfrak{p} \subseteq P_x$, and $\mathfrak{p}$ is a point $y'$ of $\operatorname{Spec} A$ with $x \in \overline{\{y'\}}$. Each element of $A \setminus \mathfrak{p}$ is a unit of $\mathcal{O}_{X,y}$, so $\mathcal{O}_{X,y'} = A_{\mathfrak{p}} \subseteq \mathcal{O}_{X,y}$, and $\mathfrak{m}_{X,y} \cap A_{\mathfrak{p}} = \mathfrak{p} A_{\mathfrak{p}}$ as in the proof of Lemma 12.2.3. So $\mathcal{O}_{X,y}$ dominates $\mathcal{O}_{X,y'}$. A valuation $\nu$ dominates $\mathcal{O}_{X,y}$ (Volume 3, Theorem 1.3.2), so it dominates $\mathcal{O}_{X,y'}$ too. Then $y$ and $y'$ are centers of $\nu$ on $X$, and $y = y'$ by Proposition 12.2.5. So $x \in \overline{\{y\}}$. $\square$

The separation of $X$ is used in the last step. Exercise 2 shows that the lemma fails for the line with a doubled origin.

**Proposition 12.14.5 (the dictionary).** Let $\mathcal{M}$, $\mathcal{U}$ and $\mathcal{W}$ be Zariski models of $K/k$, with the models $X_{\mathcal{M}}$, $X_{\mathcal{U}}$ and $X_{\mathcal{W}}$ of Proposition 12.14.3.

1. The local rings of $X_{\mathcal{M}}$ are the points of $\mathcal{M}$. A valuation $\nu$ has a center on $\mathcal{M}$ if and only if it has a center on $X_{\mathcal{M}}$. In this case $\mathcal{O}_{X_{\mathcal{M}}, c(\nu)} = A_\nu$ for each chart $A \in \mathcal{M}$ with $A \subseteq \mathcal{O}_\nu$, where $c(\nu)$ is the center on $X_{\mathcal{M}}$.
2. $\mathcal{M}$ is complete if and only if $X_{\mathcal{M}}$ is proper over $k$. It is normal if and only if $X_{\mathcal{M}}$ is normal. It is regular if and only if $X_{\mathcal{M}}$ is regular.
3. $\mathcal{U}$ has its local rings in $\mathcal{M}$ if and only if there is an open immersion $j \colon X_{\mathcal{U}} \to X_{\mathcal{M}}$ that induces the identity of $K$. Such a $j$ is unique, and $\mathcal{O}_{X_{\mathcal{M}}, j(y)} = \mathcal{O}_{X_{\mathcal{U}}, y}$ for each $y$.
4. $\mathcal{W}$ dominates $\mathcal{M}$ if and only if there is a birational morphism $X_{\mathcal{W}} \to X_{\mathcal{M}}$.
5. Let $\nu$ and $\mu$ have centers $x$ and $y$ on $X_{\mathcal{M}}$. The center of $\nu$ on $\mathcal{M}$ specializes the center of $\mu$ if and only if $x \in \overline{\{y\}}$.

Lean: the notions of the Lean statement are the Zariski forms of these properties (Definition 12.14.1 and Remark 12.2.17). Two parts are formal. For part 1, `Singularity.T8ModelSchemeData.range_modelLocalRing` says that the local rings of `modelScheme` are the local rings of the model, and `Singularity.T8ModelScheme.stalkCenterEquivCenterLocalSubalgebra` (pull request #781) says that on a chart the stalk at the center of $\nu$ is $A_\nu$. For the regular case of part 2, `Singularity.T8ModelSchemeData.isRegularScheme_modelScheme_iff` says that `modelScheme` is regular if and only if the model is regular. For the complete case of part 2, `Singularity.T8ModelSchemeProper.isProper_modelToSpec_iff` (pull request #801) says that $X_{\mathcal{M}}$ is proper over $k$ if and only if the model is complete. The proof uses the valuative criterion of properness. For the normal case of part 2, `Singularity.T8ModelSchemeNormal.isNormalScheme_modelScheme_iff` (pull request #803) says that $X_{\mathcal{M}}$ is normal if and only if each chart is integrally closed. Mathlib has no notion of a normal scheme, so this file defines one: each stalk is an integrally closed domain. The other parts are not in Lean.

Status: proved here, except that part 2 uses Theorem 12.2.10, part 2, which is cited, for the direction from complete to proper.

*Proof.* By Proposition 12.14.3, part 2, the sets $\operatorname{Spec} A$ for $A \in \mathcal{M}$ are affine open sets that cover $X_{\mathcal{M}}$, with rings $A$. So Proposition 12.2.15 applies to $X_{\mathcal{M}}$ and $\mathcal{M}$.

Part 1. The first claim is Proposition 12.2.15, part 2. A valuation has a center on $X_{\mathcal{M}}$ if and only if it has a center on some $\operatorname{Spec} A$, that is, if and only if $A \subseteq \mathcal{O}_\nu$ for some $A \in \mathcal{M}$ (Lemma 12.2.3). If $A \subseteq \mathcal{O}_\nu$, the center lies in $\operatorname{Spec} A$, and its local ring is $A_\nu$.

Part 2. The first two claims are Proposition 12.2.15, parts 3 and 4. The local rings of $X_{\mathcal{M}}$ are the rings $A_P$, so the third claim holds.

Part 3. Assume that $\mathcal{U}$ has its local rings in $\mathcal{M}$. Let $y \in X_{\mathcal{U}}$, in the chart $\operatorname{Spec} D$ with prime $Q$. A valuation $\nu$ dominates $D_Q$, so $D \subseteq \mathcal{O}_\nu$ and $D_\nu = D_Q$. The hypothesis gives $C \in \mathcal{M}$ with $C \subseteq \mathcal{O}_\nu$ and $C_\nu = D_\nu$. By part 1, $C_\nu$ is the local ring of $X_{\mathcal{M}}$ at $c_{X_{\mathcal{M}}}(\nu)$. So $\mathcal{O}_{X_{\mathcal{U}},y}$ is equal to a local ring of $X_{\mathcal{M}}$, and in particular it dominates it. Proposition 12.2.13 gives a birational morphism $j \colon X_{\mathcal{U}} \to X_{\mathcal{M}}$, and $j(y)$ is the only point whose local ring is dominated by $\mathcal{O}_{X_{\mathcal{U}},y}$. So $\mathcal{O}_{X_{\mathcal{M}},j(y)} = \mathcal{O}_{X_{\mathcal{U}},y}$. The map $j$ is injective, by Proposition 12.2.15, part 2, for $X_{\mathcal{U}}$. It is a local isomorphism. Indeed, let $x = j(y)$, let $\operatorname{Spec} C \ni x$ be a chart of $X_{\mathcal{M}}$ with prime $P$, and let $\operatorname{Spec} B$ be an affine open neighborhood of $y$ in $j^{-1}(\operatorname{Spec} C)$, with prime $Q$. Then $C \subseteq B$ and $B_Q = C_P$, so $Q \cap C = P$. Lemma 12.2.12 gives $s \in C \setminus P$ with $B \subseteq C_s$. Then $C \subseteq B \subseteq C_s$, so $B_s = C_s$, and $s \notin Q$. So $j$ maps the neighborhood $D(s)$ of $y$ in $\operatorname{Spec} B$ isomorphically onto the open set $D(s)$ of $\operatorname{Spec} C$. An injective local isomorphism is an open immersion.

Conversely, let $j$ be an open immersion that induces the identity of $K$. It is birational, so $\mathcal{O}_{X_{\mathcal{M}}, j(y)} \subseteq \mathcal{O}_{X_{\mathcal{U}}, y}$, and the two rings are equal because $j$ is an open immersion. Let $D \in \mathcal{U}$ and $D \subseteq \mathcal{O}_\nu$, let $y$ be the center of $\nu$ on $\operatorname{Spec} D$, and let $C \in \mathcal{M}$ be a chart with $j(y) \in \operatorname{Spec} C$. Then $\mathcal{O}_\nu$ dominates $D_\nu = \mathcal{O}_{X_{\mathcal{M}}, j(y)} = C_P$, where $P$ is the prime of $j(y)$. So $C \subseteq \mathcal{O}_\nu$, $\mathfrak{m}_\nu \cap C = P$, and $C_\nu = C_P = D_\nu$. The uniqueness of $j$ is Lemma 12.2.11.

Part 4. This is Remark 12.2.17 with Proposition 12.2.13.

Part 5. Let $C, C' \in \mathcal{M}$ with $C \subseteq \mathcal{O}_\nu$ and $C' \subseteq \mathcal{O}_\mu$. By part 1, $C_\nu = \mathcal{O}_{X_{\mathcal{M}},x}$ and $C'_\mu = \mathcal{O}_{X_{\mathcal{M}},y}$, whatever the choice of $C$ and $C'$. So the condition of Definition 12.14.1, part 4, says that $\mathcal{O}_{X_{\mathcal{M}},x} \subseteq \mathcal{O}_{X_{\mathcal{M}},y}$. Lemma 12.14.4 ends the proof. $\square$

By Proposition 12.14.3, part 3, the two directions are inverse to each other. A model gives a Zariski model by an affine open cover, and the Zariski model gives the model back. Different covers give different Zariski models with the same points, and their models are isomorphic over $K$ (Exercise 1).

### The twist

The scheme form of K1 takes an ideal sheaf $I \subseteq \mathcal{O}_U$. The model form takes a finite set $F \subseteq K$, and its elements can have poles on $U$. On an affine $U = \operatorname{Spec} A$ one would like to multiply $F$ by a common denominator $d \in A$. Such a $d$ need not exist on a model that is not affine, because a model can have few global functions (Example 12.14.7). We twist by a divisor instead.

**Lemma 12.14.6 (the polar divisor and the twist).** Let $U$ be a regular model of $K/k$, and let $F \subseteq K$ be a finite set with a nonzero element. For each prime divisor $Y$ of $U$, the local ring of $U$ at the generic point of $Y$ is regular of dimension 1, hence a discrete valuation ring, with valuation $v_Y$. Put $e_Y = \max(0, \max\{-v_Y(f) : f \in F, f \ne 0\})$.

1. Only finitely many $e_Y$ are not zero. So $E = \sum_Y e_Y Y$ is an effective Weil divisor, the *polar divisor* of $F$. It is a Cartier divisor: each point $u$ has an open neighborhood $U_u$ and an element $e \in \mathcal{O}_U(U_u)$, $e \ne 0$, whose divisor on $U_u$ is $E|_{U_u}$.
2. There is a unique coherent ideal $I \subseteq \mathcal{O}_U$ such that $I_u = e_u F \mathcal{O}_{U,u}$ for each $u \in U$, where $e_u \in \mathcal{O}_{U,u}$ is a local equation of $E$ at $u$. In particular $e_u F \subseteq \mathcal{O}_{U,u}$. We write $I = \mathcal{O}_U(-E) F$.
3. $I \ne 0$, and $V(I)$ contains no nonempty open subset of $U$.
4. If $U = \operatorname{Spec} A$ and $E = \operatorname{div}(d)$ for some $d \in A$, then $dF \subseteq A$ and $I$ is the ideal $dFA$. So $d$ is a common denominator of $F$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Part 1. Each nonzero $f \in K$ has $v_Y(f) \ne 0$ for only finitely many $Y$ [Har, Chapter II, Lemma 6.1], and $F$ is finite. The local rings of $U$ are regular, hence factorial [Mat, Theorem 20.3]. So each Weil divisor on $U$ is locally principal [Har, Chapter II, Proposition 6.11]: each $u$ has a neighborhood on which $E = \operatorname{div}(e)$ for some $e \in K$, $e \ne 0$. The divisor $E$ is effective, so $v_Y(e) \ge 0$ for each prime divisor $Y$ through $u$. The ring $\mathcal{O}_{U,u}$ is a normal Noetherian domain, so it is the intersection of its localizations at the primes of height 1 [Mat, Theorem 11.5]. These localizations are the rings of the $v_Y$ with $u \in Y$. So $e \in \mathcal{O}_{U,u}$, and $e$ is a section over a smaller neighborhood.

Part 2. Cover $U$ by affine open sets $\operatorname{Spec} A$ on which $E = \operatorname{div}(e)$ with $e \in A$. Let $f \in F$ with $f \ne 0$, and let $Y$ be a prime divisor that meets $\operatorname{Spec} A$. Then $v_Y(ef) = e_Y + v_Y(f) \ge 0$. The ring $A$ is a normal Noetherian domain, so $ef \in A$ [Mat, Theorem 11.5]. Let $I_A \subseteq A$ be the ideal generated by $eF$. If $e'$ is another local equation on an open set $\operatorname{Spec} A'$, then $\operatorname{div}(e/e') = 0$ on the intersection, so $e/e'$ is a unit there, by the same theorem. So the ideals $I_A$ and $I_{A'}$ agree on the intersection, and they glue to a coherent ideal $I$ with $I_u = e_u F \mathcal{O}_{U,u}$. A coherent ideal is determined by its stalks, so $I$ is unique.

Part 3. At the generic point $\eta$ of $U$ we have $I_\eta = e F K = K$, because $F$ has a nonzero element. So $\eta \notin V(I)$. Each nonempty open subset of $U$ contains $\eta$, because $U$ is irreducible.

Part 4. If $E = \operatorname{div}(d)$ on all of $U$ with $d \in A$, then $d$ is a local equation of $E$ at each point, and part 2 gives $dF \subseteq A$ and $I = dFA$. $\square$

**Example 12.14.7 (the twist on the projective plane).** Let $K = k(x, y)$ and $U = \mathbb{P}^2_k$ with homogeneous coordinates $X_0, X_1, X_2$, where $x = X_1/X_0$ and $y = X_2/X_0$. Let $F = \{x, y\}$. The elements $x$ and $y$ have a pole of order 1 along the line $L_\infty = \{X_0 = 0\}$ and no other pole. So $E = L_\infty$. On the chart $X_0 \ne 0$, with ring $k[x, y]$, a local equation of $E$ is $1$, and $I = (x, y)$. On the chart $X_1 \ne 0$, with ring $k[u, w]$ where $u = 1/x$ and $w = y/x$, a local equation of $E$ is $u$, and $I = (ux, uy) = (1, w)$ is the unit ideal. In the same way $I$ is the unit ideal on the chart $X_2 \ne 0$. So $I$ is the ideal of the point $o = (1:0:0)$, and $F$ is principal at each point except $o$. The ring $\mathcal{O}(\mathbb{P}^2_k)$ is $k$, so no nonzero global function is a common denominator of $F$. Exercise 5 treats $F = \{1, x\}$.

### The Nakayama step

**Lemma 12.14.8 (one generator suffices).** Let $R$ be a local ring, and let $F \subseteq R$ be a finite nonempty set. If the ideal $(F)$ is principal, $(F) = gR$, then there is $f \in F$ with $fR = gR$. If $g$ is a nonzerodivisor, then so is this $f$.

Lean: `Singularity.T8PrincipalGenerator.exists_mem_associated_of_span_eq_span_singleton` and `Singularity.T8PrincipalGenerator.exists_mem_span_singleton_eq_of_isPrincipal`. The form for an invertible ideal is `Singularity.T8PrincipalGenerator.exists_mem_span_singleton_eq_of_isInvertibleAt`.

Status: proved here.

*Proof.* Let $\mathfrak{m}$ be the maximal ideal of $R$. For each $f \in F$ write $f = a_f g$ with $a_f \in R$, because $f \in gR$. Write $g = \sum_{f \in F} b_f f$ with $b_f \in R$, because $g \in (F)$. Then $g = \sum_f b_f a_f g$, so $g (1 - \sum_f b_f a_f) = 0$. If no $a_f$ is a unit, then all $a_f$ lie in $\mathfrak{m}$, so $1 - \sum_f b_f a_f$ is a unit, and $g = 0$. Then $F \subseteq gR = 0$, and each $f \in F$ satisfies $fR = 0 = gR$. Otherwise some $a_f$ is a unit, and $f = a_f g$ gives $fR = gR$. In both cases $f$ and $g$ differ by a unit factor, so $f$ is a nonzerodivisor if $g$ is one. $\square$

The lemma fails for a ring that is not local (Exercise 4). The model form needs the generator inside $F$, because Definition 12.14.1, part 3, asks for $f \in F$.

**Corollary 12.14.9 (invertible means principal at the point).** Let $R$ be a local domain with fraction field $K$, let $F \subseteq K$ be a finite set with a nonzero element, and let $d \in R$, $d \ne 0$, with $dF \subseteq R$. These conditions are equivalent.

1. The ideal $dFR$ of $R$ is invertible, that is, it is generated by one nonzerodivisor.
2. $FR = hR$ for some $h \in K$ with $h \ne 0$.
3. There is $f \in F$ with $f \ne 0$ and $g/f \in R$ for each $g \in F$.

In particular, let $U$, $F$, $E$ and $I = \mathcal{O}_U(-E)F$ be as in Lemma 12.14.6. Then $I$ is invertible at $u \in U$ if and only if $F$ is principal at $u$. The set $N$ of the points where $F$ is not principal is closed in $U$, and it does not contain the generic point of $U$. If $\nu$ has its center at $u$ on a chart $A$ of a Zariski model of $U$, then $F$ is principal at the center of $\nu$ on $A$ if and only if $u \notin N$.

Lean: `Singularity.T8PrincipalGenerator.isPrincipalAtCenter_iff_isInvertibleAt`, and `Singularity.T8PrincipalGenerator.isPrincipalAtCenter_of_isInvertibleAt` for one direction. Both are the case $F \subseteq A \subseteq \mathcal{O}_\nu$, $R = A_\nu$ and $d = 1$. The case of a set $F$ with poles and a common denominator $d \in A$ is `Singularity.T8PrincipalPoles.isPrincipalAtCenter_iff_isInvertibleAt_mul` (pull request #803), and `Singularity.T8PrincipalPoles.exists_ne_zero_mul_mem` gives such a $d$ when $K$ is the fraction field of $A$.

Status: proved here.

*Proof.* Condition 3 gives condition 1: $dFR = dfR$, because $g = (g/f) f$ for each $g \in F$, and $df \ne 0$ is a nonzerodivisor of the domain $R$. Condition 1 gives condition 2: if $dFR = gR$ with $g \ne 0$, then $FR = (g/d)R$. Condition 2 gives condition 3: the ideal $dFR = dhR$ of $R$ is principal and generated by the finite set $dF$, which is not empty. Lemma 12.14.8 gives $f \in F$ with $dfR = dhR$. Then $fR = hR \supseteq FR$, so $g/f \in R$ for each $g \in F$, and $f \ne 0$ because $h \ne 0$.

For the second paragraph, apply the equivalence to $R = \mathcal{O}_{U,u}$ and to a local equation $d = e_u$ of $E$ at $u$. Then $I_u = e_u F \mathcal{O}_{U,u}$, so condition 1 says that $I$ is invertible at $u$, and condition 3 says that $F$ is principal at $u$. The invertible locus of $I$ is open, and it is $U \setminus V(I')$ by Lemma 12.7.9. So $N = V(I')$ is closed. At the generic point, $I_\eta = K$ is invertible. For the last claim, $A_\nu = \mathcal{O}_{U,u}$ by Proposition 12.14.5, part 1. $\square$

Lemma 12.7.9 also shows that $N$ has codimension at least 2 in $U$. We use this only in Exercise 6.

### Gluing and relative Nagata

From now on in this subsection we fix the data of the model form. Let $\mathcal{X}$ be a complete normal Zariski model, let $\mathcal{U}$ be a regular Zariski model with its local rings in $\mathcal{X}$, and let $F \subseteq K$ be a finite set with a nonzero element. Put $X = X_{\mathcal{X}}$ and $U = X_{\mathcal{U}}$. By Proposition 12.14.5, $X$ is a proper normal model, $U$ is a regular model, and there is an open immersion $U \to X$ that induces the identity of $K$. We identify $U$ with its image, an open subset of $X$. Let $I = \mathcal{O}_U(-E)F$ be the ideal of Lemma 12.14.6, let $N \subseteq U$ be the closed set of Corollary 12.14.9, and let $Z$ be the closure of $N$ in $X$. Then $Z \cap U = N$, because $N$ is closed in $U$.

**Lemma 12.14.10 (the non-principal closure).** In this setting, let $\nu$ be a valuation. Then $\nu$ lies in the non-principal closure of $(\mathcal{U}, \mathcal{X}, F)$ if and only if $c_X(\nu) \in Z$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* The model $X$ is proper, so $c_X(\nu)$ exists (Proposition 12.2.8, part 1). Let $\mu$ be a valuation with a center on $\mathcal{U}$. Its center $y$ on $U$ is also its center on $X$, because $\mathcal{O}_{U,y} = \mathcal{O}_{X,y}$. By Corollary 12.14.9, $F$ is principal at the center of $\mu$ on a chart $A \in \mathcal{U}$ with $A \subseteq \mathcal{O}_\mu$ if and only if $y \notin N$. By Proposition 12.14.5, part 5, the center of $\nu$ on $\mathcal{X}$ specializes the center of $\mu$ if and only if $c_X(\nu) \in \overline{\{y\}}$.

So $\nu$ lies in the non-principal closure if and only if $c_X(\nu) \in \overline{\{y\}}$ for some $y \in N$ that is the center of a valuation. Each $y \in N$ is the center of a valuation (Volume 3, Theorem 1.3.2). It remains to show that $Z$ is the union of the sets $\overline{\{y\}}$ for $y \in N$. Each of these sets lies in $Z$. Conversely, $U$ is a Noetherian space and $N$ is closed in $U$, so $N$ has finitely many irreducible components, with generic points $\eta_1, \dots, \eta_r$ in $N$. The closure in $X$ of a component is $\overline{\{\eta_i\}}$, and the closure of a finite union is the union of the closures. So $Z = \overline{\{\eta_1\}} \cup \dots \cup \overline{\{\eta_r\}}$. This is Exercise 12.7.9. $\square$

**Proposition 12.14.11 (gluing and compactification).** In this setting, let $\sigma \colon W_U \to U$ be a morphism as in the conclusion of $\mathrm{K1}(k)$ for the ideal $I$. Then there are a proper normal model $W$ of $K/k$ and a proper birational morphism $\rho \colon W \to X$ such that:

1. there is an isomorphism $\rho^{-1}(U) \cong W_U$ under which $\rho$ restricts to $\sigma$;
2. $\rho$ is an isomorphism over $X \setminus Z$.

Lean: this statement is not in Lean. Mathlib has no compactification theorem of Nagata.

Status: proved here, given the compactification theorem of Nagata in its relative form [Stacks, Tag 0F41].

*Proof.* Step 1 ($W_U$ is a model). The set $U^{\rm inv} = U \setminus N$ is open and contains the generic point of $U$ (Corollary 12.14.9). So it is irreducible. The open set $\sigma^{-1}(U \setminus N)$ is isomorphic to $U \setminus N$, so it is irreducible, and it is dense in $W_U$. So $W_U$ is irreducible. Its local rings are regular, hence domains, so $W_U$ is reduced and integral. The morphism $\sigma$ is proper, so $W_U$ is separated and of finite type over $k$. The generic point of $W_U$ lies in the dense open set $\sigma^{-1}(U \setminus N)$, so $\sigma$ maps it to the generic point of $U$, and $\sigma$ identifies the function field of $W_U$ with $K$. So $W_U$ is a model, and $\sigma$ is birational. Only the density clause of K1 is used here. The surjectivity of $\sigma$ is not used in this section.

Step 2 (gluing). Put $O = X \setminus Z$, an open subset of $X$. Since $Z \cap U = N$, we have $O \cap U = U \setminus N$. Put $X^\circ = U \cup O$, an open subset of $X$. Glue $W_U$ and $O$ along the open sets $\sigma^{-1}(U \setminus N) \subseteq W_U$ and $U \setminus N \subseteq O$, by the isomorphism $\sigma \colon \sigma^{-1}(U \setminus N) \to U \setminus N$ [Har, Chapter II, Exercise 2.12]. Call the result $W'$. The morphism $\sigma \colon W_U \to U \subseteq X^\circ$ and the inclusion $O \subseteq X^\circ$ agree on the common open set, so they glue to a morphism $\rho' \colon W' \to X^\circ$. The preimage of $U$ is $W_U$, because the points of $O$ over $U$ are the points of $U \setminus N$, which lie in $W_U$. The preimage of $O$ is $O \cup \sigma^{-1}(U \setminus N) = O$. So over $U$ the morphism $\rho'$ is $\sigma$, which is proper, and over $O$ it is the identity. Properness is local on the target [Har, Chapter II, Corollary 4.8], so $\rho'$ is proper. In particular $W'$ is separated, because $X^\circ$ is separated. This check is needed, because a scheme glued from two separated schemes need not be separated. The scheme $W'$ is of finite type over $k$ and reduced. It is irreducible, because its two irreducible open sets meet in the nonempty set $U \setminus N$. So $W'$ is a model, and $\rho'$ is birational.

Step 3 (compactification). The morphism $W' \to X^\circ \subseteq X$ is separated and of finite type, and $X$ is Noetherian. By the compactification theorem of Nagata in its relative form [Stacks, Tag 0F41], there is an open immersion $W' \to \bar W$ over $X$ with $\bar W \to X$ proper. Replace $\bar W$ by the closure of $W'$ with its reduced structure. This is a closed subscheme, so it is still proper over $X$. It contains $W'$ as a dense open subscheme, because $W'$ is reduced, so it is integral with function field $K$. Let $\bar W^\circ$ be the preimage of $X^\circ$ in $\bar W$. The inclusion $W' \to \bar W^\circ$ is a morphism over $X^\circ$ from a scheme that is proper over $X^\circ$ to a scheme that is separated over $X^\circ$. So it is proper [Har, Chapter II, Corollary 4.8], and its image $W'$ is closed in $\bar W^\circ$. The image is also open. The set $\bar W^\circ$ is a nonempty open subset of the irreducible space $\bar W$, so it is connected. So $\bar W^\circ = W'$.

Step 4 (normalization). Let $W \to \bar W$ be the normalization. It is finite (Volume 1, Theorem 2.4.7), hence proper, and $W$ is a normal model of $K/k$. Let $\rho \colon W \to X$ be the composite. It is proper and birational, and $W$ is proper over $k$, because $X$ is. The scheme $W'$ is normal: $W_U$ is regular, so its local rings are factorial [Mat, Theorem 20.3], hence integrally closed, and $O$ is an open subset of the normal model $X$. The normalization is an isomorphism over the normal open set $W' = \bar W^\circ$. So $\rho^{-1}(X^\circ) \cong W'$ over $X^\circ$. Over $U$ this is $\sigma \colon W_U \to U$, which is part 1. Over $O = X \setminus Z$ this is the identity of $O$, which is part 2. $\square$

The compactification is needed only for the points of $Z \setminus U$. These points lie in neither piece of $W'$: they are not in $U$, and they are removed from $O$. If $Z \subseteq U$, then $X^\circ = X$, the morphism $\rho'$ is already proper over $X$, and Steps 3 and 4 do nothing. This is the case in dimension 2 (Example 12.14.12 and Exercise 6). In dimension 3 and more, $Z \setminus U$ can be nonempty (Example 12.14.13). One cannot replace $O$ by $X \setminus N$ to avoid this, because $N$ need not be closed in $X$, and then $X \setminus N$ is not open.

**Example 12.14.12 (dimension 2: the blowup of a point).** Let $K = k(x, y)$, let $\mathcal{X}$ be the Zariski model of $X = \mathbb{P}^2_k$ with the charts $k[x, y]$, $k[1/x, y/x]$ and $k[1/y, x/y]$, and let $\mathcal{U} = \{k[x, y]\}$, so $U = \mathbb{A}^2_k$. The chart of $\mathcal{U}$ is a chart of $\mathcal{X}$, so $\mathcal{U}$ has its local rings in $\mathcal{X}$. Let $F = \{x, y\}$. The elements of $F$ have no pole on $U$, so $E = 0$ and $I = (x, y)$, the ideal of the origin $o$. So $N = \{o\}$, and $Z = \{o\}$, because $o$ is a closed point of $X$. The blowup $\sigma \colon W_U = \mathrm{Bl}_o \mathbb{A}^2_k \to \mathbb{A}^2_k$ satisfies the conclusion of $\mathrm{K1}(k)$. Its charts $k[x, y/x]$ and $k[x/y, y]$ are polynomial rings, $\sigma$ is projective and surjective and an isomorphism over $U \setminus \{o\}$, the exceptional curve is a divisor, so its complement is dense, and $I \mathcal{O}_{W_U}$ is generated by $x$ on the first chart and by $y$ on the second.

Here $Z \subseteq U$, so $X^\circ = X$, and the gluing of $W_U$ with $O = \mathbb{P}^2_k \setminus \{o\}$ is already proper over $X$. It is the blowup $\mathrm{Bl}_o \mathbb{P}^2_k$. The charts of $X$ that miss $o$ are the charts $k[1/x, y/x]$ and $k[1/y, x/y]$. So the Zariski model of the theorem is
$$\mathcal{W} = \{k[x, y/x],\ k[x/y, y],\ k[1/x, y/x],\ k[1/y, x/y]\}.$$
The valuations in the non-principal closure are the valuations with center $o$ on $X$, by Lemma 12.14.10. For the other valuations, $\mathcal{W}$ and $\mathcal{X}$ have the same local ring at the center.

**Example 12.14.13 (dimension 3: the compactification is needed).** Let $K = k(x, y, z)$, let $X = \mathbb{P}^3_k$ with homogeneous coordinates $X_0, \dots, X_3$, where $x = X_1/X_0$, $y = X_2/X_0$ and $z = X_3/X_0$, and let $U = \mathbb{A}^3_k = \operatorname{Spec} k[x, y, z]$. Let $\mathcal{X}$ be the Zariski model of the four standard charts and $\mathcal{U} = \{k[x, y, z]\}$. Let $F = \{x, y\}$. Then $E = 0$, $I = (x, y)$, and $N = L$ is the $z$-axis $\{x = y = 0\}$. Its closure in $X$ is the projective line $Z = \bar L = L \cup \{q\}$, where $q = (0:0:0:1)$. The point $q$ lies in $Z \setminus U$. On the chart $X_3 \ne 0$, with ring $k[a, b, c]$ where $a = 1/z$, $b = x/z$ and $c = y/z$, the line $\bar L$ is $\{b = c = 0\}$ and $q$ is the origin.

The blowup $\sigma \colon W_U = \mathrm{Bl}_L \mathbb{A}^3_k \to \mathbb{A}^3_k$, with the charts $k[x, y/x, z]$ and $k[x/y, y, z]$, satisfies the conclusion of $\mathrm{K1}(k)$. Step 2 of the proof of Proposition 12.14.11 glues $W_U$ with $O = \mathbb{P}^3_k \setminus \bar L$ to a model $W'$ that is proper over $X^\circ = \mathbb{P}^3_k \setminus \{q\}$. The model $W'$ is not complete. Let $\nu$ be a valuation with center $q$ on $X$. If $\nu$ had a center $w$ on $W'$, then $\rho'(w)$ would be a center of $\nu$ on $X$ (Proposition 12.2.8, part 2), so $\rho'(w) = q$, but $q \notin X^\circ$. So no affine cover of $W'$ is a complete Zariski model, and $W'$ cannot serve as $W$. Here a compactification is easy to see: $\bar W = \mathrm{Bl}_{\bar L} \mathbb{P}^3_k$ is projective over $X$. Over $U$ it is $\mathrm{Bl}_L \mathbb{A}^3_k$, because blowing up commutes with flat base change, in particular with the restriction to an open set [Stacks, Tag 0805]. Over $X \setminus \bar L$ it is an isomorphism. So the preimage of $X^\circ$ is $W'$. The blowup of a regular line in a regular threefold is regular [Har, Chapter II, Theorem 8.24], so $W = \bar W$. The fiber of $W$ over $q$ is a projective line, which $W'$ does not contain. Exercise 7 computes the center of one valuation on it.

### The bridge

**Theorem 12.14.14 (the bridge S5b).** Let $k$ be an algebraically closed field, and let $K/k$ be a function field with $\operatorname{trdeg}_k K = 4$. If the scheme form $\mathrm{K1}(k)$ holds, then the model form $\mathrm{K1}^{\rm mod}(k, K)$ holds.

Lean: `Singularity.T8RemovalModel.WeakPrincipalizationModelBridge`, box S5b of tamnd/singularity-lean#686. It is a named statement and it is not proved in Lean.

Status: proved here, given the cited results: the compactification theorem of Nagata [Stacks, Tag 0F41], Theorem 12.2.10, part 2, and the results of [Har] and [Mat] quoted in the proofs above.

*Proof.* Let $\mathcal{X}$, $\mathcal{U}$ and $F$ be as in Definition 12.14.2, part 2.

Step 1 (the dictionary). Let $X$, $U$, $I$, $N$ and $Z$ be as in the setting before Lemma 12.14.10. The model $X$ is proper and normal, $U$ is an open subset of $X$, and $U$ is a regular model. It is separated and of finite type over $k$. Its dimension is $\operatorname{trdeg}_k K = 4$ [Har, Chapter II, Exercise 3.20].

Step 2 (the twist). By Lemma 12.14.6, $I = \mathcal{O}_U(-E)F$ is a coherent ideal, and $V(I)$ contains no nonempty open subset of $U$. By Corollary 12.14.9, $U^{\rm inv} = U \setminus N$.

Step 3 (K1). The scheme form $\mathrm{K1}(k)$ applies to $U$ and $I$. It gives $\sigma \colon W_U \to U$ with $W_U$ regular, $\sigma$ proper and an isomorphism over $U \setminus N$, $\sigma^{-1}(U \setminus N)$ dense, and $I \mathcal{O}_{W_U}$ invertible at each point.

Step 4 (gluing and relative Nagata). Proposition 12.14.11 gives a proper normal model $W$ and a proper birational morphism $\rho \colon W \to X$ that is $\sigma$ over $U$ and an isomorphism over $X \setminus Z$.

Step 5 (the model). Let $\mathcal{W}$ be the set of the rings of a finite cover of $W$ by nonempty affine open sets. By Proposition 12.2.15, parts 1, 3 and 4, $\mathcal{W}$ is a complete normal Zariski model. The model of $\mathcal{W}$ is $W$, by Proposition 12.14.3, part 3. So $\rho$ is a birational morphism from the model of $\mathcal{W}$ to the model of $\mathcal{X}$, and $\mathcal{W}$ dominates $\mathcal{X}$ by Proposition 12.14.5, part 4.

Step 6 (the first property). Let $\nu$ have a center on $\mathcal{U}$, and let $u = c_U(\nu)$. Then $u = c_X(\nu)$. The model $W$ is proper, so $\nu$ has a center $w$ on $W$, and $\rho(w) = u$ by Proposition 12.2.13, part 2. So $w \in \rho^{-1}(U) \cong W_U$, and $\mathcal{O}_{W,w}$ is regular. For each chart $C \in \mathcal{W}$ with $C \subseteq \mathcal{O}_\nu$ we have $C_\nu = \mathcal{O}_{W,w}$ (Proposition 12.14.5, part 1). So $\nu$ has a regular center on $\mathcal{W}$. Let $e_u$ be a local equation of $E$ at $u$. The stalk of $I \mathcal{O}_{W_U}$ at $w$ is the ideal $e_u F \mathcal{O}_{W,w}$, generated by the image of $I_u = e_u F \mathcal{O}_{U,u}$, and it is invertible. Here $e_u \ne 0$ and $e_u F \subseteq \mathcal{O}_{U,u} \subseteq \mathcal{O}_{W,w}$. Corollary 12.14.9, for the local domain $R = \mathcal{O}_{W,w} = C_\nu$ and $d = e_u$, gives $f \in F$ with $f \ne 0$ and $g/f \in C_\nu$ for each $g \in F$. So $F$ is principal at the center of $\nu$ on $C$.

Step 7 (the second property). Let $\nu$ be a valuation that is not in the non-principal closure of $(\mathcal{U}, \mathcal{X}, F)$, and let $C \in \mathcal{W}$ and $D \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$ and $D \subseteq \mathcal{O}_\nu$. Put $x = c_X(\nu)$. By Lemma 12.14.10, $x \notin Z$. The morphism $\rho$ is an isomorphism over $X \setminus Z$, so there is exactly one point $w \in W$ over $x$, and $\mathcal{O}_{W,w} = \mathcal{O}_{X,x}$ inside $K$. The center of $\nu$ on $W$ maps to $x$, so it is $w$. By Proposition 12.14.5, part 1, $C_\nu = \mathcal{O}_{W,w} = \mathcal{O}_{X,x} = D_\nu$. $\square$

**Remark 12.14.15 (what the proof uses).** (1) Projectivity. The proof uses no projective morphism. The morphism $\sigma$ of K1 is only proper, the model $X$ is only complete, and the model $W$ is only complete. So the proof needs neither Chow's lemma, nor Lemmas 12.7.6 and 12.7.7, nor the theorem of Raynaud and Gruson. The model form asks only for a complete model $\mathcal{W}$, so a projective $W$ is not needed. If $X$ is projective, then $U$ is quasi-projective, and the projective form of Definition 12.7.10, part 1, applies. It gives a projective birational $\sigma$ from a variety $W_U$, which is proper and surjective, with a dense preimage of $U^{\rm inv}$. So the projective form also gives the scheme form for this $U$, and the proof above runs without change. Even then, Step 3 of the proof of Proposition 12.14.11 gives a proper $W$, and not a projective one.

(2) The base field and the dimension. The proof does not use that $k$ is algebraically closed, and it uses the dimension only to apply K1. The same proof shows: for each field $k$ and each function field $K/k$ of transcendence degree at most 4, $\mathrm{K1}(k)$ gives $\mathrm{K1}^{\rm mod}(k, K)$. Theorem 12.14.14 states the case of the Lean plan.

(3) The clauses of K1. The proof uses the regularity of $W_U$, the properness of $\sigma$, the isomorphism over $U^{\rm inv}$, the density of its preimage, and the invertibility of $I \mathcal{O}_{W_U}$. It does not use the surjectivity of $\sigma$. The isomorphism clause is used only for the second property of the model form, through part 2 of Proposition 12.14.11.

### A twist with no divisor: the trace ideal

The twist of Lemma 12.14.6 needs the polar divisor, and so it needs that the local rings of $U$ are factorial. There is a second ideal that does the same work and needs no divisor. It is defined chart by chart, it commutes with localization, and its proof uses only Lemma 12.14.8. The Lean work on box S5b uses this ideal in place of the twist.

For a domain $A$ with fraction field $K$ and a finite set $F \subseteq K$, write $FA$ for the $A$-submodule of $K$ that $F$ generates, and $(A : FA) = \{a \in K : aF \subseteq A\}$.

**Proposition 12.14.16 (the trace ideal).** Let $A$ be a domain with fraction field $K$, and let $F \subseteq K$ be a finite set with a nonzero element. Put $L = (A : FA)$, and let $\tau_A(F) = (FA) L$ be the ideal of $A$ that the products $af$ with $a \in L$ and $f \in F$ generate. We call $\tau_A(F)$ the *trace ideal* of $F$ over $A$.

1. $\tau_A(F) \ne 0$.
2. For each multiplicative set $S \subseteq A$ with $0 \notin S$, $\tau_{S^{-1}A}(F) = S^{-1}\tau_A(F)$.
3. Let $P$ be a prime of $A$. If $FA_P = hA_P$ for some $h \in K$, then $\tau_A(F)A_P = A_P$.
4. Let $R$ be a local domain with $A \subseteq R \subseteq K$. If the ideal $\tau_A(F)R$ is generated by one nonzero element, then there is $f \in F$ with $f \ne 0$ and $FR = fR$.

Lean: the Lean file for this statement is in progress for box S5b of tamnd/singularity-lean#686.

Status: proved here.

*Proof.* Part 1. Let $f_0 \in F$ with $f_0 \ne 0$. The set $F$ is finite, so it has a common denominator: there is $s \in A$ with $s \ne 0$ and $sF \subseteq A$. Then $s \in L$, and $sf_0 \ne 0$ lies in $\tau_A(F)$.

Part 2. We have $F \cdot S^{-1}A = S^{-1}(FA)$. We show $(S^{-1}A : S^{-1}(FA)) = S^{-1}L$. If $a \in L$ and $s \in S$, then $(a/s)F \subseteq S^{-1}A$. Conversely, let $b \in K$ with $bF \subseteq S^{-1}A$. For each $g \in F$ write $bg = c_g/s_g$ with $c_g \in A$ and $s_g \in S$. Let $s$ be the product of the $s_g$, a finite product. Then $sbg \in A$ for each $g \in F$, so $sb \in L$ and $b \in S^{-1}L$. The product of submodules of $K$ commutes with $S^{-1}$, so $\tau_{S^{-1}A}(F) = S^{-1}(FA) \cdot S^{-1}L = S^{-1}\tau_A(F)$.

Part 3. By part 2, $\tau_A(F)A_P = \tau_{A_P}(F)$. Here $h \ne 0$, because $F$ has a nonzero element. Then $h^{-1}F \subseteq h^{-1} \cdot hA_P = A_P$, so $h^{-1} \in (A_P : FA_P)$. Also $h \in FA_P$. So $1 = h \cdot h^{-1}$ lies in $\tau_{A_P}(F)$.

Part 4. Let $\mathfrak{m}$ be the maximal ideal of $R$, and let $\tau_A(F)R = tR$ with $t \ne 0$. Put $J = FR$ and $M = t^{-1}LR$. Then $\tau_A(F)R = JLR$, so $JM = R$. Write $1 = \sum_i x_i y_i$ with $x_i \in J$ and $y_i \in M$. Each product $x_i y_i$ lies in $JM = R$. The ring $R$ is local, so some $x_i y_i$ is a unit of $R$. Fix such an $i$, and put $x = x_i$ and $y = y_i$. For each $z \in J$ we have $yz \in MJ = R$, so $z = x \cdot (yz)(xy)^{-1} \in xR$. So $J = xR$, and $x \ne 0$. Then $x^{-1}F$ is a finite subset of $R$ that generates the unit ideal. Lemma 12.14.8 for $x^{-1}F$ and $g = 1$ gives $f \in F$ with $x^{-1}fR = R$. So $FR = xR = fR$, and $f \ne 0$. $\square$

The name comes from module theory: $(FA)L$ is the image of the evaluation map $FA \otimes \operatorname{Hom}_A(FA, A) \to A$, the trace ideal of the module $FA$. Part 4 is the reason for the construction. On a regular model the trace ideal contains the twist (Remark 12.14.18). It is invertible only where $F$ is principal, even after a pull back to a larger local ring.

**Corollary 12.14.17 (the trace ideal sheaf).** Let $U$ be a model of $K/k$, and let $F \subseteq K$ be a finite set with a nonzero element.

1. There is a unique coherent ideal $\tau_U(F) \subseteq \mathcal{O}_U$ such that $\tau_U(F)(V) = \tau_{\mathcal{O}_U(V)}(F)$ for each nonempty affine open set $V \subseteq U$. Its stalk at $u$ is $\tau_{\mathcal{O}_{U,u}}(F)$.
2. $V(\tau_U(F))$ contains no nonempty open subset of $U$.
3. If $F$ is principal at $u \in U$, then $\tau_U(F)_u = \mathcal{O}_{U,u}$. With part 4 for $W = U$ and $\sigma$ the identity, this gives $U^{\rm inv} = U \setminus N$, where $U^{\rm inv}$ is the invertible locus of $\tau_U(F)$ and $N$ is the set of the points where $F$ is not principal.
4. Let $W$ be a model of $K/k$ and let $\sigma \colon W \to U$ be a morphism that induces the identity of $K$. If $\tau_U(F)\mathcal{O}_W$ is invertible at $w \in W$, then $F$ is principal at $w$: there is $f \in F$ with $f \ne 0$ and $F\mathcal{O}_{W,w} = f\mathcal{O}_{W,w}$.

Lean: the Lean file for this statement is in progress for box S5b of tamnd/singularity-lean#686.

Status: proved here.

*Proof.* Part 1. On a nonempty affine open set $V = \operatorname{Spec} A$ the ring $A$ is a Noetherian domain with fraction field $K$, so $\tau_A(F)$ is a finitely generated ideal. For $s \in A$ with $s \ne 0$, part 2 of Proposition 12.14.16 with $S = \{1, s, s^2, \dots\}$ gives $\tau_{A_s}(F) = \tau_A(F)A_s$. So the ideals $\tau_A(F)$ are compatible with the restriction to basic open sets. They define a coherent ideal [Har, Chapter II, Proposition 5.4], and it is unique, because a coherent ideal is determined by its sections on the affine open sets of a cover. The stalk is $\tau_A(F)A_P = \tau_{A_P}(F)$, by part 2 with $S = A \setminus P$.

Part 2. At the generic point the stalk is $\tau_K(F) = K$, by part 1 of Proposition 12.14.16. Each nonempty open subset of $U$ contains the generic point.

Part 3. The first claim is part 3 of Proposition 12.14.16 for $A = \mathcal{O}_{U,u}$, and the unit ideal is invertible. So $U \setminus N \subseteq U^{\rm inv}$, and part 4 for the identity of $U$ gives the other inclusion.

Part 4. Put $u = \sigma(w)$, $A = \mathcal{O}_{U,u}$ and $R = \mathcal{O}_{W,w}$. The morphism $\sigma$ induces the identity of $K$, so $A \subseteq R \subseteq K$ and the stalk of $\tau_U(F)\mathcal{O}_W$ at $w$ is $\tau_A(F)R$. This ideal is generated by one nonzerodivisor, and $R$ is a domain. Part 4 of Proposition 12.14.16 gives $f$. $\square$

So the proof of Theorem 12.14.14 runs with $\tau_U(F)$ in place of $\mathcal{O}_U(-E)F$. In Step 2, part 2 of Corollary 12.14.17 replaces Lemma 12.14.6, and part 3 gives $U^{\rm inv} = U \setminus N$. So $N$ is closed, because the invertible locus of a coherent ideal is open, and Steps 3 and 7 run without change. In Step 6, part 4 of Corollary 12.14.17 replaces the use of Corollary 12.14.9. The proof then uses neither factoriality nor Cartier divisors.

**Remark 12.14.18 (the trace ideal and the twist).** Let $U$ be regular. For a prime divisor $Y$ of $U$ put $m_Y = \min\{v_Y(f) : f \in F, f \ne 0\}$, and let $M = \sum_Y m_Y Y$. Then $L = (\mathcal{O}_{U,u} : F\mathcal{O}_{U,u})$ is the stalk of $\mathcal{O}_U(M)$, because $\mathcal{O}_{U,u}$ is the intersection of the rings of the $v_Y$ with $u \in Y$ [Mat, Theorem 11.5]. So $\tau_U(F) = \mathcal{O}_U(M)F$, and $\mathcal{O}_U(-E)F = \mathcal{O}_U(-M^+)\tau_U(F)$, where $M^+ = \sum_Y \max(m_Y, 0) Y$ is the divisor along which all elements of $F$ vanish. The two ideals agree if and only if no prime divisor lies in the zero set of all elements of $F$. This is so in Example 12.14.7 and in Exercise 5. In general the trace ideal has no divisorial part, and Exercise 8 gives an example.

### The formal proof

The Lean name of Theorem 12.14.14 is `Singularity.T8RemovalModel.WeakPrincipalizationModelBridge`, box S5b of tamnd/singularity-lean#686. It is a named statement, for each prime $p$: over each algebraically closed field $k$ of characteristic $p$ and each function field $K/k$ of transcendence degree 4, `Singularity.WeakPrincipalizationFour k` gives `WeakPrincipalizationFourModel k K`. The Nakayama step is formal. The file `Singularity/Valuation/T8PrincipalGenerator.lean` (pull request #776) proves Lemma 12.14.8 and the case $F \subseteq A$ of Corollary 12.14.9, with the main statement `isPrincipalAtCenter_iff_isInvertibleAt`. Parts 1 and 2 of Proposition 12.14.3 are formal for finitely generated charts (pull requests #784, #788 and #790), and so are part 1 and the regular case of part 2 of Proposition 12.14.5 (pull requests #781 and #790). The separation and the integrality of $X_{\mathcal{M}}$ are formal too, together with the identification of its function field with $K$ (pull request #795), and so are the complete case and the normal case of part 2 of Proposition 12.14.5 (pull requests #801 and #803). The case of Corollary 12.14.9 with a common denominator is formal (pull request #803). The other steps are not formal. These are the rest of the dictionary, the twist of Lemma 12.14.6, and the gluing and relative Nagata of Proposition 12.14.11. Mathlib has no relative compactification theorem of Nagata, so a formal proof of Proposition 12.14.11 needs this theorem first. Box S5a is separate. It derives `RemovalStepProj`, the claim of Step 5 of the proof of Theorem 12.7.13, from the model form. The names `WeakPrincipalizationFourModel` and `WeakPrincipalizationModelBridge` live in the file `Singularity/Valuation/T8RemovalModel.lean` of box S5a. This file is on the main branch of the Lean repository (pull request #792), and it proves box S5a: this is the theorem `Singularity.T8RemovalModel.removalStepProj_of_model`. With the bridge as a hypothesis, `Singularity.T8RemovalModel.patchFourAlgClosed_of_kernelsProj` gives Target T8 over an algebraically closed field from K1 and K2 in the projective form, and Step 5 is not a hypothesis. The Lean proof of box S5b is not complete.

### Exercises

1. Let $\mathcal{M}$ and $\mathcal{M}'$ be Zariski models of $K/k$ with the same set of points. Show that there is an isomorphism $X_{\mathcal{M}'} \to X_{\mathcal{M}}$ that induces the identity of $K$. Hint: show that each of the two has its local rings in the other, and use Proposition 12.14.5, part 3.
2. Let $Y$ be the affine line with a doubled origin (Example 12.2.6), with the two origins $0_1$ and $0_2$. Show that $\mathcal{O}_{Y,0_1} \subseteq \mathcal{O}_{Y,0_2}$ and $0_1 \notin \overline{\{0_2\}}$, so that Lemma 12.14.4 fails for $Y$. Find the step of the proof that fails. Hint: the valuation $\operatorname{ord}_t$ has two centers on $Y$.
3. Let $K = k(x)$ and let $\mathcal{X} = \{k[x], k[1/x]\}$ be the Zariski model of $\mathbb{P}^1_k$ (Example 12.2.16). Show that $\mathcal{U} = \{k[x, 1/x]\}$ has its local rings in $\mathcal{X}$, although its chart is not a chart of $\mathcal{X}$, and describe the open immersion of Proposition 12.14.5, part 3. Show that $\{k[x^2, x^3]\}$ is a Zariski model that does not have its local rings in $\mathcal{X}$. Hint: the local ring of $k[x^2, x^3]$ at $(x^2, x^3)$ is not integrally closed.
4. Show that Lemma 12.14.8 fails for $R = \mathbb{Z}$ and $F = \{2, 3\}$. Find the step of the proof that fails. Show that it holds for the local ring $\mathbb{Z}_{(2)}$ and the same $F$. Hint: $1 = 3 - 2$.
5. Let $U = \mathbb{P}^2_k$ as in Example 12.14.7, and let $F = \{1, x\}$. Compute the polar divisor $E$, the ideal $I = \mathcal{O}_U(-E)F$ on the three standard charts, and the set $N$. Show that no nonzero element of $\mathcal{O}(U)$ is a common denominator of $F$. Hint: $N$ is the point $(0:0:1)$, where the rational map $(X_0 : X_1)$ to $\mathbb{P}^1_k$ is not defined.
6. Show that in dimension 2 the set $Z$ of Lemma 12.14.10 always lies in $U$, so that Steps 3 and 4 of the proof of Proposition 12.14.11 do nothing. In Example 12.14.12, let $\nu$ be the valuation with ring $k[x, y/x]_{(x)}$. Find its center on $\mathcal{W}$, check the first property of the model form for it, and show that it lies in the non-principal closure. Hint: Lemma 12.7.9 and the dimension formula [Har, Chapter II, Exercise 3.20] show that $N$ is a finite set of closed points of $X$.
7. In Example 12.14.13, let $\nu$ be the monomial valuation of $k(a, b, c) = K$ with $\nu(a) = \nu(b) = \nu(c) = 1$, so that the value of a polynomial in $a, b, c$ is the least degree of its terms. Show that its center on $X$ is $q$, find its center on $W = \mathrm{Bl}_{\bar L} \mathbb{P}^3_k$, and show directly from Definition 12.14.1 that $\nu$ lies in the non-principal closure of $(\mathcal{U}, \mathcal{X}, F)$. Hint: the chart $k[a, b, c/b]$ of the blowup lies in $\mathcal{O}_\nu$. For $\mu$, take the valuation with ring $k[x, y/x, z]_{(x)}$.
8. Let $A = k[x, y]$ and $F = \{x^2, xy\}$. Compute $L = (A : FA)$ and the trace ideal $\tau_A(F)$ of Proposition 12.14.16, and compare it with the twist $\mathcal{O}_U(-E)F$ of Lemma 12.14.6 on $U = \operatorname{Spec} A$. Show that both ideals are invertible exactly outside the origin. Hint: $FA = x \cdot (x, y)A$, and $(A : (x, y)A) = A$ because $(x, y)$ has height 2 and $A$ is normal.

### What this section does not prove

- It does not prove the kernel K1, in the scheme form or in the model form. Theorem 12.14.14 is an implication.
- It does not prove box S5a, the claim of Step 5 of the proof of Theorem 12.7.13 from the model form. Section 12.7 proves this claim on paper, in the proof of Theorem 12.7.13, and the Lean theorem `Singularity.T8RemovalModel.removalStepProj_of_model` proves it for the models of Zariski (pull request #792).
- It does not prove the compactification theorem of Nagata. It quotes the relative form [Stacks, Tag 0F41].
- It does not prove Theorem 12.2.10, part 2, which Proposition 12.14.5, part 2, uses for the direction from complete to proper.
- It does not prove the results of [Har] and [Mat] that it quotes, the finiteness of the normalization (Volume 1, Theorem 2.4.7), or the theorem of Chevalley (Volume 3, Theorem 1.3.2).
- It does not give a projective $W$. Remark 12.14.15 explains why the model form does not need one.

### Status

- Definitions 12.14.1 and 12.14.2 are definitions. $\mathrm{K1}(k)$ is open in dimension 4 in characteristic $p$.
- Proposition 12.14.3 and Lemma 12.14.4 are proved here. As far as we know, Proposition 12.14.3 is the result of [ZS2, Chapter VI, Section 17] in the language of schemes, and we do not claim that it is new.
- Proposition 12.14.5 is proved here, given Theorem 12.2.10, part 2.
- Lemma 12.14.6, Lemma 12.14.8, Corollary 12.14.9 and Lemma 12.14.10 are proved here.
- Proposition 12.14.16 and Corollary 12.14.17 are proved here. They give a second proof of Step 2 and Step 6 of the proof of Theorem 12.14.14, with no divisor. The trace ideal of a module is standard, and we do not claim that its use here is new.
- Proposition 12.14.11 is proved here, given [Stacks, Tag 0F41].
- Examples 12.14.7, 12.14.12 and 12.14.13 are proved here, given [Har, Chapter II, Theorem 8.24] and [Stacks, Tag 0805] for the last one.
- Theorem 12.14.14 is proved here as an implication. Its hypothesis K1 is open. It is the statement of box S5b, and it is known mathematics.
- In Lean, Lemma 12.14.8 and the case $F \subseteq A$ of Corollary 12.14.9 are proved (pull request #776). Parts 1 and 2 of Proposition 12.14.3 are proved for finitely generated charts, and so are part 1 and the regular case of part 2 of Proposition 12.14.5 (pull requests #781, #784, #788 and #790). The scheme $X_{\mathcal{M}}$ is proved to be a separated integral variety with function field $K$ (pull request #795), and it is proper over $k$ if and only if the model is complete (pull request #801). It is normal if and only if the model is normal, and Corollary 12.14.9 is proved for a set with a common denominator (pull request #803). Theorem 12.14.14 is a named statement with no proof in Lean.

### Notes and references

The models of Zariski are sets of local rings [Zariski 1940; ZS2, Chapter VI, Section 17], and Section 12.2 compares them with varieties. The gluing of affine schemes along open subschemes is standard [Har, Chapter II, Exercise 2.12]. The compactification theorem is due to Nagata, Imbedding of an abstract variety in a complete variety, J. Math. Kyoto Univ. 2 (1962), and A generalization of the imbedding problem of an abstract variety in a complete variety, J. Math. Kyoto Univ. 3 (1963). The second paper treats the relative form. Modern proofs are in B. Conrad, Deligne's notes on Nagata compactifications, J. Ramanujan Math. Soc. 22 (2007), and in W. Lütkebohmert, On compactification of schemes, Manuscripta Math. 80 (1993). These three sources are not in the list of sources of the handbook. We cite the theorem through the Stacks project.

- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Exercise 2.12 (gluing), Corollary 4.8 (proper morphisms), Proposition 5.4 (quasi-coherent sheaves on an affine scheme) in Corollary 12.14.17, Lemma 6.1 and Proposition 6.11 (Weil and Cartier divisors on a locally factorial scheme), Exercise 3.20 (the dimension formula), Theorem 8.24 (the blowup of a regular subvariety) in Example 12.14.13, and through Theorem 12.2.10, part 2, Exercise 4.5(c).
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 11.5 (a normal Noetherian domain is the intersection of its localizations at the primes of height 1) and Theorem 20.3 (a regular local ring is factorial).
- [Stacks] The Stacks project. Used: Tag 0F41 (the compactification theorem of Nagata, relative form) and Tag 0805 (blowing up commutes with flat base change).
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II. Used: Chapter VI, Section 17 (models as sets of local rings), for comparison.
- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra (1969). Used through Proposition 12.2.15, part 4 (normality is local).
