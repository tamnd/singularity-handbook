---
title: "Dimension 4: the route through the fundamental theorem"
nodes: [SG0000001J, SG000000BQ, SG000000BS, SG000000BV, SG000000BW, SG000000BX, SG000000C1, SG000000C6, SG000000C9, SG000000CC, SG000000CE]
sources: [Cut09, CP19, Cos92, CJS20, Gow05, Har, ZS2, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension 4: the route through the fundamental theorem

In dimension 3 the patching step has a proof. The theorem of Cutkosky (Theorem 12.6.6) gives $\mathrm{Fund}_3$ (Corollary 12.6.7), and the arguments of Theorems 12.6.10 and 12.6.11 turn local uniformization and $\mathrm{Fund}_3$ into a regular projective model and a regular modification of each 3-fold. In dimension 4 the same route exists, but two of its steps are open. This section writes the route in full. It proves each implication between the named statements, and it marks the statements that the route needs and that nobody has proved.

The route has four parts. First, local uniformization in the weak form and $\mathrm{Fund}_4$ give a projective regular modification of each 4-fold (Theorem 12.7.2). Second, we explain what is missing to pass from a regular modification to a resolution that is an isomorphism over the regular locus (Proposition 12.7.4 and Remark 12.7.5). Third, weak principalization and the condition (A$^{\rm w}$) give $\mathrm{Fund}_4$ (Theorem 12.7.13). We prove the chain criterion, an exact test for (A$^{\rm w}$) (Theorem 12.7.15), and we prove $\mathrm{Fund}_4$ for finitely many divisorial valuations (Proposition 12.7.18). Fourth, embedded resolution of 3-folds with a boundary, in a form with an isomorphism clause, gives weak principalization (Theorem 12.7.29).

The honest summary is short. The section proves implications. It does not prove Target T8, $\mathrm{Fund}_4$, $\mathrm{Princ}_4^{\rm w}$ or the condition (A$^{\rm w}$), and each of them is open in characteristic $p$. Section 12.8 studies the open kernels. This section does not repeat that material.

### What we use

From Section 12.1 we use the forms of local uniformization (Definition 12.1.3 and Lemma 12.1.4), Proposition 12.1.7 and its proof, and the kernels K1 and K2 (Conjectures 12.1.9 and 12.1.10). From Section 12.2 we use centers, birational morphisms, joins, the domain of definition and the codimension bound for the fundamental locus (Theorem 12.2.24). From Section 12.3 we use compactness. From Section 12.6 we use $\mathrm{Fund}_n(k)$ (Definition 12.6.1) and the proofs of Theorems 12.6.10 and 12.6.11. From Volume 9, Part 3, we use Sections 3.24, 3.25, 3.29 and 3.67. Each statement below gives the number of the statement of Part 3 that it rewrites.

### Setting

Unless we say otherwise, $k$ is an algebraically closed field. The characteristic is $p > 0$ when we speak of Target T8, but no proof in this section uses the characteristic. A *variety* is an integral separated scheme of finite type over $k$, and a *model* of a function field $K/k$ is a variety with function field $K$, as in Section 12.2. A $4$-fold is a variety of dimension 4. A valuation of $K/k$ is a valuation ring $\mathcal{O}_\nu$ of $K$ that contains $k$. Its center on a model $X$ is written $c_X(\nu)$. It is unique if it exists (Proposition 12.2.5), it exists if $X$ is proper over $k$ (Proposition 12.2.8), and a birational morphism maps centers to centers (Proposition 12.2.13). We write $\mathrm{Reg}\, X$ for the regular locus, which is open (Theorem 12.3.6), and $\mathrm{Sing}\, X$ for its complement. A morphism is *projective* in the sense of Hartshorne: it is a closed immersion into some $\mathbb{P}^n_Y$ followed by the projection. A composite of projective morphisms is projective [Har, Chapter II, Exercise 4.9]. A blowup of a coherent ideal on a quasi-projective variety is projective [Har, Chapter II, Proposition 7.10(b)].

Each point $x$ of a model $X$ is the center of some valuation of $K/k$. Indeed, a valuation ring of $K$ dominates the local domain $\mathcal{O}_{X,x}$ (Volume 3, Theorem 1.3.2), and it contains $k$. We use this fact many times. It gives the following rule: if each valuation of $K/k$ has a regular center on $X$, then $X$ is regular.

### The statements of the route

**Definition 12.7.1 (the statements of this section).** Let $k$ be an algebraically closed field.

1. $\mathrm{Res}_4^{\rm pr}(k)$: each $4$-fold $X$ over $k$ has a projective birational morphism $X' \to X$ with $X'$ regular.
2. $\mathrm{Reg}_4(k)$: each function field $K/k$ of transcendence degree 4 has a regular projective model.
3. $\mathrm{Res}_4^{\rm iso}(k)$: each $4$-fold $X$ over $k$ has a resolution in the sense of Volume 0, Definition 2.1.5: a proper morphism $\pi \colon Y \to X$ with $Y$ regular, such that $\pi$ is an isomorphism over $\mathrm{Reg}\, X$ and $\pi^{-1}(\mathrm{Reg}\, X)$ is dense in $Y$.
4. $\mathrm{LU}_4^-(k)$: each valuation of each function field $K/k$ of transcendence degree 4 satisfies the weak form of local uniformization (Definition 12.1.3, part 4).
5. Let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$ (Definition 12.6.1), and let $N_0 \subseteq N$. $\mathrm{Fund}_4(N_0)$ is the statement: there is a normal projective model $W$ with birational morphisms $W \to V_0$ and $W \to V_1$ such that each $\nu \in N_0$ has a regular center on $W$.

Lean: `Singularity.RegularModificationInDim` is part 1, with proper morphisms in place of projective ones. `Singularity.WeakLocalUniformizationInDim` is part 4.

This rewrites the statements $\mathrm{Res}_4^{\rm pr}$ and $\mathrm{Reg}_4$ before Theorem 3.24.4, and the statement $\mathrm{Fund}_4(N_0)$ before Proposition 3.67.13. The statement $\mathrm{Res}_4^{\rm iso}$ has no number in Part 3. By Remark 12.4.2, part 1 asks for a regular modification in the sense of Definition 12.4.1 that is projective. Part 3 asks for more, and Example 12.7.3 shows the difference.

### Local uniformization and the fundamental theorem give a regular model

The next theorem is the first half of Theorem 3.24.4. Its proof is the proof of Cutkosky [Cut09, Theorems 16.1 and 16.2], with $\mathrm{Fund}_4$ in place of the two inputs that Cutkosky has in dimension 3. Proposition 12.1.7 and Theorems 12.6.10 and 12.6.11 already contain almost all of the steps, so we refer to them, and we give in full only what is new.

**Theorem 12.7.2 (LU$_4^-$ and Fund$_4$ give Res$_4^{\rm pr}$, rewrites Theorem 3.24.4, first half).** Let $k$ be an algebraically closed field, and assume $\mathrm{LU}_4^-(k)$ and $\mathrm{Fund}_4(k)$. Then:

1. $\mathrm{Reg}_4(k)$ holds;
2. $\mathrm{Res}_4^{\rm pr}(k)$ holds.

Node: SG000000BS · Lean: `Singularity.regularModification_of_weakLocalUniformization_fundamental_four` (the statement only, with proper morphisms and complete normal models in place of projective ones)

Status: proved here, given the two hypotheses, which are open in characteristic $p$. The Lean statement is not proved in Lean. Box E3 of tamnd/singularity-lean#686 proves part 1 in the form with complete normal models. The theorem `Singularity.T8Reductions.exists_regular_of_weakLocalUniformization_fundamental` says that $\mathrm{LU}_4^-$ and $\mathrm{Fund}_4$ give a regular complete normal model that dominates a given complete normal model. It takes the named Prop `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis, which is a known theorem. Box E9 (pull request #761) derives this named Prop from the named Prop `Singularity.T8Completion.NagataCompactification`, the theorem of Nagata on compactification, and Lean does not prove the theorem of Nagata. Part 2 is not proved in Lean.

*Proof.* Let $K/k$ be a function field of transcendence degree 4.

Step 1 (one model for each valuation). Let $\nu$ be a valuation of $K/k$. By $\mathrm{LU}_4^-(k)$ and Lemma 12.1.4, part 2, there is an affine model $\operatorname{Spec} B$ such that the center $\mathfrak{q}$ of $\nu$ on it has a regular local ring $B_{\mathfrak{q}}$. Step 1 of the proof of Theorem 12.6.10, applied to $\mathcal{O}_\nu$ itself in place of $\mathcal{O}^*$, gives a normal projective model $W_\nu$ on which the center of $\nu$ is regular. Lemma 12.6.8 is not needed here, because the hypothesis holds for each valuation and not only for the valuations with residue field $k$.

Step 2 (compactness). Step 2 of the proof of Theorem 12.6.10 is written for any transcendence degree. It gives finitely many of these models, $W_1, \dots, W_n$, such that each valuation of $K/k$ has a regular center on some $W_i$.

Step 3 (one regular model). Apply $\mathrm{Fund}_4(k)$ to $(W_1, W_2)$, then to the result and $W_3$, and so on, as in Step 3 of the proof of Proposition 12.1.7. After $n - 1$ steps we get a normal projective model $W$ on which each valuation of $K/k$ has a regular center. By the rule of the Setting, $W$ is regular. This proves part 1.

Step 4 (a given 4-fold). Let $X$ be a $4$-fold with function field $K$. By Chow's lemma [Stacks, Tag 0200] there are a proper surjective morphism $g \colon X^\flat \to X$, an immersion $X^\flat \to \mathbb{P}^m_k$ and a dense open $U \subseteq X$ such that $g$ is an isomorphism over $U$. The morphism $(g, h) \colon X^\flat \to X \times_k \mathbb{P}^m_k$, with $h$ the immersion, is an immersion, because its composite with the separated projection to $\mathbb{P}^m_k$ is an immersion (see the proof of Lemma 12.7.23 for this rule). It is proper, because $g$ is proper and $X \times_k \mathbb{P}^m_k \to X$ is separated. A proper immersion is a closed immersion. So $g$ is projective. Step 1 of the proof of Proposition 12.1.7 uses only that $g$ is proper. Part 2 asks for a projective morphism, so the projectivity of $g$ is the one new point of Step 4. Let $\tilde X$ be the closure of $g^{-1}(U)$ in $X^\flat$, with the reduced structure. It is a closed subscheme of $\mathbb{P}^m_X$, so $\tilde X \to X$ is projective, and it is birational. It is quasi-projective over $k$. Let $\bar X$ be its closure in $\mathbb{P}^m_k$, let $V_0$ be the normalization of $\bar X$, and let $V_1$ be a regular projective model of $K$ from Step 3. As in Step 2 of the proof of Proposition 12.1.7, $V_0$ is a normal projective model and $V_0 \to \bar X$ is finite. Each valuation of $K/k$ has a center on $V_1$, because $V_1$ is proper (Proposition 12.2.8), and this center is regular. So the set $N$ of $\mathrm{Fund}_4$ for $(V_0, V_1)$ is the set of all valuations of $K/k$. $\mathrm{Fund}_4(k)$ gives a normal projective model $W'$ with a birational morphism $W' \to V_0$, on which each valuation has a regular center. By the rule of the Setting, $W'$ is regular. Let $\gamma \colon W' \to V_0 \to \bar X$ be the composite. Step 5 of the proof of Proposition 12.1.7 shows that $\gamma$ is projective, and that $X' = \gamma^{-1}(\tilde X) \to \tilde X$ is projective and birational. The scheme $X'$ is open in $W'$, so it is regular. The composite $X' \to \tilde X \to X$ is projective and birational. This proves part 2. $\square$

*What is new in dimension 4.* In Theorem 12.6.10 the dimension enters only through Corollary 12.6.9, which rests on the theorem of Cutkosky (Theorem 12.6.6). Here $\mathrm{Fund}_4$ takes its place, and it is a hypothesis. In Theorem 12.6.11 the dimension enters through principalization on a regular 3-fold (Theorem 12.6.3), which eliminates the indeterminacy of $V \dashrightarrow W_0$. Principalization on a regular 4-fold is open. Step 4 avoids it: $\mathrm{Fund}_4$ applied to a pair with a regular member $V_1$ already gives a regular model over $V_0$. Proposition 12.1.7 has a different hypothesis: the plain form of local uniformization for the valuations with a center on one variety $X$. Theorem 12.7.2 asks for the weak form for all valuations of all function fields, and in exchange it gives $\mathrm{Reg}_4(k)$ as well. By Lemma 12.1.4, part 4, the conclusion of Theorem 12.7.2 gives back the plain form of local uniformization for each valuation of transcendence degree 4.

*The Lean form.* The Lean statement asks for a proper morphism, and its $\mathrm{Fund}_4$ uses complete normal models. Step 4 then needs only the properness of $W' \to \bar X$, and Steps 1 to 3 do not change, because a projective model is complete. We expect that the same proof gives the Lean form, through the dictionary between models and Zariski models of Proposition 12.2.15, but this is not checked. Box E3 proves part 1 in Lean for complete normal models of Zariski (see the Status above). The Lean statement of part 2 is about schemes, and its proof needs this dictionary.

### From a regular modification to a resolution

Target T8 asks for a regular modification (Remark 12.4.2). The global form of Section 2.7, Conjecture 2.7.13, asks for a resolution in the sense of Volume 0, Definition 2.1.5, which is an isomorphism over the regular locus. The Lean work names the passage between the two `Singularity.StrongResolutionOfRegularModificationFour`. This subsection says exactly what we can prove about it.

**Example 12.7.3 (a regular modification that is not a resolution).** Let $X = \mathbb{A}^4_k$ and let $X' \to X$ be the blowup of the origin. Then $X'$ is regular and $X' \to X$ is projective and birational, so it is a regular modification. It is not an isomorphism over $\mathrm{Reg}\, X = X$, because the fibre over the origin is $\mathbb{P}^3_k$. So it is not a resolution in the sense of Definition 12.7.1, part 3. The identity of $X$ is a resolution. In general, a regular modification can blow up regular points, and a resolution must not.

**Proposition 12.7.4 (the passage reduces to integral 4-folds).** Let $p$ be a prime. These two statements are equivalent.

1. Each variety in the Lean sense (a reduced separated scheme of finite type) of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution in the sense of Volume 0, Definition 2.1.5.
2. $\mathrm{Res}_4^{\rm iso}(k)$ holds for each algebraically closed field $k$ of characteristic $p$.

So `Singularity.StrongResolutionOfRegularModificationFour` at $p$ says exactly this: if local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, and if each $4$-fold over each algebraically closed field of characteristic $p$ has a regular modification, then statement 1 holds, or equivalently statement 2.

Lean: `Singularity.StrongResolutionOfRegularModificationFour` (the statement only). Its conclusion is `Singularity.ResolutionInDimAlgClosed`, which is statement 1.

Status: proved here. The equivalence uses the theorem of Cossart and Piltant in dimension at most 3, which is cited. The implication itself, `StrongResolutionOfRegularModificationFour`, is open (Remark 12.7.5).

*Proof.* Statement 1 gives statement 2, because a $4$-fold is a reduced separated scheme of finite type of dimension 4. Conversely, assume statement 2, and let $X$ be a reduced separated scheme of finite type over $k$ of dimension at most 4. By Proposition 1.3.3 of Volume 9 (Lean: `Singularity.Reduction.reductionToIntegral`), it is enough to find a resolution of each irreducible component $X_i$ of $X$, with its reduced structure. Each $X_i$ is a variety in the sense of this section, of dimension at most 4. If $\dim X_i = 4$, statement 2 gives a resolution. Let $\dim X_i \le 3$. A scheme of finite type over a field is excellent, so it is quasi-excellent. The theorem of Cossart and Piltant (Theorem 2.1.4 of Volume 9) gives a proper birational morphism $Y_i \to X_i$ with $Y_i$ regular that is an isomorphism over $U_i = \mathrm{Reg}\, X_i$. The set $U_i$ is open and nonempty, because it contains the generic point. Its preimage is isomorphic to $U_i$, so it is irreducible, and it lies in one connected component $Y_i^0$ of $Y_i$. The scheme $Y_i^0$ is open and closed in $Y_i$, and it is integral by Remark 12.4.2. The restriction $Y_i^0 \to X_i$ is proper, it is an isomorphism over $U_i$, and the preimage of $U_i$ is a nonempty open subset of the irreducible space $Y_i^0$, so it is dense. So $Y_i^0 \to X_i$ is a resolution. $\square$

**Remark 12.7.5 (what is known and what is open).** Statement 2 of Proposition 12.7.4 is open for each prime $p$. We list what we know.

1. It holds in characteristic 0, by the theorem of Hironaka (Volume 0). In dimension at most 3 it holds in each characteristic, by Cossart and Piltant [CP19] (Theorem 2.1.4 of Volume 9). Over an algebraically closed field of characteristic $p > 5$ in dimension 3, Cutkosky gets the isomorphism over the regular locus in a separate last step [Cut09, Section 17], with [Cut09, Lemma 17.1] on strict transforms of curves and the method of Cossart [Cos92]. Remark 12.6.12 quotes this step. We did not check whether this method extends to dimension 4.
2. It follows from the global form, Conjecture 2.7.13. The Lean theorem `Singularity.strongResolutionOfRegularModificationFour_of_patching` proves this implication.
3. With the first half of Theorem 3.24.4 and $\mathrm{Fund}_4$, it gives the patching statement over algebraically closed fields. The Lean theorem `Singularity.patchingAlgClosedFour_of_fundamental` proves this implication. So the Lean route from $\mathrm{Fund}_4$ to Conjecture 2.7.13 needs three inputs that Lean does not prove, besides $\mathrm{Fund}_4$ and local uniformization: the first half of Theorem 3.24.4 in its Lean form, the passage of Proposition 12.7.4, and the change of the base field K4 (Conjecture 12.1.11). The first input is Theorem 12.7.2. It is proved here on paper, but not in Lean, and not in its Lean form (see the paragraph after the proof of Theorem 12.7.2). The second and the third inputs are open.
4. We do not know a proof that $\mathrm{Res}_4^{\rm pr}(k)$ gives $\mathrm{Res}_4^{\rm iso}(k)$, even with $\mathrm{Fund}_4(k)$ and K1. The obvious attempts fail for these reasons. The model $W'$ that $\mathrm{Fund}_4$ gives in Step 4 of Theorem 12.7.2 has regular centers for all valuations, but $\mathrm{Fund}_4$ says nothing about the morphism $W' \to V_0$ over $\mathrm{Reg}\, V_0$, and it can blow up regular points, as in Example 12.7.3. Weak principalization gives an isomorphism outside the cosupport of an ideal on a regular 4-fold (Definition 12.7.10), so it controls a morphism to a regular variety, not to $X$. This is the content of Proposition 3.25.6: for $X \to U$ with $U$ regular it gives $W \to X$ that is an isomorphism only over $U \setminus G$. Finally, we cannot glue $\mathrm{Reg}\, X$ and a regular modification along the open set where they agree, because the result is in general not separated.

Target T8 and the problem on two models ask only for a regular modification, so the route to Target T8 does not need statement 2 (Remark 12.6.12). Statement 2 is needed only for the global form with resolutions. In Lean this route is box E8: `Singularity.T8Reductions.patchFourAlgClosed_of_fundamentalTheoremInDim` gives Target T8 over an algebraically closed field from $\mathrm{Fund}_4$ (Proposition 12.1.7). It needs neither the first half of Theorem 3.24.4 nor the passage of Proposition 12.7.4. It takes the two known statements `Singularity.T8Reductions.CompleteNormalCompletion` and `Singularity.T8Reductions.ModelRestriction` as hypotheses. Box E9 (pull request #761) removes them: `Singularity.T8Completion.patchFourAlgClosed_of_fundamentalTheoremInDim'` has $\mathrm{Fund}_4$ as its only hypothesis.

### Three lemmas on blowups

The proof of $\mathrm{Fund}_4$ from principalization builds models by blowups of ideals that are defined on open sets. The next three lemmas are the tools. The first two are Lemmas 3.24.8 and 3.24.9.

**Lemma 12.7.6 (blowups with a small center, rewrites Lemma 3.24.8).** Let $X$ be a regular quasi-projective variety, let $G \subseteq X$ be closed of codimension at least 2, and let $f \colon X' \to X$ be a projective birational morphism from a variety $X'$ that is an isomorphism over $X \setminus G$. Then $X' \cong \mathrm{Bl}_J X$ over $X$ for a coherent ideal $J \subseteq \mathcal{O}_X$ with $V(J) \subseteq G$.

Node: SG000000BW · Lean: none yet

Status: proved here.

*Proof.* By [Har, Chapter II, Theorem 7.17] there is a coherent ideal $J_0$ with $X' \cong \mathrm{Bl}_{J_0} X$ over $X$. Put $U = X \setminus G$. Over $U$ the blowup is an isomorphism, and $J_0 \mathcal{O}_{X'}$ is invertible, so $J_0|_U$ is invertible. So $J_0|_U = \mathcal{O}_U(-D)$ for an effective Cartier divisor $D$ on $U$. Let $\bar D$ be the closure of $D$ in $X$, a Weil divisor. The local rings of $X$ are regular, so they are factorial [Mat, Theorem 20.3], and $\bar D$ is a Cartier divisor. Put $J = J_0 \cdot \mathcal{O}_X(\bar D)$, a coherent subsheaf of the constant sheaf $K$. Then $J|_U = \mathcal{O}_U$. Let $V \subseteq X$ be an affine open set and $s \in J(V)$. Then $s$ is a rational function that is regular on $V \setminus G$. The ring $\mathcal{O}(V)$ is a normal Noetherian domain, so it is the intersection of its localizations at the primes of height 1 [Mat, Theorem 11.5]. These primes are points of $V \setminus G$, because $G$ has codimension at least 2. So $s \in \mathcal{O}(V)$. This shows $J \subseteq \mathcal{O}_X$, and $V(J) \subseteq G$ because $J|_U = \mathcal{O}_U$. Finally, $J \cong J_0 \otimes \mathcal{O}_X(\bar D)$ is the twist of $J_0$ by an invertible sheaf, and a twist does not change the blowup [Har, Chapter II, Lemma 7.9 and the proof of Theorem 7.17]. So $\mathrm{Bl}_J X \cong \mathrm{Bl}_{J_0} X \cong X'$. $\square$

The codimension condition is needed. If $G$ is a Cartier divisor, then the blowup of $\mathcal{O}_X(-G)$ is the identity, which is an isomorphism everywhere, but the ideal $\mathcal{O}_X(-G)$ has $V(J) = G$. The proof replaces such an ideal by $\mathcal{O}_X$.

**Lemma 12.7.7 (extension of an ideal, rewrites Lemma 3.24.9).** Let $V$ be a Noetherian scheme, $j \colon \tilde U \to V$ an open immersion, $G$ a closed subset of $\tilde U$, $\bar G$ its closure in $V$ with its reduced ideal $I_{\bar G}$, and $H \subseteq \mathcal{O}_{\tilde U}$ a coherent ideal with $V(H) \subseteq G$. Then:

1. let $H^\sharp$ be the preimage of $j_* H$ under the map $\mathcal{O}_V \to j_* \mathcal{O}_{\tilde U}$; then $H^\sharp$ is a coherent ideal, and $H^\sharp|_{\tilde U} = H$;
2. for $n$ large, the ideal $H' = H^\sharp + I_{\bar G}^n$ is coherent, $H'|_{\tilde U} = H$, and $H' = \mathcal{O}_V$ on $V \setminus \bar G$.

Node: SG000000BX · Lean: none yet

Status: proved here.

*Proof.* (1) The morphism $j$ is quasi-compact and quasi-separated, because $V$ is Noetherian, so $j_* H$ and $j_* \mathcal{O}_{\tilde U}$ are quasi-coherent. The sheaf $H^\sharp$ is the kernel of the composite $\mathcal{O}_V \to j_* \mathcal{O}_{\tilde U} \to j_* \mathcal{O}_{\tilde U} / j_* H$, so it is quasi-coherent. It is a subsheaf of the coherent sheaf $\mathcal{O}_V$ on a Noetherian scheme, so it is coherent. On $\tilde U$ the map $\mathcal{O}_V \to j_* \mathcal{O}_{\tilde U}$ is the identity, so $H^\sharp|_{\tilde U} = H$.

(2) The sum of two coherent ideals is coherent. The closure of $G$ in $V$ meets $\tilde U$ in $G$, because $G$ is closed in $\tilde U$. So $I_{\bar G}|_{\tilde U} = I_G$, the reduced ideal of $G$. Since $V(H) \subseteq G$, we have $I_G \subseteq \sqrt{H}$. The scheme $\tilde U$ is Noetherian, so it has a finite affine cover, and on each affine set a power of $I_G$ lies in $H$. So $I_G^n \subseteq H$ for $n$ large, and $H'|_{\tilde U} = H + I_G^n = H$. On $V \setminus \bar G$ we have $I_{\bar G} = \mathcal{O}_V$, so $H' = \mathcal{O}_V$ there. $\square$

We take the preimage and not an intersection, because the map $\mathcal{O}_V \to j_* \mathcal{O}_{\tilde U}$ need not be injective when $V$ is not integral. Steps 2 and 3 of Construction 12.7.11 need only part 1. Step 5 of the proof of Theorem 12.7.13 needs part 2, which adds the control off $\bar G$.

**Lemma 12.7.8 (the graph near a point of definition).** Let $Y$ be a model, $X$ a proper model of the same function field, and $\Gamma'$ the normalization of the join $\Gamma$ of $Y$ and $X$ (Definition 12.2.18), with the projections $q_Y \colon \Gamma' \to Y$ and $q_X \colon \Gamma' \to X$. Let $O \subseteq Y$ be a normal open set on which the birational map $Y \dashrightarrow X$ is a morphism. Then $q_Y$ is an isomorphism over $O$. If $\nu$ is a valuation with center $y \in O$ on $Y$, then its center on $\Gamma'$ has the local ring $\mathcal{O}_{Y,y}$. The same holds with the roles of $Y$ and $X$ exchanged, if $Y$ is also proper.

Lean: `Singularity.T8FundamentalRoute.hasRegularCenterOn_join_left` and `Singularity.T8FundamentalRoute.hasRegularCenterOn_join_right` (box E5), proved, for the models of Zariski. They give the claim on centers for the join of Definition 12.2.18 without the normalization: if $\nu$ has a regular center on $Y$ at which $Y \dashrightarrow X$ is defined, then $\nu$ has a regular center on the join, with the same local ring. The claim that $q_Y$ is an isomorphism over $O$ is not in Lean.

Status: proved here. This lemma has no number in Part 3. Part 3 uses it inside the proofs of Theorem 3.24.13 and Proposition 3.24.21.

*Proof.* The join of $O$ and $X$ is the closure of the image of $\operatorname{Spec} K$ in $O \times_k X$, which is $\Gamma \cap (O \times_k X) = q^{-1}(O)$, where $q \colon \Gamma \to Y$ is the projection. By Lemma 12.2.20, applied to the birational morphism $O \to X$, the projection $q^{-1}(O) \to O$ is an isomorphism. The set $O$ is normal, and the normalization commutes with restriction to open sets, so $q_Y^{-1}(O) \to O$ is an isomorphism. Let $\nu$ have center $y \in O$ on $Y$. The model $\Gamma'$ is proper over $Y$, because $X$ is proper and the normalization is finite (Proposition 12.2.19, part 3), so $\nu$ has a center on $\Gamma'$, and it maps to $y$ (Proposition 12.2.8, parts 2 and 3). It lies in $q_Y^{-1}(O) \cong O$, so its local ring is $\mathcal{O}_{Y,y}$. The last claim is the same argument with $X$ and $Y$ exchanged. $\square$

### Weak principalization

**Lemma 12.7.9 (the divisorial part of an ideal, rewrites Lemma 3.25.1).** Let $U$ be a regular variety and $I \subseteq \mathcal{O}_U$ a nonzero coherent ideal. Then $I = \mathcal{O}_U(-D) \cdot I'$ with $D$ an effective divisor and $V(I')$ of codimension at least 2. The ideal $I$ is invertible at $x$ if and only if $I'_x = \mathcal{O}_{U,x}$. So the non-invertible locus of $I$ is $V(I')$. A dominant morphism $W \to U$ from an integral scheme makes $I$ invertible if and only if it makes $I'$ invertible.

Node: SG000000CC · Lean: none yet

Status: proved here.

*Proof.* The local rings of $U$ are factorial [Mat, Theorem 20.3]. On an affine open set where $I$ has generators $f_1, \dots, f_m$, let $D$ be the divisor of a greatest common divisor of the $f_i$ at each point. The divisor of the greatest common divisor does not depend on the choice of generators, so these local divisors glue to an effective divisor $D$, and $I' = I \cdot \mathcal{O}_U(D) \subseteq \mathcal{O}_U$. The generators of $I'_x$ have no common prime factor in $\mathcal{O}_{U,x}$, so no prime divisor lies in $V(I')$, and $V(I')$ has codimension at least 2. If $I'_x = (g)$ is principal, then the divisor of $g$ lies in $V(I')$, so it is $0$ near $x$, and $g$ is a unit. Conversely, if $I'_x = \mathcal{O}_{U,x}$, then $I_x = \mathcal{O}_U(-D)_x$ is invertible. For the last statement, let $W \to U$ be dominant with $W$ integral. A local equation of $D$ is a nonzero element of $\mathcal{O}_U$, and its image in $\mathcal{O}_W$ is nonzero, because the morphism is dominant. So $\mathcal{O}_U(-D) \mathcal{O}_W$ is an invertible ideal, and $I \mathcal{O}_W = \mathcal{O}_U(-D) \mathcal{O}_W \cdot I' \mathcal{O}_W$ is invertible if and only if $I' \mathcal{O}_W$ is invertible. The hypothesis is needed: if $W$ maps into the support of $D$, then $I \mathcal{O}_W = 0$, even if $I' \mathcal{O}_W = \mathcal{O}_W$. $\square$

**Definition 12.7.10 (forms of principalization in dimension 4, rewrites Definition 3.25.2 and Definition 3.29.2, part 1).** Let $k$ be an algebraically closed field. Let $U$ be a regular quasi-projective $4$-fold over $k$ and $I = \mathcal{O}_U(-D) I'$ a nonzero coherent ideal, as in Lemma 12.7.9.

1. $\mathrm{Princ}_4^{\rm w}(k)$, weak principalization: for each such $(U, I)$ there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular, $\sigma$ an isomorphism over $U \setminus V(I')$, and $I \mathcal{O}_W$ invertible.
2. $\mathrm{Princ}_4^{\rm bl}(k)$: for each such $(U, I)$ there is such a $\sigma$ that is a composite of blowups along regular centers, each of which lies over $V(I')$.
3. $\mathrm{Princ}_4(k)$, the strong form (Conjecture 3.24.7): for each such $(U, I)$ there is a composite of blowups along regular centers, each contained in the locus where the transform of $I$ is not invertible, such that $I \mathcal{O}_W$ is invertible.

Node: SG000000CC · Lean: `Singularity.WeakPrincipalizationFour` (the statement only, part 1, over each field, with a proper surjective morphism in place of a projective birational one)

$\mathrm{Princ}_4^{\rm w}(k)$ is the kernel K1 (Conjecture 12.1.9). We have $\mathrm{Princ}_4 \Rightarrow \mathrm{Princ}_4^{\rm bl} \Rightarrow \mathrm{Princ}_4^{\rm w}$. For the first arrow, the non-invertible locus of the transform lies over the non-invertible locus $V(I')$ of $I$. For the second arrow, a composite of blowups of a quasi-projective variety along centers over $V(I')$ is projective, birational, and an isomorphism over $U \setminus V(I')$. Each form is open in characteristic $p$.

### The construction of Cutkosky in dimension 4

We now fix the data for the rest of the proof of $\mathrm{Fund}_4$. The construction is Steps 1 to 4 of the proof of Theorem 3.24.13, which is the proof of [Cut09, Theorem 15.1] written for dimension 4. We use only weak principalization, as Lemma 3.25.3 allows.

**Construction 12.7.11 (the models $V_2$ and $V_3$, rewrites Steps 1 to 4 of the proof of Theorem 3.24.13, with Lemma 3.25.3, parts 1 and 2).** Let $k$ be algebraically closed, assume $\mathrm{Princ}_4^{\rm w}(k)$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$, with function field $K$. Put $U_i = \mathrm{Reg}\, V_i$ for $i = 0, 1$. Each $U_i$ is open in the projective variety $V_i$, so it is a regular quasi-projective $4$-fold.

Step 1. Let $\Gamma$ be the join of $V_0$ and $V_1$, the closure of the graph of $V_0 \dashrightarrow V_1$. The projection $\Gamma \to V_0$ is projective and birational (Proposition 12.2.19), so $\Gamma \cong \mathrm{Bl}_I V_0$ for a nonzero coherent ideal $I$ [Har, Chapter II, Theorem 7.17].

Step 2. Apply $\mathrm{Princ}_4^{\rm w}(k)$ to $I|_{U_0}$. It gives a projective birational $W_0 \to U_0$ with $W_0$ regular and $I \mathcal{O}_{W_0}$ invertible. By [Har, Chapter II, Theorem 7.17], $W_0 = \mathrm{Bl}_J U_0$ for a coherent ideal $J$. Extend $J$ to a coherent ideal $J'$ on $V_0$ with $J'|_{U_0} = J$ by Lemma 12.7.7, part 1, with $\tilde U = U_0$, and put $X_1 = \mathrm{Bl}_{J'} V_0$. Blowups commute with restriction to open sets, so the preimage of $U_0$ in $X_1$ is $W_0$. Let $V_2$ be the normalization of $\mathrm{Bl}_{I \mathcal{O}_{X_1}} X_1$, with $\pi \colon V_2 \to V_0$. As in Step 2 of the proof of Proposition 12.1.7, $V_2$ is a normal projective model. Over $W_0$ the ideal $I \mathcal{O}_{W_0}$ is invertible, so the blowup does not change $W_0$, and $W_0$ is regular, so normal. So $\pi^{-1}(U_0) \cong W_0$, and it is regular. The ideal $I \mathcal{O}_{V_2}$ is invertible, so $\pi$ factors through $\mathrm{Bl}_I V_0 = \Gamma$ by the universal property of the blowup [Har, Chapter II, Proposition 7.14]. Let $\alpha \colon V_2 \to \Gamma \to V_1$ be the composite, and put $U_2 = \mathrm{Reg}\, V_2$.

Step 3. The morphism $\alpha$ is a birational morphism of projective varieties, so it is projective, and $V_2 \cong \mathrm{Bl}_{\mathcal{K}} V_1$ for a coherent ideal $\mathcal{K}$ [Har, Chapter II, Theorem 7.17]. We write $\mathcal{K}$ and not $K$, because $K$ is the function field. Put $Z = \alpha^{-1}(U_1) = \mathrm{Bl}_{\mathcal{K}|_{U_1}} U_1$. Apply $\mathrm{Princ}_4^{\rm w}(k)$ to $\mathcal{K}|_{U_1}$. It gives a projective birational $W_1 \to U_1$ with $W_1$ regular and $\mathcal{K} \mathcal{O}_{W_1}$ invertible. By the universal property of the blowup there is a morphism $\tau \colon W_1 \to Z$ over $U_1$. Write $W_1 = \mathrm{Bl}_H U_1$ [Har, Chapter II, Theorem 7.17], let $H^\sharp$ be the coherent ideal on $V_1$ of Lemma 12.7.7, part 1, with $H^\sharp|_{U_1} = H$, and let $\beta \colon V_3 \to V_1$ be the normalization of $\mathrm{Bl}_{H^\sharp} V_1$. Then $V_3$ is a normal projective model, and $\beta^{-1}(U_1) \cong W_1$, because $W_1$ is regular, so normal. Let $\gamma \colon V_3 \dashrightarrow V_2$ be the birational map. On $\beta^{-1}(U_1) \cong W_1$ it is the morphism $\tau$, because two birational morphisms that agree on a dense open set agree (Lemma 12.2.11).

Step 4. Let $L \subseteq V_2$ be the set of the centers $c_{V_2}(\nu)$ of the $\nu \in N$ with $c_{V_1}(\nu) \in \mathrm{Sing}\, V_1$. Let $\Phi \subseteq V_2$ be the fundamental locus of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$, the complement of the domain of definition (Lemma 12.2.23). Put $A = \alpha^{-1}(U_1)$, the part of $V_2$ over the regular locus of $V_1$.

Node: SG000000C1 · Lean: none yet

The construction is not in Lean. The structure `Singularity.T8FundamentalRoute.IsCutkoskyData` lists the properties of $V_2$ and $V_3$ that the proof of Theorem 12.7.13 uses, and the Lean form of K2 asks for models with these properties.

The construction has three properties.

1. $L \subseteq U_2$. Let $\nu \in N$ with $c_{V_1}(\nu)$ singular. By the definition of $N$, the center $c_{V_0}(\nu)$ is regular, so it lies in $U_0$. Its center on $V_2$ maps to it by $\pi$ (Proposition 12.2.13), so it lies in $\pi^{-1}(U_0) \cong W_0$, which is regular.
2. $\Phi$ is closed, and each of its irreducible components has codimension at least 2 in $V_2$. This is Theorem 12.2.24, because $V_2$ is normal and $V_3$ is proper.
3. $\beta^{-1}(U_1)$ is regular, and $\gamma$ is a morphism on it.

**Definition 12.7.12 (the condition (A$^{\rm w}$), rewrites the condition of Proposition 3.24.21 and its form for finite sets in Section 3.67).** In Construction 12.7.11, the condition (A$^{\rm w}$) is: there is an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and
$$\overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2.$$
For a finite set $N_0 \subseteq N$ put $L_0 = \{c_{V_2}(\nu) : \nu \in N_0,\ c_{V_1}(\nu) \in \mathrm{Sing}\, V_1\}$ and $A_0 = \{c_{V_2}(\nu) : \nu \in N_0,\ c_{V_1}(\nu) \in U_1\}$. The condition (A$^{\rm w}$)$(N_0)$ is: there is an open set $\tilde U_2$ with $L_0 \subseteq \tilde U_2 \subseteq U_2$ and $\overline{\Phi \cap \tilde U_2} \cap A_0 \subseteq \tilde U_2$.

Node: SG000000C9 · Lean: `Singularity.T8FundamentalRoute.WeakPatchingCondition` (a definition, the condition (A$^{\rm w}$)$(N_0)$ for the models of Zariski, for each set $N_0$)

The closure is taken in $V_2$. The condition depends on the choices of $W_0$ and $W_1$ in the construction. The kernel K2 (Conjecture 12.1.10) asks that these choices can be made so that (A$^{\rm w}$) holds. It is open. The set $\Phi \cap \tilde U_2$ is the part of the fundamental locus that the next step will remove by a blowup over $\tilde U_2$. The condition says that the closure of this part does not reach a point over $\mathrm{Reg}\, V_1$ outside $\tilde U_2$, where the blowup would be uncontrolled.

### Weak principalization and (A$^{\rm w}$) give the fundamental theorem

**Theorem 12.7.13 (Princ$_4^{\rm w}$ and (A$^{\rm w}$) give Fund$_4$, rewrites Theorem 3.24.13 with Proposition 3.24.21 and Lemma 3.25.3).** Let $k$ be an algebraically closed field, assume $\mathrm{Princ}_4^{\rm w}(k)$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$.

1. If Construction 12.7.11, for some choice of $W_0$ and $W_1$, satisfies (A$^{\rm w}$), then the conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1, N)$.
2. Let $N_0 \subseteq N$ be finite. If the construction satisfies (A$^{\rm w}$)$(N_0)$, then $\mathrm{Fund}_4(N_0)$ holds.

In particular, $\mathrm{Princ}_4^{\rm w}(k)$ and the kernel K2 for each triple over $k$ give $\mathrm{Fund}_4(k)$, and so does $\mathrm{Princ}_4(k)$ with K2.

Node: SG000000C6 · Lean: `Singularity.T8FundamentalRoute.fundamentalOn_of_weakPatchingCondition` (box E5)

The Lean theorems are box E5 of tamnd/singularity-lean#686 (pull request #733), for the models of Zariski, with complete normal models in place of projective ones. Part 2 is `Singularity.T8FundamentalRoute.fundamentalOn_of_weakPatchingCondition`, for each set $N_0$, finite or not. Part 1 is `Singularity.T8FundamentalRoute.fundamentalOn_univ_of_weakPatchingCondition`. The last sentence is `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_kernelTwo`. All three are proved. They take `Singularity.T8Reductions.CompleteNormalCompletion` and Step 5 below as hypotheses. In Lean, Step 5 is the named Prop `Singularity.T8FundamentalRoute.RemovalStep`, and `Singularity.T8FundamentalRoute.PrincipalizationGivesRemoval` says that K1 gives it. The proof of Step 5 below is not in Lean, so Step 5 is open in Lean. The construction of $V_2$ and $V_3$ is not in Lean either: the Lean theorem takes models with the properties of `Singularity.T8FundamentalRoute.IsCutkoskyData` as input. Step 6 and its three cases are in Lean, with `CompleteNormalCompletion` for the normalization of the join. Box A1n (pull request #765) removes this hypothesis. The join of two complete normal models is complete, and the normalization of a complete model is a normal completion of it, with no compactification. So `Singularity.T8AssemblyNoCompletion.fundamentalOn_of_weakPatchingCondition'` is part 2 with Step 5 as its only named hypothesis, and `Singularity.T8AssemblyNoCompletion.fundamentalTheoremInDim_of_kernelTwo'` is the last sentence with K1, Step 5 and K2 as its only hypotheses.

Status: proved here, as an implication. Its hypotheses are open. Part 1 is Proposition 12.1.12, which Section 12.1 proves by reference to Part 3. Here is the full proof.

*Proof.* We prove part 1 and note the changes for part 2 at the end. Fix the data of Construction 12.7.11 and an open set $\tilde U_2$ as in (A$^{\rm w}$). Put $G = \Phi \cap \tilde U_2$, and let $\bar G$ be its closure in $V_2$.

Step 5 (removal of the fundamental locus over $\tilde U_2$). The set $\tilde U_2$ is open in the projective variety $V_2$ and it lies in $U_2$, so it is a regular quasi-projective $4$-fold. The set $G$ is closed in $\tilde U_2$, and it has codimension at least 2 by property 2 of the construction. Let $Z_2$ be the join of $\tilde U_2$ and $V_3$. The projection $Z_2 \to \tilde U_2$ is projective and birational, because $V_3$ is projective (Proposition 12.2.19, part 3). It is an isomorphism over $\tilde U_2 \setminus G$, because $\gamma^{-1}$ is a morphism there (Lemma 12.2.20, as in the proof of Lemma 12.7.8). By Lemma 12.7.6, $Z_2 \cong \mathrm{Bl}_{J_2} \tilde U_2$ with $V(J_2) \subseteq G$. Write $J_2 = \mathcal{O}(-D_2) J_2'$ as in Lemma 12.7.9. Then $V(J_2') \subseteq V(J_2) \subseteq G$. Apply $\mathrm{Princ}_4^{\rm w}(k)$ to $J_2$. It gives a projective birational $W_2 \to \tilde U_2$ with $W_2$ regular, $J_2 \mathcal{O}_{W_2}$ invertible, and an isomorphism over $\tilde U_2 \setminus V(J_2')$, so over $\tilde U_2 \setminus G$. By the universal property of the blowup, $W_2 \to \tilde U_2$ factors through $Z_2$, so $W_2 \to Z_2 \to V_3$ is a morphism. By Lemma 12.7.6 again, $W_2 \cong \mathrm{Bl}_{H_2} \tilde U_2$ with $V(H_2) \subseteq G$. Let $H_2'$ be the extension of $H_2$ to $V_2$ by Lemma 12.7.7, part 2, and let $\delta \colon V_4 \to V_2$ be the normalization of $\mathrm{Bl}_{H_2'} V_2$. Then $V_4$ is a normal projective model, and:

- $\delta^{-1}(\tilde U_2) \cong W_2$, because $H_2'|_{\tilde U_2} = H_2$ and $W_2$ is regular, so normal;
- $\delta$ is an isomorphism over $V_2 \setminus \bar G$, because $H_2' = \mathcal{O}_{V_2}$ there, so the blowup does not change $V_2 \setminus \bar G$, and $V_2$ is normal.

Step 6 (the final model). Let $V_5$ be the normalization of the join of $V_4$ and $V_3$. It is a normal projective model, and it dominates $V_4$, $V_2$, $V_0$, $V_3$ and $V_1$. Put $W = V_5$. Let $\nu \in N$, and let $p_i = c_{V_i}(\nu)$ for $i = 1, \dots, 5$. These centers exist, because the models are projective, and the morphisms map them to each other (Proposition 12.2.13). There are three cases.

- Case (a): $p_1 \in \mathrm{Sing}\, V_1$. Then $p_2 \in L \subseteq \tilde U_2$. So $p_4 \in \delta^{-1}(\tilde U_2) \cong W_2$. The point $p_4$ is regular, and the map $V_4 \dashrightarrow V_3$ is a morphism on the open set $\delta^{-1}(\tilde U_2)$, which is regular, so normal. By Lemma 12.7.8, $\mathcal{O}_{V_5, p_5} \cong \mathcal{O}_{V_4, p_4}$, which is regular.
- Case (b): $p_1 \in U_1$ and $p_2 \in \tilde U_2$. The argument of case (a) applies without change.
- Case (c): $p_1 \in U_1$ and $p_2 \notin \tilde U_2$. Then $p_2 \in A \setminus \tilde U_2$, so $p_2 \notin \bar G$ by (A$^{\rm w}$). So $\delta$ is an isomorphism over a neighborhood $O_2$ of $p_2$ in $V_2 \setminus \bar G$. The point $p_3$ lies in $\beta^{-1}(U_1)$, which is regular, and $\gamma$ is a morphism there with $\gamma(p_3) = p_2$ (property 3 of the construction and Proposition 12.2.13). Let $O_3 = \beta^{-1}(U_1) \cap \gamma^{-1}(O_2)$, an open neighborhood of $p_3$. On $O_3$ the map $V_3 \dashrightarrow V_4$ is the morphism $(\delta|_{\delta^{-1}(O_2)})^{-1} \circ \gamma$. The set $O_3$ is regular, so normal. By Lemma 12.7.8 with the roles exchanged, $\mathcal{O}_{V_5, p_5} \cong \mathcal{O}_{V_3, p_3}$, which is regular.

So each $\nu \in N$ has a regular center on $W$, and $W$ dominates $V_0$ and $V_1$. This proves part 1.

For part 2, run the same proof with $L_0$ and $A_0$ in place of $L$ and $A$, and only for $\nu \in N_0$. Step 5 uses only that $\tilde U_2$ is open and lies in $U_2$. In case (a), $p_2 \in L_0 \subseteq \tilde U_2$. In case (c), $p_2 \in A_0 \setminus \tilde U_2$, so $p_2 \notin \bar G$ by (A$^{\rm w}$)$(N_0)$.

The last sentence of the statement follows: K2 gives choices with (A$^{\rm w}$), part 1 gives the conclusion of $\mathrm{Fund}_4$ for each triple, and $\mathrm{Princ}_4(k)$ implies $\mathrm{Princ}_4^{\rm w}(k)$ (Definition 12.7.10). $\square$

*Where weak principalization is used.* Step 2 uses it for $I|_{U_0}$, and only the regularity of $W_0$ and the invertibility of $I \mathcal{O}_{W_0}$ matter. Step 3 uses it for $\mathcal{K}|_{U_1}$, and only the regularity of $W_1$ and the morphism $\tau$ matter. Step 5 uses it for $J_2$, and here the isomorphism clause matters: $W_2 \to \tilde U_2$ must be an isomorphism over $\tilde U_2 \setminus G$, so that $\delta$ is an isomorphism over $V_2 \setminus \bar G$. This is Lemma 3.25.3, parts 1 to 3. The proof never follows the centers of a principalization one at a time, so the strong form is not needed.

**Remark 12.7.14 (Claim A and the cases where (A$^{\rm w}$) is easy).** (1) The proof of Theorem 3.24.13 in Part 3 uses a stronger condition, Claim A: each irreducible component of $\Phi$ that meets $L$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$. Claim A implies (A$^{\rm w}$). Indeed, let $\tilde U_2$ be $U_2$ minus the union of the components of $\Phi$ that do not meet $L$. It is open, and it contains $L$, because $L \subseteq U_2$. The set $\Phi \cap \tilde U_2$ lies in the closed union of the components that meet $L$, which lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$ by Claim A. So $\overline{\Phi \cap \tilde U_2} \cap A = \emptyset$. Part 3 derives Claim A from the factorization statement $\mathrm{Fac}_3^L$ and the strong form $\mathrm{Princ}_4$ (Theorem 3.24.13 and Lemma 3.24.11). The statement $\mathrm{Fac}_3$ is false over each field (Corollary 3.24.18), and Claim A fails for the toric pair of Construction 3.24.19 (Theorem 3.24.20). We do not use Claim A.

(2) If $V_1$ is regular, then $L = \emptyset$, and (A$^{\rm w}$) holds with $\tilde U_2 = U_2 \setminus \Phi$, because then $\Phi \cap \tilde U_2 = \emptyset$.

(3) If $V_0$ is regular, then $V_2 = \pi^{-1}(U_0) \cong W_0$ is regular, and (A$^{\rm w}$) holds with $\tilde U_2 = V_2$. In this case $\mathrm{Fund}_4$ is easy for a simpler reason: Step 2 alone gives a regular $V_2$ that dominates $V_0$ and $V_1$.

(4) Theorem 3.24.20 shows that (A$^{\rm w}$) fails for Construction 3.24.19 with one choice in Step 2. This is the failure of a sufficient condition. It does not show that a valuation of $N$ has a singular center on some model. Section 12.8 discusses K2.

### The chain criterion

The condition (A$^{\rm w}$) asks for an open set, and there are many open sets. The next theorem replaces it by a finite test on the components of $\Phi$. It is a statement of pure topology.

**Theorem 12.7.15 (the chain criterion, rewrites Theorem 3.67.4).** Let $X$ be a topological space, $A \subseteq X$, $U \subseteq X$ open, and $L \subseteq U$. Let $\Gamma_1, \dots, \Gamma_n$ be closed sets, each the closure of a point $\eta_i$, and put $\Phi = \Gamma_1 \cup \dots \cup \Gamma_n$. Call $i \to j$ a *link* if $\Gamma_i \cap \Gamma_j \cap A \ne \emptyset$. A *bad chain* is a sequence $i_0, \dots, i_m$ with $m \ge 0$ such that $\Gamma_{i_0} \cap L \ne \emptyset$, $i_k \to i_{k+1}$ for each $k < m$, and $\Gamma_{i_m} \cap (A \setminus U) \ne \emptyset$. Then these two statements are equivalent:

1. there is an open set $\tilde U$ with $L \subseteq \tilde U \subseteq U$ and $\overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U$;
2. there is no bad chain.

Lean: `Singularity.weakPatching_iff_not_hasBadChain` (proved in Lean, for a finite index type; a chain is the reflexive transitive closure of the relation of links). Also `Singularity.not_hasBadChain_of_weakPatching` and `Singularity.weakPatching_of_not_hasBadChain`, both proved.

Status: proved here, and in Lean.

In Construction 12.7.11 take $X = V_2$, $U = U_2$, the $\Gamma_i$ the irreducible components of $\Phi$ with their generic points $\eta_i$, and $A = \alpha^{-1}(U_1)$. Then statement 1 is (A$^{\rm w}$), and $A \setminus U$ is the set $B$ of the singular points of $V_2$ over $\mathrm{Reg}\, V_1$. With $L_0$ and $A_0$ in place of $L$ and $A$, statement 1 is (A$^{\rm w}$)$(N_0)$.

*Proof.* We use one fact: if $q \in \overline{\{\eta\}}$ and $q$ lies in an open set $O$, then $\eta \in O$. Indeed, otherwise $\eta$ lies in the closed set $X \setminus O$, and so does its closure, which contains $q$.

(1 gives 2.) Let $\tilde U$ be as in statement 1, and suppose that $i_0, \dots, i_m$ is a bad chain. We show by induction on $k$ that $\eta_{i_k} \in \tilde U$. For $k = 0$, take $q \in \Gamma_{i_0} \cap L$. Then $q \in \tilde U$, so $\eta_{i_0} \in \tilde U$ by the fact. Assume $\eta_{i_k} \in \tilde U$. Then $\eta_{i_k} \in \Phi \cap \tilde U$, so $\Gamma_{i_k} \subseteq \overline{\Phi \cap \tilde U}$. Take $q \in \Gamma_{i_k} \cap \Gamma_{i_{k+1}} \cap A$. Then $q \in \overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U$, and $q \in \Gamma_{i_{k+1}}$, so $\eta_{i_{k+1}} \in \tilde U$ by the fact. At the end, $\Gamma_{i_m} \subseteq \overline{\Phi \cap \tilde U}$. Take $b \in \Gamma_{i_m} \cap (A \setminus U)$. Then $b \in \overline{\Phi \cap \tilde U} \cap A \subseteq \tilde U \subseteq U$, but $b \notin U$. This is a contradiction.

(2 gives 1.) Let $\mathrm{Bad}$ be the set of the indices $j$ from which a sequence of links, possibly empty, leads to an index $l$ with $\Gamma_l \cap (A \setminus U) \ne \emptyset$. Put $\tilde U = U \setminus \bigcup_{j \in \mathrm{Bad}} \Gamma_j$. It is open, because the union is finite and each $\Gamma_j$ is closed. If $q \in L \cap \Gamma_j$ for some $j \in \mathrm{Bad}$, then $j$ followed by its sequence of links is a bad chain. So $L$ does not meet $\Gamma_j$ for $j \in \mathrm{Bad}$, and $L \subseteq \tilde U$. Each point of $\Phi \cap \tilde U$ lies in some $\Gamma_i$ with $i \notin \mathrm{Bad}$, so $\overline{\Phi \cap \tilde U}$ lies in the closed set $\bigcup_{i \notin \mathrm{Bad}} \Gamma_i$. Let $x \in \overline{\Phi \cap \tilde U} \cap A$. Then $x \in \Gamma_i \cap A$ for some $i \notin \mathrm{Bad}$. If $x \notin U$, then $i \in \mathrm{Bad}$ by the empty sequence. If $x \in \Gamma_j$ for some $j \in \mathrm{Bad}$, then $i \to j$ is a link, and $i \in \mathrm{Bad}$. Both are false, so $x \in U \setminus \bigcup_{j \in \mathrm{Bad}} \Gamma_j = \tilde U$. $\square$

The direction "2 gives 1" uses only that the $\Gamma_i$ are closed. The direction "1 gives 2" uses the generic points.

**Corollary 12.7.16 (simple tests, rewrites Corollary 3.67.5, parts 1 to 4).** In Construction 12.7.11 let $B = A \setminus U_2$.

1. If $B = \emptyset$, then (A$^{\rm w}$) holds with $\tilde U_2 = U_2$.
2. If no component of $\Phi$ meets $L$, then (A$^{\rm w}$) holds with $\tilde U_2 = U_2 \setminus \Phi$.
3. If no component of $\Phi$ meets both $L$ and $A$, then (A$^{\rm w}$) holds.
4. If a component of $\Phi$ meets both $L$ and $B$, then (A$^{\rm w}$) fails.

Lean: `Singularity.weakPatching_of_subset` (part 1) and `Singularity.not_weakPatching_of_meets` (part 4), both proved.

Status: proved here.

*Proof.* Part 1: with $\tilde U_2 = U_2$, we have $A \subseteq U_2$, so the condition holds. Part 2: $L \subseteq U_2 \setminus \Phi$ because no component meets $L$, and $\Phi \cap \tilde U_2 = \emptyset$. Part 3: a component that meets $L$ does not meet $A$, so it has no link and it does not meet $B \subseteq A$. So no bad chain starts, and Theorem 12.7.15 applies. Part 4: the component is a bad chain with $m = 0$. $\square$

**Example 12.7.17 (chains with more than one component are needed, rewrites Example 3.67.6).** Let $X = \{\eta_1, \eta_2, p, q, b\}$. Order the points by $p < \eta_1$, $q < \eta_1$, $q < \eta_2$ and $b < \eta_2$, and call a set closed if it contains each point below each of its points. Let $\Gamma_1 = \{\eta_1, p, q\}$ and $\Gamma_2 = \{\eta_2, q, b\}$, the closures of $\eta_1$ and $\eta_2$. Let $L = \{p\}$, $U = X \setminus \{b\}$, which is open because $\{b\}$ is closed, and $A = \{q, b\}$. No single $\Gamma_i$ meets both $L$ and $A \setminus U = \{b\}$. But $1 \to 2$ is a link, at $q$, so $1, 2$ is a bad chain, and statement 1 of Theorem 12.7.15 fails. We check this directly. An open set $\tilde U$ that contains $p$ contains $\eta_1$, so $\overline{\Phi \cap \tilde U} \supseteq \Gamma_1 \ni q$, and $q \in A$ must lie in $\tilde U$. Then $\eta_2 \in \tilde U$, so $b \in \overline{\Phi \cap \tilde U} \cap A$, and $b \notin U$. Part 3 notes that no geometric bad chain with $m \ge 1$ on a $4$-fold is known.

### Finitely many divisorial valuations

The next proposition is the simplest case of the fundamental theorem for finite sets. It holds in each dimension, and it needs no principalization.

**Proposition 12.7.18 (divisorial valuations, rewrites Proposition 3.67.13).** Let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_n$ for some $n \ge 1$, over a field $k$ as in Definition 12.6.1, and let $N_0 \subseteq N$ be a finite set of divisorial valuations. Then $\mathrm{Fund}_n(N_0)$ holds. More precisely, there is a normal projective model $W$ that dominates $V_0$ and $V_1$ such that $\mathcal{O}_{W, c_W(\nu)} = \mathcal{O}_\nu$ for each $\nu \in N_0$.

Lean: `Singularity.T8FundamentalRoute.exists_divisorial_centers` and `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial` (box E7 of tamnd/singularity-lean#686, pull request #733), for the models of Zariski, with complete normal models in place of projective ones. Both are proved, with `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis. The first gives the model $W$ with $\mathcal{O}_{W, c_W(\nu)} = \mathcal{O}_\nu$ for each $\nu \in N_0$. The second gives $\mathrm{Fund}_n(N_0)$. In Lean, a divisorial valuation is one whose residue field has transcendence degree $n - 1$ over $k$ (`Singularity.T8FundamentalRoute.IsDivisorialValuation`).

Status: proved here. It does not use $\mathrm{Princ}_4$ or any open statement.

*Proof.* A valuation $\nu$ of $K/k$ is divisorial if it is an Abhyankar valuation of rational rank 1 (Volume 3, Section 2.2). Then the residue field $\kappa_\nu$ has transcendence degree $n - 1$ over $k$, and $\mathcal{O}_\nu$ is a discrete valuation ring (Volume 3, Corollary 2.2.4).

Step 1 (a model for each $\nu$). Let $\nu \in N_0$. By Volume 3, Proposition 4.1.8, part 2, there is an affine model $\operatorname{Spec} B_\nu$ with $B_\nu \subseteq \mathcal{O}_\nu$ and $\mathcal{O}_\nu = (B_\nu)_{\mathfrak{q}}$, where $\mathfrak{q} = \mathfrak{m}_\nu \cap B_\nu$. Embed $\operatorname{Spec} B_\nu$ in an affine space, take its closure in the projective space, and let $X_\nu$ be the normalization of this closure. As in Step 1 of the proof of Theorem 12.6.10, $X_\nu$ is a normal projective model, the normalization is an isomorphism near $\mathfrak{q}$ because $(B_\nu)_{\mathfrak{q}}$ is normal, and the center $x_\nu$ of $\nu$ on $X_\nu$ has the local ring $\mathcal{O}_{X_\nu, x_\nu} = \mathcal{O}_\nu$.

Step 2 (one model for all). Let $W$ be the normalization of the join of $V_0$, $V_1$ and the $X_\nu$ for $\nu \in N_0$, that is, of the closure of the image of $\operatorname{Spec} K$ in $V_0 \times_k V_1 \times_k \prod_\nu X_\nu$. This is a closed subvariety of a product of projective varieties, so it is projective, and its normalization $W$ is a normal projective model, as in Step 2 of the proof of Proposition 12.1.7. The projections give birational morphisms from $W$ to each factor (Proposition 12.2.19, part 1, applied several times).

Step 3 (the centers). Let $\nu \in N_0$, and let $y = c_W(\nu)$. It maps to $x_\nu$ (Proposition 12.2.13). So $\mathcal{O}_{W, y}$ dominates $\mathcal{O}_{X_\nu, x_\nu} = \mathcal{O}_\nu$, and $\mathcal{O}_\nu$ dominates $\mathcal{O}_{W, y}$. So $\mathcal{O}_\nu \subseteq \mathcal{O}_{W, y} \subseteq \mathcal{O}_\nu$, and $\mathcal{O}_{W, y} = \mathcal{O}_\nu$. A discrete valuation ring is a regular local ring of dimension 1. So $y$ is a regular point of $W$. $\square$

A center of codimension 1 on a normal model is never in the fundamental locus, because $\Phi$ has codimension at least 2. So for divisorial valuations the fundamental locus never interferes. The hard finite case is that of valuations that are not divisorial, for example monomial valuations with rationally independent weights.

**Remark 12.7.19 (two valuations already break the method, after Remark 3.67.15).** Part 3 computes the toric pair of Construction 3.24.19. There, a set $N_0 = \{\nu, \nu'\}$ of two valuations already gives a bad chain of length 0 for (A$^{\rm w}$)$(N_0)$: $L_0 = \{p_2\}$, $A_0 = \{z\}$, and a component $\Gamma$ of $\Phi$ is a bad chain of length 0. After the blowup of $p_2$, the center of $\nu$ becomes the generic point of a divisor, which is not in $\Phi$, and then (A$^{\rm w}$)$(N_0)$ holds. For all of $N$, the end of a bad chain at $L$ cannot be moved in this way (Lemma 3.67.7). For another choice of $\nu$, Part 3 shows that blowups at the points of $L_0$ do not give (A$^{\rm w}$)$(N_0)$. We cite these computations from Part 3, and we do not repeat them.

### Embedded resolution of 3-folds gives weak principalization

The kernel K1 is weak principalization. Section 3.29 proves that it follows from an embedded resolution statement for divisors on regular $4$-folds, that is, for 3-folds with a boundary. We now write this proof over an algebraically closed field. The plan has four steps. First, make the cosupport of the ideal a divisor with simple normal crossings (snc). Second, choose general generators of the ideal. Third, apply the embedded resolution to the divisor of the generators. Then the ideal becomes *locally monomial*. Fourth, make a locally monomial ideal invertible by blowups of strata of the snc divisor. This last step is combinatorial.

Let $Y$ be a regular $4$-fold, $E$ an snc divisor on $Y$, and $X \subset Y$ a reduced hypersurface with no component in $E$. An *admissible sequence* for $(Y, X, E)$ is a sequence $Y_r \to \dots \to Y_0 = Y$ with $Y_{i+1} = \mathrm{Bl}_{C_i} Y_i$, where $X_i$ is the strict transform of $X$, $E^{(i)}$ is the strict transform of $E$ plus all exceptional divisors, and $C_i \subseteq X_i$ is regular and has normal crossings with $E^{(i)}$. Then each $Y_i$ is a regular $4$-fold, and each $E^{(i)}$ is snc. Because $C_i \subseteq X_i$, the total transform of $X \cup E$ in $Y_r$ has the support $X_r \cup E^{(r)}$.

**Definition 12.7.20 (forms of embedded resolution with a boundary, rewrites Definition 3.29.1, parts 1, 2 and 4).** Let $k$ be an algebraically closed field.

1. $\mathrm{Emb}_3^{\rm bd}(k)$: each triple $(Y, X, E)$ over $k$ as above has an admissible sequence with $X_r + E^{(r)}$ snc.
2. $\mathrm{Emb}_3^{\rm bd,iso}(k)$: the same, and in addition each $C_i$ lies in the locus where $X_i + E^{(i)}$ is not snc.
3. $\mathrm{Emb}_3^{\rm bd,iso,irr}(k)$: the statement of part 2 only for irreducible $X$.

Lean: `Singularity.EmbeddedResolutionThreefoldBoundaryIso` (the statement only, part 2, with the properties of the result in place of an admissible sequence)

Status: each part is open in characteristic $p$. Section 3.29 calls $\mathrm{Emb}_3^{\rm bd,iso}$ the central open node of the road.

The clause of part 2 gives an isomorphism over the snc locus. Let $O \subseteq Y$ be the open set where $X + E$ is snc. Suppose that the first $i$ blowups are isomorphisms over $O$. Over $O$ the divisor $X_i + E^{(i)}$ is $X + E$, because no exceptional divisor lies over $O$. So it is snc there, and $C_i$ does not meet the preimage of $O$. By induction, $Y_r \to Y$ is an isomorphism over $O$.

**Lemma 12.7.21 (one component at a time, rewrites Lemma 3.29.3, part 2).** $\mathrm{Emb}_3^{\rm bd,iso,irr}(k)$ implies $\mathrm{Emb}_3^{\rm bd,iso}(k)$.

Lean: none yet

Status: proved here.

*Proof.* Let $X = H_1 + \dots + H_s$ with $H_j$ irreducible, and put $B_0 = E$. Suppose that after $j - 1$ rounds we have $Y^{(j-1)} \to Y$ and an snc divisor $B_{j-1}$, the sum of the strict transforms of $H_1, \dots, H_{j-1}$, of $E$, and of all exceptional divisors. The strict transform $\tilde H_j$ of $H_j$ is reduced and irreducible. It is not a component of $B_{j-1}$, because an exceptional divisor maps into a center of codimension at least 2, and $H_j$ is not a component of $E$ or of $H_1 + \dots + H_{j-1}$. Apply $\mathrm{Emb}_3^{\rm bd,iso,irr}(k)$ to $(Y^{(j-1)}, \tilde H_j, B_{j-1})$. We check that the composite sequence is admissible for $(Y, X, E)$, with the clause of part 2. A center of round $j$ lies in the strict transform of $\tilde H_j$, which lies in the strict transform $X_i$ of $X$. It has normal crossings with the transform of $B_{j-1}$, which contains $E^{(i)}$, so it has normal crossings with $E^{(i)}$. It lies in the non-snc locus of the current transform of $\tilde H_j + B_{j-1}$. This divisor is a part of $X_i + E^{(i)}$, and a part of an snc divisor is snc, so the center lies in the non-snc locus of $X_i + E^{(i)}$. At the end of round $j$ the divisor $\tilde H_j + B_{j-1}$ is snc, and it stays snc under the later blowups, because their centers are regular and have normal crossings with it. After round $s$, $X_r + E^{(r)}$ is the transform of $\tilde H_s + B_{s-1}$, which is snc. $\square$

From now on in this subsection, $U$ is a regular quasi-projective $4$-fold over $k$ and $I$ is a nonzero coherent ideal on $U$. By Lemma 12.7.9, a birational morphism from a variety makes $I$ invertible if and only if it makes $I'$ invertible, and $V(I')$ is the non-invertible locus. All the morphisms below are birational. So we replace $I$ by $I'$. Then $V(I)$ has codimension at least 2, and $X := V(I)_{\rm red}$ has dimension at most 2.

**Lemma 12.7.22 (snc cosupport, rewrites Lemma 3.29.5).** There is a composite $\rho \colon U_1 \to U$ of blowups along regular centers over $X$ such that $E := \rho^{-1}(X)_{\rm red}$ is an snc divisor and $\rho$ is an isomorphism over $U \setminus X$. Put $I_1 = I \mathcal{O}_{U_1}$. There is an effective divisor $R$ supported on $E$ with $\mathcal{O}_{U_1}(-R) \subseteq I_1$, and $I_1 = \mathcal{O}_{U_1}$ off $E$.

Lean: none yet

Status: the existence of $\rho$ is cited from the proof of [CJS20, Corollary 0.4], which is Theorem 0.3 there with an empty boundary, as in the proof of Proposition 3.25.5. This is embedded resolution of reduced excellent schemes of dimension at most 2. The rest is proved here.

*Proof.* We take $\rho$ from [CJS20]. The variety $U_1$ is regular and quasi-projective, because $\rho$ is a composite of blowups along regular centers. Off $E$ the morphism $\rho$ is an isomorphism onto $U \setminus X$, where $I = \mathcal{O}_U$, so $I_1 = \mathcal{O}_{U_1}$ off $E$. So $V(I_1) \subseteq E$, and $\sqrt{I_1}$ contains the ideal $\mathcal{O}_{U_1}(-E)$ of the reduced divisor $E$. The scheme $U_1$ is Noetherian, so $\mathcal{O}_{U_1}(-E)^m = \mathcal{O}_{U_1}(-mE) \subseteq I_1$ for some $m \ge 1$. Put $R = mE$. $\square$

This lemma needs the replacement of $I$ by $I'$. For the original ideal, the divisorial part need not be supported on $E$.

**Lemma 12.7.23 (general generators, rewrites Lemma 3.29.6).** In Lemma 12.7.22, there are a line bundle $M$ on $U_1$ and global sections $t_1, \dots, t_r$ of $I_1 \otimes M$ that generate $I_1 \otimes M$, with the following property. Let $H_j$ be the reduced divisor whose components are the components of $\operatorname{div}(t_j)$ that do not lie in $E$. Then $H_1, \dots, H_r$ have no common components, and $H = H_1 + \dots + H_r$ is reduced and snc on $U_1 \setminus E$.

Lean: none yet

Status: proved here, given the theorem of Bertini in the form stated in the proof. Over an algebraically closed field this form follows from the proof of [Har, Chapter II, Theorem 8.18].

*Proof.* We use one rule on immersions. Let $f \colon S \to T$ and $g \colon T \to P$ be morphisms of schemes with $g$ separated and $g \circ f$ an immersion. Then $f$ is an immersion. Indeed, $f$ is the graph $S \to S \times_P T$ followed by the projection $S \times_P T \to T$. The graph is a base change of the diagonal of $g$, which is a closed immersion because $g$ is separated. The projection is a base change of the immersion $g \circ f$. A closed immersion followed by an immersion is an immersion.

Step 1 (a linear system). Let $Q = U_1 \setminus E$. It is isomorphic to $U \setminus X$, so it is a regular quasi-projective variety, that is, nonsingular in the sense of [Har, Chapter II, Section 8]. Choose an immersion $U_1 \to \mathbb{P}^b_k$, let $L$ be the restriction of $\mathcal{O}(1)$, and let $f_0, \dots, f_b$ be the restrictions of the coordinates. A coherent sheaf on $U_1$ extends to a coherent sheaf on the closure of $U_1$ [Har, Chapter II, Exercise 5.15], and a high twist of a coherent sheaf on a projective scheme is generated by global sections [Har, Chapter II, Theorem 5.17]. So there is $N_1$ such that $I_1 \otimes L^{N_1}$ and $L^{N_1}(-R)$ are generated by global sections. Put $M = L^{N_1 + 1}$. Let $g_1, \dots, g_s$ generate $I_1 \otimes L^{N_1}$, and let $u_1, \dots, u_a$ generate $L^{N_1}(-R)$. By Lemma 12.7.22 the products $u_\alpha f_\beta$ are sections of $\mathcal{O}(-R) \otimes M \subseteq I_1 \otimes M$. Let $V \subseteq H^0(U_1, I_1 \otimes M)$ be the span of the $g_i f_\beta$ and the $u_\alpha f_\beta$. The $f_\beta$ have no common zero, so the $g_i f_\beta$ generate $I_1 \otimes M$, and so does $V$.

Step 2 (the linear system is an immersion on $Q$). On $Q$ we have $I_1 \otimes M = M$ and $\mathcal{O}(-R) = \mathcal{O}$. So the $u_\alpha$ have no common zero on $Q$, and they give a morphism $\phi_u \colon Q \to \mathbb{P}^{a-1}$. The $f_\beta$ give the immersion $\phi_f \colon Q \to \mathbb{P}^b$. The morphism $(\phi_u, \phi_f) \colon Q \to \mathbb{P}^{a-1} \times \mathbb{P}^b$ is an immersion by the rule, because its composite with the separated projection to $\mathbb{P}^b$ is $\phi_f$. The Segre embedding is a closed immersion. So the morphism given by the $u_\alpha f_\beta$ is an immersion. The sections of $V$ have no common zero on $Q$, so they give a morphism $\phi_V \colon Q \to \mathbb{P}(V)$, and the morphism given by the $u_\alpha f_\beta$ is $\phi_V$ followed by a linear projection, which is defined on the image of $\phi_V$ and is separated. By the rule, $\phi_V$ is an immersion. So $\phi_V$ identifies $Q$ with a nonsingular locally closed subvariety of $\mathbb{P}(V)$, and the divisors $\operatorname{div}(t) \cap Q$ for $t \in V \setminus \{0\}$ are its hyperplane sections.

Step 3 (Bertini). We use the theorem of Bertini in this form: for a nonsingular locally closed subvariety $S$ of a projective space over $k$, the hyperplanes $H$ that contain no component of $S$ and for which $H \cap S$ is nonsingular form a set that contains a dense open subset of the dual projective space. The proof of [Har, Chapter II, Theorem 8.18] gives this. It bounds the dimension of the set of pairs $(x, H)$ with $x$ a closed point of $S$ and $H$ a hyperplane that contains the tangent space of $S$ at $x$. This set has dimension at most $n - 1$, where $n$ is the dimension of the projective space, and the proof uses only closed points. If $S$ is closed, the image of this set in the dual projective space is closed. If $S$ is only locally closed, the image is constructible, and its closure still has dimension at most $n - 1$. So the complement of this closure is a dense open set of good hyperplanes. The hyperplanes that contain a component of $S$ form a finite union of proper linear subspaces. The singular locus of $H \cap S$ is closed, and $H \cap S$ is of finite type over $k$, so if this locus is not empty it contains a closed point. Jouanolou proves more general forms. We choose $t_1, t_2, \dots$ one at a time. Assume that $t_1, \dots, t_{j-1}$ are chosen such that each stratum $S_J = Q \cap \bigcap_{l \in J} \operatorname{div}(t_l)$, for $J \subseteq \{1, \dots, j-1\}$, is nonsingular of codimension $|J|$ in $Q$ or empty. Each $S_J$ is a nonsingular locally closed subvariety of $\mathbb{P}(V)$. Choose $t_j$ in the intersection of the finitely many dense open sets that Bertini gives for the components of the strata $S_J$. Then the strata for $\{1, \dots, j\}$ have the same property. The field $k$ is infinite, so a finite intersection of dense open subsets of $V$ has $k$-points. Take $r = \dim V$. For $j \le r$ the span of $t_1, \dots, t_{j-1}$ is a proper linear subspace of $V$, so we can also ask that $t_j$ is not in this span. Then $t_1, \dots, t_r$ is a basis of $V$, and the $t_j$ generate the same subsheaf as $V$, which is $I_1 \otimes M$.

Step 4 (snc). On $Q$ the divisor $\operatorname{div}(t_j)$ is $H_j \cap Q$. Let $y \in Q$, and let $J$ be the set of the $j$ with $y \in \operatorname{div}(t_j)$. The local equations $h_j$ of the $\operatorname{div}(t_j)$ at $y$ cut out $S_J$, which is regular of codimension $|J|$ at $y$. So $\mathcal{O}_{Q,y}/(h_j)_{j \in J}$ is regular of dimension $4 - |J|$, and the $h_j$ for $j \in J$ are part of a regular system of parameters [Mat, Theorem 14.2]. This is the statement that $H$ is reduced and snc at $y$. Two of the $H_j$ have no common component, because each component of $H_j$ meets $Q$ and the strata of codimension 2 have codimension 2. $\square$

Without the isomorphism clause, this lemma is not needed, and any generators will do (Remark 12.7.30).

**Lemma 12.7.24 (the ideal becomes locally monomial, rewrites Lemma 3.29.7).** Assume $\mathrm{Emb}_3^{\rm bd,iso}(k)$, and let $t_j$, $H_j$ and $H$ be as in Lemma 12.7.23. Apply $\mathrm{Emb}_3^{\rm bd,iso}(k)$ to $(U_1, H, E)$. Let $\pi \colon Y' \to U_1$ be the result, and let $B' = \pi^{-1}(H \cup E)$ with its reduced structure, an snc divisor. Then:

1. $\pi$ is an isomorphism over $U_1 \setminus E$, so each center of $\pi$ lies over $E$;
2. with $\mathcal{J} = I_1 \mathcal{O}_{Y'}$, $D_j = \operatorname{div}(\pi^* t_j)$ and $R_0 = \pi^* R$, we have $$\mathcal{J} = \mathcal{O}_{Y'}(-R_0) + \mathcal{O}_{Y'}(-D_1) + \dots + \mathcal{O}_{Y'}(-D_r),$$ and $R_0, D_1, \dots, D_r$ are supported in $B'$. So $\mathcal{J}$ is locally monomial: at each point $y \in Y'$, if $x_1, \dots, x_e$ are the equations of the components of $B'$ through $y$, then $\mathcal{J}_y$ is generated by monomials in $x_1, \dots, x_e$.

Lean: none yet

Status: proved here, given $\mathrm{Emb}_3^{\rm bd,iso}(k)$.

*Proof.* The triple $(U_1, H, E)$ is as in Definition 12.7.20: $H$ is a reduced hypersurface by Lemma 12.7.23, and no component of $H$ lies in $E$ by the definition of the $H_j$.

(1) By Lemma 12.7.23 the divisor $H + E$ is snc at each point of the open set $U_1 \setminus E$. So its non-snc locus lies in $E$, and the paragraph after Definition 12.7.20 shows that $\pi$ is an isomorphism over $U_1 \setminus E$.

(2) The $t_j$ generate $I_1 \otimes M$, so the $\pi^* t_j$ generate $\mathcal{J} \otimes \pi^* M$. The section $\pi^* t_j$ generates the subsheaf $\mathcal{O}(-D_j) \otimes \pi^* M$. So $\mathcal{J} = \sum_j \mathcal{O}(-D_j)$. The term $\mathcal{O}(-R_0)$ lies in $\mathcal{J}$ by Lemma 12.7.22, so adding it changes nothing. On $U_1$ we have $\operatorname{div}(t_j) = H_j' + V_j$, where $H_j'$ has support $H_j$ and $V_j$ is supported in $E$. So $D_j$ has support in $\pi^{-1}(H \cup E) = B'$, and so does $R_0 = \pi^*(mE)$. The ring $\mathcal{O}_{Y',y}$ is factorial, and the prime divisors through $y$ that lie in $B'$ are the $(x_i)$. So $\mathcal{O}(-D_j)_y = (x^a)$ for an exponent vector $a$, and the same holds for $R_0$. $\square$

**Example 12.7.25 (one hypersurface is not enough, rewrites Example 3.29.8).** The divisor that Lemma 12.7.24 resolves is the divisor of all the generators together. One general element of $I$ is not enough. Let $U = \mathbb{A}^4_k$ with coordinates $x, y, z, w$, and let $I = (x, y)$. To isolate the point, we skip Lemma 12.7.22, so $E = \emptyset$. Take the element $f = x + y^2$ of $I$. The hypersurface $V(f)$ is already smooth, so an embedded resolution of $V(f)$ with $E = \emptyset$ does nothing, and $I$ stays non-invertible. A general linear combination of $x$ and $y$ behaves in the same way. The resolution of one hypersurface makes $f \mathcal{O}$ monomial, but $I \mathcal{O} \supseteq f \mathcal{O}$ need not be monomial. Now use the two generators $t_1 = x$ and $t_2 = y$. Then $H = V(xy)$, which is snc. On $\mathbb{A}^4_k$ itself the ideal $(x, y)$ is monomial in the equations $x, y$ of the components of $H$, and Lemma 12.7.26 with $D = \{x = 0\}$ and $D' = \{y = 0\}$ blows up the plane $x = y = 0$. This blowup makes $I$ invertible.

Let $Y$ be a regular variety with an snc divisor $B = \sum_{i \in \Lambda} B_i$, where each $B_i$ is regular and possibly not connected. Write a divisor supported on $B$ as $D = \sum_i d_i B_i$. When we blow up a regular center $C$ that has normal crossings with $B$, the new snc divisor is the sum of the strict transforms of the $B_i$ and of the exceptional divisor $F$, which gets a new label. The method is that of Goward [Gow05]. We prove the case that we need, the case of two divisors.

**Lemma 12.7.26 (two divisors, rewrites Lemma 3.29.9).** Let $D$ and $D'$ be effective divisors supported on $B$, and put $\mathcal{K} = \mathcal{O}_Y(-D) + \mathcal{O}_Y(-D')$. There is a finite sequence of blowups $Y_n \to \dots \to Y_0 = Y$ such that:

1. each center is $B^{(l)}_i \cap B^{(l)}_j$ for two labels $i \ne j$ of the current snc divisor $B^{(l)}$, so it is regular and has normal crossings with $B^{(l)}$;
2. each center lies in the non-invertible locus of $\mathcal{K} \mathcal{O}_{Y_l}$, and in $\operatorname{Supp} D^{(l)} \cap \operatorname{Supp} D'^{(l)}$, where $D^{(l)}$ and $D'^{(l)}$ are the pullbacks;
3. $\mathcal{K} \mathcal{O}_{Y_n}$ is invertible.

Lean: none yet

Status: proved here. It holds in each characteristic, because the whole computation is with exponent vectors. Part 3 proves termination with the theorem of Dershowitz and Manna on multisets. We use a lexicographic count instead, which is elementary.

*Proof.* Put $G = \min(D, D')$, coefficient by coefficient, $A = D - G = \sum_i \alpha_i B_i$ and $A' = D' - G = \sum_i \beta_i B_i$. Then $\alpha_i \beta_i = 0$ for each $i$, and $\mathcal{K} = \mathcal{O}(-G) \bigl(\mathcal{O}(-A) + \mathcal{O}(-A')\bigr)$.

*The non-invertible locus.* Let $y \in Y$, and let $x_i$ be the local equations at $y$ of the $B_i$ through $y$. Then $\mathcal{K}_y = x^g (x^\alpha, x^\beta)$, where $\alpha$ and $\beta$ are the exponent vectors on the $B_i$ through $y$, with disjoint supports. A monomial ideal $(x^\alpha, x^\beta)$ in the regular local ring $\mathcal{O}_{Y,y}$ is principal if and only if one monomial divides the other. Indeed, if the ideal is principal, then by the lemma of Nakayama it is generated by one of its two generators, and $x^\alpha \in (x^\beta)$ means $\beta \le \alpha$, because the $x_i$ are pairwise non-associate primes of the factorial ring $\mathcal{O}_{Y,y}$. With disjoint supports this means $\alpha = 0$ or $\beta = 0$ at $y$. So the non-invertible locus of $\mathcal{K}$ is the union of the sets $B_i \cap B_j$ over the *bad pairs*: the pairs $(i, j)$ with $\alpha_i > 0$, $\beta_j > 0$ and $B_i \cap B_j \ne \emptyset$. The *weight* of a bad pair is $\alpha_i + \beta_j$.

*The step.* If there is no bad pair, $\mathcal{K}$ is invertible, and we stop. Otherwise choose a bad pair $(i, j)$ of maximal weight $S$, and blow up $C = B_i \cap B_j$. It is regular of codimension 2 and it is a stratum of $B$, so it has normal crossings with $B$. It lies in the non-invertible locus, and in $\operatorname{Supp} A \cap \operatorname{Supp} A' \subseteq \operatorname{Supp} D \cap \operatorname{Supp} D'$. This gives parts 1 and 2 for this step. Let $F$ be the exceptional divisor and $\pi$ the blowup. For $l \ne i, j$, no component of $C$ lies in $B_l$, because $B_i \cap B_j \cap B_l$ has codimension 3. So $\pi^* B_i = \tilde B_i + F$, $\pi^* B_j = \tilde B_j + F$, and $\pi^* B_l = \tilde B_l$ for $l \ne i, j$. Since $\alpha_j = \beta_i = 0$, the coefficients of $F$ in $\pi^* A$ and $\pi^* A'$ are $\alpha_i$ and $\beta_j$. After we subtract the new common part $\min(\alpha_i, \beta_j) F$, the new divisors $A_1$ and $A_1'$ have the old coefficients on the $\tilde B_l$. On $F$ the coefficient is $\alpha_i - \beta_j$ in $A_1$ and $0$ in $A_1'$ if $\alpha_i \ge \beta_j$, and $0$ in $A_1$ and $\beta_j - \alpha_i$ in $A_1'$ if $\beta_j > \alpha_i$.

*The new bad pairs.* First, $\tilde B_i \cap \tilde B_j = \emptyset$, because the blowup of the intersection of two transversal regular divisors separates their strict transforms. Second, for a pair $(l, m)$ of old labels other than $(i, j)$, we have $\tilde B_l \cap \tilde B_m \subseteq \pi^{-1}(B_l \cap B_m)$, so the pair is bad only if it was bad before, and then its weight is the same. Third, the pairs with $F$. Assume $\alpha_i > \beta_j$. The case $\beta_j > \alpha_i$ is symmetric, and if $\alpha_i = \beta_j$, then $F$ lies in no bad pair. Now $F$ is on the side of $A_1$, and a bad pair $(F, m)$ needs $\beta_m > 0$ and $F \cap \tilde B_m \ne \emptyset$. The second condition gives $C \cap B_m \ne \emptyset$, so $B_i \cap B_m \ne \emptyset$, and $(i, m)$ was a bad pair, of weight $\alpha_i + \beta_m \le S = \alpha_i + \beta_j$. So $\beta_m \le \beta_j$, and the weight of $(F, m)$ is $$\alpha_i - \beta_j + \beta_m \le \alpha_i < \alpha_i + \beta_j = S.$$

*Termination.* Let $S_0$ be the largest weight at the start. By the last paragraph, each step keeps the old weights or removes pairs, and it adds only pairs of weight less than the current maximum. So all weights stay at most $S_0$. For $1 \le s \le S_0$ let $c_s$ be the number of bad pairs of weight $s$, and consider the vector $c = (c_{S_0}, c_{S_0 - 1}, \dots, c_1)$. A step with maximal weight $S$ does not change $c_s$ for $s > S$, because there are no such pairs. It lowers $c_S$ by at least 1, because it removes the pair $(i, j)$ and adds no pair of weight $S$. It can change $c_s$ for $s < S$ in any way. So $c$ goes down strictly in the lexicographic order on $\mathbb{N}^{S_0}$. This order is a well order, by induction on $S_0$. So the process stops, and at the end there is no bad pair, which is part 3. $\square$

**Example 12.7.27 (the algorithm of Euclid).** Let $Y = \mathbb{A}^4_k$ with coordinates $x, y, z, w$, let $B_1 = \{x = 0\}$ and $B_2 = \{y = 0\}$, and let $D = 2B_1$ and $D' = 3B_2$. So $\mathcal{K} = (x^2, y^3)$. There is one bad pair, $(1, 2)$, of weight 5. Blow up the plane $x = y = 0$. In the chart $y = x y_1$ we get $\mathcal{K} = x^2 (1, x y_1^3)$, which is invertible. In the chart $x = x_1 y$ we get $\mathcal{K} = y^2 (x_1^2, y)$, with $F = \{y = 0\}$. Here $\beta_2 = 3 > \alpha_1 = 2$, so $F$ gets the coefficient 1 on the side of $D'$, and the new bad pair $(\tilde B_1, F)$ has weight $2 + 1 = 3 < 5$. The next blowup, of $x_1 = y = 0$, gives in one chart the ideal $x_1 (x_1, y_2)$ with the new bad pair of weight $1 + 1 = 2$, and the third blowup makes $\mathcal{K}$ invertible. The weights are $5, 3, 2$, and the count vectors $(c_5, \dots, c_1)$ are $(1,0,0,0,0)$, $(0,0,1,0,0)$, $(0,0,0,1,0)$ and $0$. The exponents follow the algorithm of Euclid on $(2, 3)$.

We now merge the divisors of Lemma 12.7.24. We keep the center of each blowup over $E$, and for this the order of the merges matters.

**Corollary 12.7.28 (merging with control of the centers, rewrites Corollary 3.29.10).** In the situation of Lemma 12.7.24 there is a composite $\psi \colon W \to Y'$ of blowups along regular centers such that $\mathcal{J} \mathcal{O}_W$ is invertible, each center lies over $\operatorname{Supp} R_0 \subseteq \pi^{-1}(E)$, and $W$ is a regular quasi-projective $4$-fold.

Lean: none yet

Status: proved here.

*Proof.* Put $G_0 = R_0$ and $\psi_0 = \mathrm{id}$. Suppose that we have $\psi_{k-1} \colon W_{k-1} \to Y'$, a composite of blowups along strata of the transforms of $B'$, such that $\mathcal{O}(-R_0) + \mathcal{O}(-D_1) + \dots + \mathcal{O}(-D_{k-1})$ pulls back to an invertible ideal $\mathcal{O}(-G_{k-1})$, with $G_{k-1}$ supported on the total transform $B^{(k-1)}$ of $B'$, which is snc. Then $\mathcal{O}(-\psi_{k-1}^* R_0) \subseteq \mathcal{O}(-G_{k-1})$, so $G_{k-1} \le \psi_{k-1}^* R_0$, and $\operatorname{Supp} G_{k-1} \subseteq \operatorname{Supp} \psi_{k-1}^* R_0$. Apply Lemma 12.7.26 to $G_{k-1}$ and $\psi_{k-1}^* D_k$, which are supported on $B^{(k-1)}$. Its centers lie in the support of the pullback of $G_{k-1}$, so over $\operatorname{Supp} R_0$. After it, $\mathcal{O}(-G_{k-1}) + \mathcal{O}(-D_k)$ pulls back to an invertible ideal $\mathcal{O}(-G_k)$, and the hypothesis holds for $k$. After the step $k = r$, the pullback of $\mathcal{J}$ is invertible. The centers are strata of snc divisors, so they are regular, and the blowup of a regular variety along a regular center is regular. Blowups keep quasi-projectivity. $\square$

If we merged $D_k$ and $D_l$ directly, Lemma 12.7.26 would blow up components of $\tilde H_k \cap \tilde H_l$, which lie over $U_1 \setminus E$, where $I_1$ is already invertible. Then the isomorphism clause would fail.

**Theorem 12.7.29 (Emb$_3^{\rm bd,iso}$ gives Princ$_4^{\rm bl}$, rewrites Theorem 3.29.11).** Let $k$ be an algebraically closed field, and assume $\mathrm{Emb}_3^{\rm bd,iso}(k)$, or only $\mathrm{Emb}_3^{\rm bd,iso,irr}(k)$. Then $\mathrm{Princ}_4^{\rm bl}(k)$ holds: for each regular quasi-projective $4$-fold $U$ over $k$ and each nonzero coherent ideal $I = \mathcal{O}_U(-D) I'$ on $U$ there is a composite $\sigma \colon W \to U$ of blowups along regular centers, all over $V(I')$, with $W$ regular and $I \mathcal{O}_W$ invertible. In particular, $\mathrm{Princ}_4^{\rm w}(k)$, the kernel K1, holds.

Lean: `Singularity.weakPrincipalization_of_embeddedResolution` (the statement only, for infinite perfect fields, with the Lean forms of the two statements)

Lean does not prove this theorem. Box E6 only applies it: `Singularity.T8FundamentalRoute.weakPrincipalizationFour_of_embeddedResolution_of_isAlgClosed` takes the named Prop `Singularity.weakPrincipalization_of_embeddedResolution` as a hypothesis and specializes it to an algebraically closed field. So Theorem 3.29.11 enters the Lean route as a named hypothesis.

Status: proved here, given its hypothesis, which is open in characteristic $p$. Two steps are cited: the embedded resolution of surfaces of [CJS20] in Lemma 12.7.22, and the theorem of Bertini in Lemma 12.7.23, in the form that the proof of [Har, Chapter II, Theorem 8.18] gives. Part 3 proves the theorem over each infinite field over which each regular $4$-fold is smooth. Over an algebraically closed field this condition holds.

*Proof.* Step 1 (snc cosupport). By Lemma 12.7.21 we may assume $\mathrm{Emb}_3^{\rm bd,iso}(k)$. Replace $I$ by $I'$, and let $X = V(I')_{\rm red}$. Lemma 12.7.22 gives $\rho \colon U_1 \to U$ with centers over $X$, the snc divisor $E = \rho^{-1}(X)_{\rm red}$, and $R$ with $\mathcal{O}(-R) \subseteq I_1$.

Step 2 (generators). Lemma 12.7.23 gives generators $t_1, \dots, t_r$ of $I_1 \otimes M$ such that $H = H_1 + \dots + H_r$ is reduced and snc on $U_1 \setminus E$.

Step 3 (embedded resolution). Lemma 12.7.24 gives $\pi \colon Y' \to U_1$, with centers over $E$, such that $\mathcal{J} = I_1 \mathcal{O}_{Y'}$ is locally monomial for the snc divisor $B'$.

Step 4 (combinatorial blowups). Corollary 12.7.28 gives $\psi \colon W \to Y'$ with centers over $\pi^{-1}(E)$ and with $\mathcal{J} \mathcal{O}_W = I' \mathcal{O}_W$ invertible.

Put $\sigma = \rho \circ \pi \circ \psi$. Then $I \mathcal{O}_W = \mathcal{O}_W(-\sigma^* D) \cdot I' \mathcal{O}_W$ is invertible. Each center of $\sigma$ maps into $X = V(I')_{\rm red}$. A composite of blowups whose centers map into $X$ is an isomorphism over $U \setminus X$, by induction on the number of blowups. So $\sigma$ is a composite of blowups along regular centers over $V(I')$, and $W$ is regular. By Definition 12.7.10, $\mathrm{Princ}_4^{\rm bl}(k)$ gives $\mathrm{Princ}_4^{\rm w}(k)$. $\square$

**Remark 12.7.30 (the very weak form and the gaps, after Theorem 3.29.12 and the list of gaps in Section 3.29).** Without the isomorphism clause the proof is simpler. Theorem 3.29.12 shows that $\mathrm{Emb}_3^{\rm bd}$ gives a composite of blowups along regular centers that makes $I$ invertible, over each field, with any generators $t_j$, without Lemma 12.7.22 and without Bertini. This very weak form is enough for Steps 2 and 3 of Construction 12.7.11, but Step 5 of Theorem 12.7.13 needs the isomorphism clause. Part 3 lists four gaps between these steps and the strong statements. (G1) Route J of research note 77 (Remark 3.29.4) derives $\mathrm{Emb}_3^{\rm bd}$ from two further statements, $\mathrm{MD}_3$ and $\mathrm{SNC}_3$, which are not proved in characteristic $p$. Its output is $\mathrm{Emb}_3^{\rm bd}$ and not $\mathrm{Emb}_3^{\rm bd,iso}$. (G2) Theorem 12.7.29 needs the global form of $\mathrm{Emb}_3^{\rm bd,iso}$, not a local or valuative form. (G3) Lemma 12.7.23 needs Bertini, which is not a problem over an algebraically closed field, but is a problem over finite or imperfect fields. (G4) The strong form $\mathrm{Princ}_4$ does not come out, because the centers of Lemmas 12.7.22 and 12.7.24 and of Corollary 12.7.28 can lie outside the non-invertible locus of the transform of $I$. By Theorem 12.7.13, the strong form is not needed for the route.

### The route in one statement

**Corollary 12.7.31 (the conditional route).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Assume $\mathrm{Emb}_3^{\rm bd,iso}(k)$, and assume that for each triple $(V_0, V_1, N)$ over $k$ the choices in Construction 12.7.11 can be made so that (A$^{\rm w}$) holds. Then:

1. $\mathrm{Princ}_4^{\rm w}(k)$ and $\mathrm{Fund}_4(k)$ hold;
2. Target T8 holds for each $4$-fold over $k$;
3. if in addition $\mathrm{LU}_4^-(k)$ holds, then $\mathrm{Reg}_4(k)$ and $\mathrm{Res}_4^{\rm pr}(k)$ hold.

Lean: `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_embeddedResolution` (part 1, for $\mathrm{Fund}_4$) and `Singularity.T8FundamentalRoute.patchFourAlgClosed_of_embeddedResolution` (part 2), for the models of Zariski, over all algebraically closed fields of characteristic $p$ at once. Both are proved with named hypotheses: Theorem 3.29.11 in the form `Singularity.weakPrincipalization_of_embeddedResolution`, $\mathrm{Emb}_3^{\rm bd,iso}$, Step 5 of the proof of Theorem 12.7.13, K2 and `CompleteNormalCompletion`. Part 2 also takes `ModelRestriction`. Lean does not prove Theorem 3.29.11. Part 3 is not in Lean.

Status: proved here, as an implication. Its hypotheses are open. It does not give $\mathrm{Res}_4^{\rm iso}(k)$ (Remark 12.7.5).

*Proof.* Theorem 12.7.29 gives $\mathrm{Princ}_4^{\rm w}(k)$. Theorem 12.7.13 gives $\mathrm{Fund}_4(k)$. Proposition 12.1.7 gives Target T8. Theorem 12.7.2 gives part 3. $\square$

### Exercises

1. Let $X = \mathbb{A}^2_k$ with coordinates $x, y$. Show that the identity of $X$ is the blowup of $(x)$ and also the blowup of $\mathcal{O}_X$. Explain why the proof of Lemma 12.7.6 replaces $(x)$ by $\mathcal{O}_X$. Then let $G$ be the origin, and write the blowup of the origin as $\mathrm{Bl}_J X$ with $V(J) = G$.
2. Prove the claim of Remark 12.7.14, part 3, that $\pi^{-1}(U_0) = V_2$ when $V_0$ is regular. Then show that $V_2$ is regular and dominates $V_0$ and $V_1$, and deduce the conclusion of $\mathrm{Fund}_4$ for $(V_0, V_1, N)$ directly. Hint: Step 2 of Construction 12.7.11.
3. In Example 12.7.17, list all the open sets that contain $p$, and check for each one that statement 1 of Theorem 12.7.15 fails. Then remove the point $q$ from $A$, and find an open set $\tilde U$ as in statement 1.
4. Let $X$ be a topological space with $\Gamma_1, \dots, \Gamma_n$ as in Theorem 12.7.15. Show that the set $\mathrm{Bad}$ of the proof can be computed by at most $n$ rounds of the rule "add $i$ if $\Gamma_i$ meets $A \setminus U$, or if $i \to j$ for some $j$ already in $\mathrm{Bad}$".
5. Let $K = k(x, y)$, let $V_0 = V_1 = \mathbb{P}^2_k$, and let $\nu$ be the order of vanishing along the exceptional curve of the blowup of a point. Follow the proof of Proposition 12.7.18 for $N_0 = \{\nu\}$, and show that $W$ can be taken to be the blowup of the point.
6. Compute all the charts of the three blowups of Example 12.7.27, and check that the final ideal is invertible in each chart. Do the same for $\mathcal{K} = (x^3, y^5)$, and compare the weights with the steps of the algorithm of Euclid on $(3, 5)$.
7. In Lemma 12.7.26, show that $\mathbb{N}^m$ with the lexicographic order is well ordered. Hint: induction on $m$, and look at the first coordinate of a decreasing sequence.
8. Show that the strong form $\mathrm{Princ}_4$ implies $\mathrm{Princ}_4^{\rm bl}$, and that $\mathrm{Princ}_4^{\rm bl}$ implies $\mathrm{Princ}_4^{\rm w}$. Hint: Lemma 12.7.9 and Definition 12.7.10.

### What this section does not prove

- It does not prove $\mathrm{Fund}_4$, $\mathrm{Princ}_4^{\rm w}$ (K1), the condition (A$^{\rm w}$) (K2), $\mathrm{Emb}_3^{\rm bd,iso}$ or $\mathrm{LU}_4^-$ in characteristic $p$. Each of them is open. Section 12.8 discusses the open kernels.
- It does not prove Target T8. Corollary 12.7.31 proves it only under open hypotheses.
- It does not prove that a regular modification of a $4$-fold can be replaced by a resolution that is an isomorphism over the regular locus. Proposition 12.7.4 reduces this to integral $4$-folds, and the rest is open (Remark 12.7.5).
- It does not prove the embedded resolution of surfaces of [CJS20] that Lemma 12.7.22 uses, and it does not write out the proof of the theorem of Bertini that Lemma 12.7.23 uses.
- It does not reprove Claim A, Lemma 3.24.11, the toric computations of Construction 3.24.19 and Theorem 3.24.20, or Remark 3.67.15. It cites them from Part 3.
- It does not give the strong form $\mathrm{Princ}_4$ from $\mathrm{Emb}_3^{\rm bd,iso}$ (gap G4).

### Status

- Definition 12.7.1 collects statements of Section 3.24 and Section 3.67. Each of its parts 1 to 4 is open in characteristic $p$ for 4-folds.
- Theorem 12.7.2 is proved here, given $\mathrm{LU}_4^-(k)$ and $\mathrm{Fund}_4(k)$. It is the first half of Theorem 3.24.4 and the argument of [Cut09, Theorems 16.1 and 16.2]. Its Lean form is a statement only. Part 1, in the form with complete normal models, is proved in Lean with `CompleteNormalCompletion` as a hypothesis (box E3).
- Example 12.7.3 is proved here.
- Proposition 12.7.4 is proved here, with Proposition 1.3.3 of Volume 9 and the theorem of Cossart and Piltant (Theorem 2.1.4 of Volume 9), which is cited. The statement `Singularity.StrongResolutionOfRegularModificationFour` itself is open (Remark 12.7.5).
- Lemmas 12.7.6, 12.7.7, 12.7.8 and 12.7.9 are proved here.
- Definition 12.7.10 states K1, which is open.
- Construction 12.7.11 and Theorem 12.7.13 are proved here, given $\mathrm{Princ}_4^{\rm w}(k)$ and (A$^{\rm w}$). Theorem 12.7.13 is Proposition 12.1.12 with a full proof. It is a result of this project, not yet in a journal. In Lean it is box E5 of tamnd/singularity-lean#686, proved for the models of Zariski with `CompleteNormalCompletion` and Step 5 as named hypotheses. Box A1n proves part 2 and the last sentence with Step 5 as the only named hypothesis besides K1 and K2. Step 5 is open in Lean, and the construction is not in Lean.
- Definition 12.7.12 states the condition of K2, which is open.
- Theorem 12.7.15 and Corollary 12.7.16 are proved here and in Lean.
- Example 12.7.17 is proved here.
- Proposition 12.7.18 is proved here, with no open hypothesis. In Lean it is box E7, proved for the models of Zariski with `CompleteNormalCompletion` as a hypothesis, which is a known theorem.
- Remark 12.7.19 cites computations of Part 3.
- Definition 12.7.20 states the forms of $\mathrm{Emb}_3$, which are open.
- Lemma 12.7.21 is proved here. Lemma 12.7.22 is proved here, given [CJS20]. Lemma 12.7.23 is proved here, given the theorem of Bertini. Lemma 12.7.24 is proved here, given $\mathrm{Emb}_3^{\rm bd,iso}$. Lemma 12.7.26 and Corollary 12.7.28 are proved here, in each characteristic.
- Examples 12.7.25 and 12.7.27 are proved here.
- Theorem 12.7.29 is proved here, given $\mathrm{Emb}_3^{\rm bd,iso}(k)$, with the two cited steps above. Its Lean form is a statement only. Box E6 applies it in Lean as a named hypothesis, and it does not prove it.
- Corollary 12.7.31 is proved here, as an implication between open statements. Parts 1 and 2 are in Lean for the models of Zariski, with Theorem 3.29.11, $\mathrm{Emb}_3^{\rm bd,iso}$, Step 5, K2 and the two known statements of box E9 as named hypotheses.

### Notes and references

The route is the route of Cutkosky in dimension 3 [Cut09], written for dimension 4 in Section 3.24. The repair of Claim A and the condition (A$^{\rm w}$) are from Section 3.24. Lemma 3.25.3, which shows that weak principalization is enough, is from Section 3.25. The chain criterion is from Section 3.67, with its Lean proof in Singularity/Scheme/PatchingChains.lean of the Lean work. The passage from embedded resolution to weak principalization is from Section 3.29. The numbers of [Cut09] are those of the journal version, as in all of Part 12. The Notes of Section 12.6 map them to arXiv version 3.

- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: the proofs of Theorems 15.1, 16.1 and 16.2, through Sections 3.24 and 12.6. Cited: Section 17 and Lemma 17.1, for the isomorphism over the regular locus in dimension 3.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used through Theorem 2.1.4 of Volume 9, in Proposition 12.7.4.
- [Cos92] V. Cossart, Modèle projectif régulier et désingularisation, Math. Ann. 293 (1992). Cited in Remark 12.7.5 for the method that gives the isomorphism over the regular locus in dimension 3. Not opened.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, LNM 2270 (2020). Used: the proof of Corollary 0.4, with Theorem 0.3 for an empty boundary, through Sections 3.25 and 3.29, in Lemma 12.7.22.
- [Gow05] R. Goward, A simple algorithm for principalization of monomial ideals, Trans. Amer. Math. Soc. 357 (2005). The method of Lemma 12.7.26. We prove the case of two divisors.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Chapter II, Lemma 7.9, Proposition 7.10(b), Proposition 7.14, Theorem 7.17, Theorem 5.17, Exercise 5.15, Exercise 4.9, Section 8 and the proof of Theorem 8.18.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II, Van Nostrand 1960. Used through Volume 3: valuation rings that dominate a local domain.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 11.5 (a normal Noetherian domain is the intersection of its localizations at primes of height 1), Theorem 14.2 (parameters of a regular quotient), Theorem 20.3 (a regular local ring is factorial).
- [Stacks] The Stacks project. Used: Tag 0200 (Chow's lemma).
- The theorem of Bertini for a nonsingular locally closed subvariety in characteristic $p$ is due to Jouanolou, Théorèmes de Bertini et applications (1983). This source is not in the list of sources of the handbook. We use only the form that the proof of [Har, Chapter II, Theorem 8.18] gives.
