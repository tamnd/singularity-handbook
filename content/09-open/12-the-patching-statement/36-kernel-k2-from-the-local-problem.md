---
title: Kernel K2 from the local problem at closed points
nodes: [SG000000BV, SG000000C9, SG000000CC, SG0000001J]
sources: [CP19, Lip78, Har, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Kernel K2 from the local problem at closed points

Section 12.32 reduced the kernel K1 to a local problem. Theorem A (Theorem 12.32.17) gives a projective principalization that is good away from finitely many closed points. At each such point $s$ the model is fixed over the punctured spectrum of $\mathcal{O}_{X, s}$, and it is good there. The statement $\mathrm{RelPrinc}_{4, \rm closed}(k)$ (Definition 12.32.20) asks that the model can be repaired over $s$ without a change over the punctured spectrum. Theorem C (Theorem 12.32.22) shows that this local statement gives K1. In this section we show that it also gives the kernel K2.

The kernel K2 asks for choices in Steps 2 and 3 of Construction 12.7.11 such that the condition (A$^{\rm w}$) of Definition 12.7.12 holds (Conjecture 12.1.10). Section 12.26 reduced it, under K1, to a resolution statement on an open set of $V_2$. Fix a choice in Step 2. The statement (RB$_A^{\rm w}$) of Definition 12.26.5 asks for a regular projective modification of the open set $A_a$ of $V_2$ over the bad part of $V_1$. Its non-isomorphism locus must have a closure that stays away from the set $L$. Under K1, (RB$_A^{\rm w}$) gives K2 for the triple (Corollary 12.26.19, part 4). Problem 12.26.52 asks, in items 1, 2, 8 and 9, how to get (RB$_A^{\rm w}$).

Two facts make the local problem fit. First, $A_a$ is a blowup $\mathrm{Bl}_{\mathcal{K}} U_a$ of a regular quasi-projective 4-fold, and its bad image in the sense of Section 12.32 is $\alpha(B^{\rm bad})$. If this set is finite, then the induction of Theorem C runs on the model $A_a$ itself, and its output is a regular model that changes $A_a$ only over finitely many closed points of $V_1$. Such a change cannot reach $L$, because $L$ lies over the singular locus of $V_1$. Second, the set $\alpha(B^{\rm bad})$ can be made finite by a change of the choice in Step 2. The tools are the resolution of excellent surfaces of Lipman, the projective resolution in dimension 3 of Section 12.35, and the relative projective extension of Section 12.32. This step uses neither K1 nor the local problem.

The main results are these.

1. Proposition 12.36.3. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is equivalent to a pure resolution statement $\mathrm{RelRes}_{4, \rm closed}(k)$: a normal scheme that is projective and birational over $\operatorname{Spec} \mathcal{O}_{X, s}$ and regular over the punctured spectrum has a regular projective modification that changes nothing over the punctured spectrum.
2. Theorem 12.36.5. Fix a choice in Step 2 with $\alpha(B^{\rm bad})$ finite. Then $\mathrm{RelPrinc}_{4, \rm closed}(k)$ gives (RB$_A^{\rm w}$) and K2 for the triple. Repairs in blowup form at the germs of $A_a$ over the points of $\alpha(B^{\rm bad})$ suffice.
3. Theorem 12.36.8. Theorem R (Theorem 12.32.15) holds for every model that is good off a curve, with no condition on how the model was built. This answers the remark after Theorem 12.32.15.
4. Theorem 12.36.14. For every choice in Step 2 there is a projective birational $h \colon V_2^+ \to V_2$, an isomorphism over $\mathrm{Reg}\, V_2$, with $V_2^+$ normal, such that the singular points of $V_2^+$ over $\mathrm{Reg}\, V_1$ map to finitely many closed points of $V_1$.
5. Theorem 12.36.16 and Corollary 12.36.17. Let $k$ be any field. Then $\mathrm{RelPrinc}_{4, \rm closed}(k)$ implies $\mathrm{K1}(k)$, and it implies (RB$_A^{\rm w}$) and K2 for every triple and every choice in Step 2. In particular it implies K2 in the wide sense (Definition 12.23.2).
6. Corollary 12.36.18. Let $k$ be algebraically closed of characteristic $p > 0$. Then $\mathrm{RelPrinc}_{4, \rm closed}(k)$ implies $\mathrm{Fund}_4$ over $k$ and $\mathrm{T8}(k)$ (Definition 12.13.1), that is, Target T8 (Conjecture 12.1.1) for every variety of dimension 4 over $k$.

So over an algebraically closed field Target T8 reduces to one local statement, and Section 12.42 extends this to every field. This is a conditional reduction, not a proof of Target T8. The statement $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open in characteristic $p$. It is a genuine 4-dimensional local resolution problem, of the same strength as the statement $\mathrm{R}^{\rm reg}(k)$ of Definition 12.20.118 restricted to germs (Remark 12.36.19). It is not a 3-dimensional statement in disguise.

An earlier version assumed that the field is algebraically closed, because Section 12.26 and the results of Sections 12.16, 12.20 and 12.23 that its lemmas use state this in their conventions. Section 12.42 rechecks these results over an arbitrary field. So Theorem 12.36.16 and Corollary 12.36.17 hold over every field, and Theorem 12.42.2 gives $\mathrm{T8}(k)$ from $\mathrm{RelPrinc}_{4, \rm closed}(k)$ for every field $k$. The local problem over $\bar k$ still does not give $\mathrm{T8}(k)$ for a field $k$ that is not algebraically closed. That step is the kernel K5 (Conjecture 12.13.2), which Theorem 12.13.14 reduces to the two parts of Conjecture 12.13.13.

We say which parts are proved and which parts are cited. The external inputs are [CP19, Proposition 4.4] through Theorem 12.21.2, the resolution of excellent surfaces of Lipman [Lip78] through Theorem 12.5.7, the factorization of birational morphisms of regular surfaces [Stacks, Tag 0C5R], and Theorem 12.35.1, which rests on [CP19, Theorem 1.1]. The other tools are standard facts from [Har], [Mat] and [Stacks]. No item depends on a computer. The results come from a research note of this project and two referee reports on it. The corrections are listed in the Status.

### Conventions

We keep the conventions of Section 12.26. The field $k$ is any field, of characteristic $p \ge 0$, and K1 means $\mathrm{K1}(k)$ of Definition 12.13.15, part 2. Section 12.42 checks that the results of Sections 12.16, 12.20, 12.23 and 12.26 that we use hold over every field. Only the paragraph on $\mathrm{R}^{\rm reg}(k)$ after Remark 12.36.4, Corollary 12.36.18 and the three tests assume that $k$ is algebraically closed, and they say so. We fix a triple $(V_0, V_1, N)$ as in Definition 12.6.1, with $U_i = \mathrm{Reg}\, V_i$, and we use the notation of Construction 12.7.11: the join $\Gamma = \mathrm{Bl}_I V_0$, the ideal $I|_{U_0} = \mathcal{O}(-D) I'$ of Lemma 12.7.9, and for a choice in Step 2 the model $V_2$ with $\pi \colon V_2 \to V_0$ and $\alpha \colon V_2 \to V_1$. We put $U_2 = \mathrm{Reg}\, V_2$, $A = \alpha^{-1}(U_1)$, $B = A \setminus U_2$ and $L = \alpha^{-1}(\mathrm{Sing}\, V_1) \cap \pi^{-1}(U_0)$. Since $\pi^{-1}(U_0) \cong W_0$ is regular, $L \subseteq \pi^{-1}(U_0) \subseteq U_2$.

From Section 12.26 we use the non-isomorphism locus $Z_\alpha \subseteq U_1$ (Proposition 12.23.3), its splitting $Z_\alpha = Z^{\rm bad} \sqcup Z^{\rm good}$ (Definition 12.26.3), and the sets $U_a = U_1 \setminus Z^{\rm good}$, $A_a = \alpha^{-1}(U_a)$, $B^{\rm bad} = B \cap \alpha^{-1}(Z^{\rm bad}) = B \cap A_a$ and $A^\circ = \alpha^{-1}(U_1 \setminus Z_\alpha)$. We put
$$Q_a = \overline{\alpha^{-1}(Z^{\rm bad})} \cap L,$$
with the closure in $V_2$, as in Lemma 12.26.20. We write $V_2 = \mathrm{Bl}_{\mathcal{K}} V_1$ for an ideal $\mathcal{K}$ of Step 3, and we write $\mathcal{K}$ also for its restriction to $U_a$, so that $A_a = \mathrm{Bl}_{\mathcal{K}} U_a$.

A *choice in Step 2* is a choice in the standard sense or in the wide sense (Definition 12.23.2), as in Section 12.26. For a projective birational morphism $f \colon W \to A_a$, the set $N_f \subseteq A_a$ is the set of points over which $f$ is not a local isomorphism, as before Lemma 12.26.20. It is closed in $A_a$.

From Section 12.32 we use models, good points and the bad image (Definition 12.32.1), CP sequences, Lemma B (Lemma 12.32.13) and the induction of Theorem C. For a scheme $X$ and a point $x$ we put $X_x = \operatorname{Spec} \mathcal{O}_{X, x}$. A morphism is *projective* in the sense of Hartshorne, as in Section 12.32. All schemes in this section are Noetherian. We use often that a variety over $k$ is a Jacobson scheme: a point that is closed in an open subset of a variety is a closed point of the variety, and a morphism of schemes of finite type over $k$ sends closed points to closed points.

### The local problem in two forms

We first record two simple facts about blowups, then restate the local problem.

**Lemma 12.36.1 (blowups and the bad image of $A_a$).**

1. Let $M$ be an integral Noetherian scheme, $\mathcal{J}$ a nonzero coherent ideal on $M$ and $O \subseteq M$ open. Then $\mathrm{Bl}_{\mathcal{J}} M \to M$ is an isomorphism over $O$ if and only if $\mathcal{J}|_O$ is invertible.
2. Fix a choice in Step 2. The ideal $\mathcal{K}$ on $U_a$ is nonzero, its invertible locus is $U_a \setminus Z^{\rm bad}$, and its non-invertible locus is $Z^{\rm bad}$. The morphism $A_a \to U_a$ is a model of $(U_a, \mathcal{K})$ in the sense of Section 12.32, it is an isomorphism over $U_a \setminus Z^{\rm bad}$, and its bad image is $\alpha(B^{\rm bad})$. This set is closed in $U_a$ and lies in $Z^{\rm bad}$.

Lean: none.

Status: proved here.

*Proof.* (1) If $\mathcal{J}|_O$ is invertible, then the blowup does nothing over $O$ [Har, Chapter II, Proposition 7.13]. Conversely, the ideal $\mathcal{J} \mathcal{O}_{\mathrm{Bl}}$ is invertible. If the blowup is an isomorphism over $O$, this ideal over $O$ is $\mathcal{J}|_O$, so $\mathcal{J}|_O$ is invertible.

(2) The ideal $\mathcal{K}$ is nonzero because $A_a$ is integral and birational over $U_a$. By part 1, the invertible locus of $\mathcal{K}$ is the largest open set over which $\alpha$ is an isomorphism. In $U_a$ this is $U_a \setminus (Z_\alpha \cap U_a) = U_a \setminus Z^{\rm bad}$, by Proposition 12.23.3 and Lemma 12.26.4, part 2. The scheme $U_a$ is an integral regular quasi-projective 4-fold, and $A_a \to U_a$ is projective and birational with $A_a$ integral, so it is a model. The ideal $\mathcal{K} \mathcal{O}_{A_a}$ is invertible, so by (12.32.1) the bad image is $\alpha(\mathrm{Sing}\, A_a)$. Now $\mathrm{Sing}\, A_a = A_a \setminus U_2 = B \cap A_a = B^{\rm bad}$ by Lemma 12.26.4, part 3. The set is closed and lies in $Z^{\rm bad}$ by Lemma 12.32.2, part 2. $\square$

Now the local problem. Recall the setting of Definition 12.32.20. The scheme $X$ is an integral regular quasi-projective 4-fold over a field $k$, $s$ is a closed point of $X$, $X_s = \operatorname{Spec} \mathcal{O}_{X, s}$, and $X_s^* = X_s \setminus \{s\}$ is the punctured spectrum.

**Definition 12.36.2 ($\mathrm{RelRes}_{4, \rm closed}$).** Let $k$ be a field. $\mathrm{RelRes}_{4, \rm closed}(k)$ is the statement: let $X$ be an integral regular quasi-projective 4-fold over $k$, let $s$ be a closed point of $X$, and let $f \colon Y \to X_s$ be a projective birational morphism with $Y$ normal and integral such that $Y^* = f^{-1}(X_s^*)$ is regular. Then there is a projective birational morphism $g \colon Y' \to Y$ with $Y'$ regular and integral such that $g$ is an isomorphism over $Y^*$.

Lean: none.

Status: definition.

The morphism $f$ itself need not be an isomorphism over $X_s^*$. Only $g$ must be an isomorphism over $Y^*$. So $\mathrm{RelRes}_{4, \rm closed}$ is a resolution of singularities of $Y$ by a modification over the closed fibre $f^{-1}(s)$.

**Proposition 12.36.3 ($\mathrm{RelPrinc}$ is a resolution statement).** Let $k$ be a field. Then $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds if and only if $\mathrm{RelRes}_{4, \rm closed}(k)$ holds.

Lean: none.

Status: proved here.

*Proof.* Assume $\mathrm{RelRes}_{4, \rm closed}(k)$, and let $(X, I, s, f \colon Y \to X_s)$ be an input of Definition 12.32.20. The ideal $I \mathcal{O}_Y$ is nonzero, because $Y$ is integral and dominates $X_s$. So $\mathrm{Bl}_{I \mathcal{O}_Y} Y$ is integral, projective and birational over $Y$. Let $Y_1$ be its normalization. The scheme $Y$ is of finite type over the excellent ring $\mathcal{O}_{X, s}$, so it is excellent, and the normalization is finite. So $Y_1 \to Y$ is projective [Har, Chapter II, Exercise 4.9] and birational, and $Y_1$ is normal and integral. Over $Y^*$ the ideal $I$ is invertible by (H2), so the blowup is an isomorphism there by Lemma 12.36.1, part 1. The scheme $Y^*$ is regular, hence normal, so the normalization is an isomorphism over it too. So $Y_1 \to Y$ is an isomorphism over $Y^*$, and $Y_1 \times_{X_s} X_s^* \cong Y^*$ is regular. Hence $Y_1 \to X_s$ satisfies the hypotheses of $\mathrm{RelRes}_{4, \rm closed}(k)$, which gives $g_1 \colon Y' \to Y_1$ with $Y'$ regular and integral, an isomorphism over $Y^*$. The ideal $I \mathcal{O}_{Y_1}$ is invertible, and its pullback to the integral scheme $Y'$ along a dominant morphism is invertible. The composite $Y' \to Y$ is projective, birational, and an isomorphism over $Y^*$. So it is a repair.

Conversely, assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and let $f \colon Y \to X_s$ be as in Definition 12.36.2. The scheme $X_s$ is affine, so $\mathcal{O}_{X_s}$ is ample, and Corollary 12.32.14 gives $Y \cong \mathrm{Bl}_K X_s$ over $X_s$ for a nonzero ideal $K$ of $\mathcal{O}_{X, s}$. Choose an affine open set $X_0 = \operatorname{Spec} R$ that contains $s$, and generators of $K$. After multiplication by units of $\mathcal{O}_{X, s}$ the generators lie in $R$, say $r_1, \dots, r_m$. Put $I = (r_1, \dots, r_m) \mathcal{O}_{X_0}$. It is a nonzero coherent ideal on the integral regular quasi-projective 4-fold $X_0$, and $I \mathcal{O}_{X, s} = K$. Let $Z$ be its non-invertible locus. If $s \notin Z$, then $K$ is invertible, $Y = X_s$ is regular, and $g = \mathrm{id}$ works. Otherwise $s \in Z$. The non-invertible locus of $K$ on $X_s$ is $Z \cap X_s$, so (H1) holds by Lemma 12.36.1, part 1. The scheme $Y^*$ is regular by hypothesis, and $I \mathcal{O}_Y = K \mathcal{O}_Y$ is invertible because $Y$ is the blowup of $K$. So (H2) holds, and $(X_0, I, s, f)$ is an input. A repair of it is a projective birational $g \colon Y' \to Y$ with $Y'$ regular and integral, an isomorphism over $Y^*$. $\square$

**Remark 12.36.4 (on Proposition 12.36.3).**

1. For an input whose model is a blowup $\mathrm{Bl}_K X_s$, hypothesis (H1) is automatic, by Lemma 12.36.1, part 1. By Corollary 12.32.14 every input has this form. So the only role of (H1) is to say which models occur over $X_s^*$, and that role is already played by the blowup form.
2. The proof of the second implication does not use that $Y$ is normal. So $\mathrm{RelRes}_{4, \rm closed}(k)$ for integral $Y$ that are regular over $X_s^*$ is equivalent to the statement for normal $Y$: normalize first, as in the proof of the first implication.
3. Corollary 12.32.14 writes every repair as $\mathrm{Bl}_{K'} Y$, but it does not give $V(K') \subseteq f^{-1}(s)$. So it does not show that every repair can be put in blowup form. This is open for one input (Remark 12.32.27). Under $\mathrm{SP}^{\rm w}$ it holds (Proposition 12.50.11), and the global forms are equivalent (Theorem 12.50.14). The proof of Lemma 12.7.6 would need $Y$ to be factorial along the closed fibre.

The local problem is at least as strong as a familiar resolution statement in one direction. Let $k$ be algebraically closed. Then $\mathrm{R}^{\rm reg}(k)$ (Definition 12.20.118) implies $\mathrm{RelRes}_{4, \rm closed}(k)$. Indeed, let $f \colon Y \to X_s$ be as in Definition 12.36.2. Write $Y = \mathrm{Bl}_K X_s$ (Corollary 12.32.14) and spread $K$ out to an ideal $I$ on an affine neighbourhood $X_0$ of $s$, as in the proof of Proposition 12.36.3. The normalization $Y_0$ of $\mathrm{Bl}_I X_0$ is a normal 4-fold, projective and birational over the regular quasi-projective 4-fold $X_0$. Normalization commutes with localization, so $Y_0 \times_{X_0} X_s$ is the normalization of $Y$, which is $Y$. $\mathrm{R}^{\rm reg}(k)$ gives a regular $Y'_0$, projective and birational over $Y_0$ and an isomorphism over $\mathrm{Reg}\, Y_0$. Its localization at $s$ is a regular projective modification of $Y$ that is an isomorphism over $\mathrm{Reg}\, Y \supseteq Y^*$. We do not know the converse. So $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is the germ form of $\mathrm{R}^{\rm reg}(k)$ with a weaker isomorphism clause: it may change the regular points of the closed fibre.

### Finite bad image: the local problem gives K2

We now apply the local problem to the model $A_a \to U_a$. Lemma 12.36.1 says that this model has exactly the shape that the induction of Theorem C needs, as soon as its bad image is finite.

**Theorem 12.36.5 (finite bad image).** Fix a choice in Step 2, and assume that $F = \alpha(B^{\rm bad})$ is finite.

1. Assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Then there are a regular, integral, quasi-projective variety $Y'$ and a projective birational morphism $f \colon Y' \to A_a$ such that $Y' \to U_a$ is isomorphic to $A_a \to U_a$ over $U_a \setminus F$, $\mathcal{K} \mathcal{O}_{Y'}$ is invertible, and $N_f \subseteq \alpha^{-1}(F)$.
2. Under the hypothesis of part 1, (RB$_A^{\rm w}$) holds. Given the choice, the deduction of (RB$_A^{\rm w}$) uses no further K1. Making the choice already uses one output of K1 (Lemma 12.26.1, part 1), which $\mathrm{RelPrinc}_{4, \rm closed}(k)$ supplies by Theorem 12.32.22.
3. Under the hypothesis of part 1, K2 holds for the triple, in the wide sense if the choice is in the wide sense.
4. Part 1 holds already if, for each $s \in F$, the input $(U_a, \mathcal{K}, s, A_a \times_{U_a} X_s)$ has a repair in blowup form. The full statement $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is not needed for this.

Lean: none.

Status: proved here. Part 3 uses K1, which $\mathrm{RelPrinc}_{4, \rm closed}(k)$ supplies through Theorem 12.32.22, so part 3 rests also on Theorem 12.32.17 and Theorem 12.21.2.

*Proof.* Step 0 (the points of $F$). By Lemma 12.36.1, part 2, $F$ is the bad image of $A_a \to U_a$, it is closed in $U_a$, and it lies in $Z^{\rm bad}$. It is finite and closed in the open set $U_a$ of the variety $V_1$, so its points are closed points of $V_1$, and $F$ is closed in $V_1$. Hence $\alpha^{-1}(F)$ is closed in $V_2$. It misses $L$, because $\alpha(L) \subseteq \mathrm{Sing}\, V_1$ and $F \subseteq U_1$.

Step 1 (part 1). Put $X = U_a$ and $I = \mathcal{K}$. Then $X$ is an integral regular quasi-projective 4-fold, $I \ne 0$, and by Lemma 12.36.1 the model $W = A_a \to X$ is an isomorphism over $\mathrm{Inv}(I) = U_a \setminus Z^{\rm bad}$, with bad image $F$, a finite set of closed points. Run the induction of the proof of Theorem 12.32.22 from $W$. Remark 12.32.23(a) allows any start with a finite bad image of closed points. At each step, for a point $s$ of the current bad image $B(W)$, put $G = X \setminus B(W)$. The germ $W \times_X X_s$ is an input, a repair exists by $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and Lemma 12.32.13 gives $W'$ with $W' \times_X G \cong W \times_X G$ and $B(W') \subseteq B(W) \setminus \{s\}$. After at most $|F|$ steps we get a model $W''$ with empty bad image. So $W''$ is regular and $\mathcal{K} \mathcal{O}_{W''}$ is invertible. Each step is an isomorphism over $G \supseteq X \setminus F$, so $W'' \to U_a$ is isomorphic to $A_a \to U_a$ over $U_a \setminus F$. The morphism $W'' \to U_a$ is projective [Har, Chapter II, Exercise 4.9] and $U_a$ is quasi-projective, so $W''$ is quasi-projective. Put $Y' = W''$.

Since $\mathcal{K} \mathcal{O}_{Y'}$ is invertible, the universal property of the blowup gives a morphism $f \colon Y' \to A_a = \mathrm{Bl}_{\mathcal{K}} U_a$ over $U_a$. It is projective, because $Y' \to U_a$ is projective and $A_a \to U_a$ is separated, and it is birational. Over $U_a \setminus F$, $f$ is a morphism over $U_a$ between two copies of $A_a$ that is the identity on a dense open set. The scheme $A_a$ is separated and $Y'$ is reduced, so $f$ is an isomorphism there. So $N_f \subseteq \alpha^{-1}(F)$.

Step 2 (part 2). By Step 0, $\overline{N_f} \subseteq \alpha^{-1}(F)$, which misses $L \supseteq Q_a$. Also $N_f \subseteq \alpha^{-1}(Z^{\rm bad})$, because $F \subseteq Z^{\rm bad}$. Lemma 12.26.20 gives (RB$_A^{\rm w}$). No K1 entered Steps 0 to 2.

Step 3 (part 3). K1 holds by Theorem 12.32.22. Corollary 12.26.19, part 4, gives K2 for the triple from (RB$_A^{\rm w}$), in the wide sense if the choice is in the wide sense. Lemma 12.26.43 gives the same, with this $F$ and $Y'$: $F$ is closed in $V_1$, so the closure condition of that lemma holds, by the paragraph after it.

Step 4 (part 4). This is Remark 12.32.23(b) for the model $A_a$. For each $s \in F$ let $\mathrm{Bl}_{K_s}(A_a \times_{U_a} X_s)$ be a repair with $V(K_s)$ in the closed fibre. Extend $K_s$ to a coherent ideal $\mathcal{K}_s$ on $A_a$ that is the unit ideal off $\alpha^{-1}(s)$, as in that remark, and put $W'' = \mathrm{Bl}_{\prod_s \mathcal{K}_s} A_a$. Blowup commutes with flat base change [Stacks, Tag 0805], so $W'' \times_{U_a} X_s$ is the given repair for each $s \in F$. The morphism $W'' \to A_a$ is an isomorphism off $\alpha^{-1}(F)$. So $W''$ is good over every point of $U_a$, and we finish as in Step 1. $\square$

The induction of Step 1 calls the local problem at germs of models that Lemma 12.32.13 has already changed over the other points of $F$. The route of part 4 uses only the germs of $A_a$ itself, at the price of repairs in blowup form. The morphism $f$ need not be an isomorphism over $\mathrm{Reg}\, A_a \cap \alpha^{-1}(F)$, because a repair may change the regular points of the closed fibre. So Theorem 12.36.5 gives (RB$_A^{\rm w}$) and not (RB$_A$). Lemma 12.26.43 was built for exactly this freedom.

The agreement hypothesis of Lemma 12.26.43 at one point is the local problem at one germ, up to a principalization relative to a fixed regular model.

**Proposition 12.36.6 (agreement at one point).** Fix a choice in Step 2, let $F = \alpha(B^{\rm bad})$ be finite, and let $s \in F$. Put $Y_s = A_a \times_{U_a} X_s$.

1. A repair of the input $(U_a, \mathcal{K}, s, Y_s)$ is a regular scheme, projective and birational over $X_s$, that is isomorphic to $Y_s$ over $X_s^*$.
2. Conversely, let $Y'_s$ be a regular integral scheme with a projective birational morphism to $X_s$ that is isomorphic to $Y_s$ over $X_s^*$. Then $(U_a, \mathcal{K}, s, Y'_s)$ is an input, and each repair of it gives a repair of $(U_a, \mathcal{K}, s, Y_s)$.

Lean: none.

Status: proved here.

*Proof.* (1) A repair $Y' \to Y_s$ is projective, and $Y_s \to X_s$ is projective over the affine scheme $X_s$, so the composite is projective [Har, Chapter II, Exercise 4.9]. It is an isomorphism over $Y_s^* = Y_s \times_{X_s} X_s^*$.

(2) Hypothesis (H1) holds for $Y'_s$, because $Y'_s$ agrees with $Y_s$ over $X_s^*$, and $Y_s$ is an isomorphism over $X_s \setminus Z^{\rm bad}$ by Lemma 12.36.1. Hypothesis (H2) holds, because $Y'_s$ is regular, and over $X_s^*$ the ideal $\mathcal{K}$ becomes invertible on $Y'_s$, as it does on $Y_s$. Let $Y'' \to Y'_s$ be a repair. Then $\mathcal{K} \mathcal{O}_{Y''}$ is invertible, so the universal property of $\mathrm{Bl}_{\mathcal{K}} X_s = Y_s$ gives a morphism $Y'' \to Y_s$ over $X_s$. It is projective by the graph argument of Lemma 12.32.12, Step 2, and birational. Over $X_s^*$ it is a morphism over $X_s^*$ between two copies of $Y_s^*$ that is the identity on a dense open set, so it is an isomorphism there. So $Y'' \to Y_s$ is a repair. $\square$

So the weaker agreement hypothesis of Problem 12.26.52, item 8, at an isolated bad point $s$ is equivalent to the local problem at the germ of $A_a$ over $s$, given the local problem for inputs whose model is regular. The latter is a principalization of $\mathcal{K}$ relative to a fixed regular model, with the boundary condition over $X_s^*$.

### The replay for every model that is good off a curve

Theorem R (Theorem 12.32.15) is stated for models that are composites of blowups along integral centers. The remark after it says that the same proof works for every model that is good off a curve if a factorization into point blowups is available over $S^*$. The factorization is [Stacks, Tag 0C5R]. We check its hypotheses and then remove the restriction. We use this in Theorem 12.36.9.

The setting is the setting of Theorem 12.32.15, over any field $k$. The scheme $X$ is an integral regular quasi-projective 4-fold, $I \ne 0$, $U = \mathrm{Inv}(I)$, and $\pi \colon Y \to X$ is a model that is an isomorphism over $U$. The set $B \subseteq X$ is closed with $\dim B \le 1$, and $Y$ is good over $X \setminus B$. As in the proof of Theorem 12.32.15, we replace $B$ by $B \cap Z$. Let $C_1, \dots, C_r$ be the curves among the components of $B$, with generic points $\eta_i$, and let $S$ and $S^*$ be as in Lemma 12.32.7.

**Lemma 12.36.7 (the replay for a general model).** There are a regular integral scheme $Q$ and a projective birational morphism $f \colon Q \to Y_S$ that is an isomorphism over $Y_{S^*}$, such that $I \mathcal{O}_Q$ is invertible.

Lean: none.

Status: proved here, given Theorem 12.21.2 and [Stacks, Tag 0C5R].

*Proof.* Step 1 (all closed points have local dimension 2). By Lemma 12.32.7, $S$ is regular, excellent and integral of dimension 3, and $S^* = S \times_X (X \setminus B)$. So $Y$ is good over $S^*$, and $Y_{S^*}$ is regular. The closed points of $S^*$ are exactly its points of height 2. Indeed, a point of height 2 is closed in $S^*$ by Lemma 12.32.7, part 2. Conversely, let $x \in S^*$ have height at most 1. Its closure in $S$ contains some $\eta_i$. The ring $\mathcal{O}_{X, \eta_i}$ is regular of dimension 3, hence catenary, so there is a chain $\mathfrak{p}_x \subsetneq \mathfrak{q} \subsetneq \mathfrak{m}_{\eta_i}$ of primes with $\operatorname{ht} \mathfrak{q} = 2$. The point $\mathfrak{q}$ lies in $S^*$ and in the closure of $x$, and it differs from $x$. So $x$ is not closed in $S^*$. Every point of $S^*$ has height at most 2, and $S^*$ has points of height 2, so $S^*$ is regular of dimension 2. Now let $y$ be a closed point of $Y_{S^*}$, over $x \in S^*$. The morphism $Y_{S^*} \to S^*$ is proper, so $x$ is closed in $S^*$, and $\operatorname{ht}(x) = 2$. The point $y$ is closed in its fibre, so $\operatorname{trdeg}_{\kappa(x)} \kappa(y) = 0$, and the dimension formula (Lemma 12.32.2, part 3) gives $\dim \mathcal{O}_{Y, y} = 2$. So every closed point of $S^*$ and of $Y_{S^*}$ has a regular local ring of dimension 2. This is the setting in which the proof of [Stacks, Tag 0C5R] runs.

Step 2 (the factorization). The morphism $Y_{S^*} \to S^*$ is proper and birational, between integral Noetherian schemes that are regular of dimension 2. By [Stacks, Tag 0C5R] it is a finite sequence $O_n \to \dots \to O_1 \to O_0 = S^*$ with $O_{j+1} = \mathrm{Bl}_{q_j} O_j$ for a closed point $q_j$ of $O_j$. Each $O_j$ is proper and birational over $S^*$, and the argument of Step 1 gives $\dim \mathcal{O}_{O_j, q_j} = 2$.

Step 3 (the replay). Put $P_0 = S$. Suppose that $P_j$ is regular, integral and projective over $S$, with an identification $P_j \times_S S^* = O_j$ over $S^*$. By Step 1 of the proof of Lemma 12.32.12, $P_j$ is excellent of dimension 3. Let $K_j$ be the ideal of the closure of $q_j$ in $P_j$, with its reduced structure. Since $q_j$ is closed in the open set $O_j$, $K_j|_{O_j}$ is the ideal of the reduced point $q_j$. Let $P_{j+1} \to P_j$ be a CP sequence for $K_j$. By Lemma 12.32.11, $P_{j+1} \times_{P_j} O_j \cong \mathrm{Bl}_{q_j} O_j = O_{j+1}$. The scheme $P_{j+1}$ is regular and integral, and it is projective over the affine scheme $S$ [Har, Chapter II, Proposition 7.10(b) and Exercise 4.9]. After $n$ steps $P = P_n$ is regular, integral and projective over $S$, with $P \times_S S^* \cong Y_{S^*}$ over $S^*$.

Step 4 (a morphism to $Y_S$). The scheme $S$ is affine, so Corollary 12.32.14 gives $Y_S \cong \mathrm{Bl}_{\mathcal{H}} S$ for a nonzero coherent ideal $\mathcal{H}$. The ideal $\mathcal{H} \mathcal{O}_{Y_S}$ is invertible, so $\mathcal{H} \mathcal{O}_P$ is invertible on $P \times_S S^* \cong Y_{S^*}$, since both are pullbacks of $\mathcal{H}$ along isomorphic $S^*$-schemes. Let $b \colon P' \to P$ be a CP sequence for $\mathcal{H} \mathcal{O}_P$. By Lemma 12.32.3 it is an isomorphism over $P \times_S S^*$. The scheme $P'$ is regular, integral and projective over $S$, and $\mathcal{H} \mathcal{O}_{P'}$ is invertible. So the universal property of the blowup gives a morphism $\varphi \colon P' \to \mathrm{Bl}_{\mathcal{H}} S = Y_S$ over $S$. Over $S^*$ there is a second morphism over $S$, the composite $P' \times_S S^* \cong P \times_S S^* \cong Y_{S^*} \to Y_S$. A morphism over $S$ into $\mathrm{Bl}_{\mathcal{H}} S$ is unique when it exists, so $\varphi$ restricted to $S^*$ is this isomorphism. The morphism $\varphi$ is projective by the graph argument of Lemma 12.32.12, Step 2, and it is birational.

Step 5 (the principalization). The ideal $I \mathcal{O}_{P'}$ is invertible over $S^*$, because $Y$ is good over $S^*$. Let $c \colon Q \to P'$ be a CP sequence for $I \mathcal{O}_{P'}$. By Lemma 12.32.3 it is an isomorphism over $S^*$. Put $f = \varphi \circ c$. Then $Q$ is regular and integral, $I \mathcal{O}_Q$ is invertible, $f$ is projective by the graph argument and birational, and $f$ is an isomorphism over $Y_{S^*}$. $\square$

**Theorem 12.36.8 (Theorem R for every model).** Let $k$ be a field. Theorem 12.32.15 holds for every model $\pi \colon Y \to X$ that is an isomorphism over $U$ and good over $X \setminus B$, with $B$ closed and $\dim B \le 1$. There is no condition on how $Y$ was built.

Lean: none.

Status: proved here, given Theorem 12.21.2 and [Stacks, Tag 0C5R].

*Proof.* The proof of Theorem 12.32.15 uses Lemma 12.32.12 only through its conclusion: a regular integral $Q$, projective and birational over $Y_S$ and an isomorphism over $Y_{S^*}$, with $I \mathcal{O}_Q$ invertible. Lemma 12.36.7 gives this conclusion for every model. The rest of the proof uses Lemma 12.32.13, which asks only that $Y$ is a model with $Y_G$ regular, and Lemma 12.32.2. So the proof goes through word for word. $\square$

The scheme $S^*$ is not semilocal: it is a regular integral Noetherian scheme of dimension 2. The remark after Theorem 12.32.15 spoke of a semilocal base, and Tag 0C5R needs no such hypothesis. The proof of Tag 0C5R in the Stacks project ends with the words "Some details omitted". Section 12.32 uses the same tag elsewhere, and we list it among the external inputs.

### Any bad image, for a fixed choice

If $\alpha(B^{\rm bad})$ is not finite, the same method still gives a regular model of $A_a$, but its non-isomorphism locus is controlled only inside $\alpha^{-1}(\alpha(B^{\rm bad}))$.

**Theorem 12.36.9 (any bad image).** Fix a choice in Step 2, assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and put $F_0 = \alpha(B^{\rm bad})$. Then there are a regular, integral, quasi-projective variety $Y'$ and a projective birational morphism $f \colon Y' \to A_a$ that is an isomorphism over $A_a \setminus \alpha^{-1}(F_0)$. If also $\overline{\alpha^{-1}(F_0)} \cap Q_a = \emptyset$, with the closure in $V_2$, for example if $F_0$ is closed in $V_1$, then (RB$_A^{\rm w}$) holds, and K2 holds for the triple.

Lean: none.

Status: proved here, given Theorem 12.21.2, Theorem 12.5.7 and [Stacks, Tag 0C5R].

*Proof.* As in Theorem 12.36.5, put $X = U_a$, $I = \mathcal{K}$, and consider the model $A_a$, whose bad image is $F_0$ (Lemma 12.36.1). By Lemma 12.32.2, part 1, $\dim F_0 \le 2$. Put $G = U_a \setminus F_0$. The model $A_a$ is good over $G$, and $\mathrm{Inv}(\mathcal{K}) \subseteq G$ because $F_0 \subseteq Z^{\rm bad}$.

Step 1 (the surfaces). If $\dim F_0 \le 1$, put $W_1 = A_a$. Otherwise let $\zeta_1, \dots, \zeta_r$ be the generic points of the 2-dimensional components of $F_0$, and let $S_2$ be the semilocalization of $U_a$ at them. It is regular, excellent and affine of dimension 2. The scheme $A_a \times_{U_a} S_2$ is integral, normal and excellent, of dimension 2 by the dimension formula. Theorem 12.5.7 gives a sequence that alternates normalizations, which are finite because the schemes are excellent, with blowups of the reduced singular locus, and that ends at a regular integral scheme $X_n$. The composite $X_n \to A_a \times_{U_a} S_2$ is projective, because it is a composite of finite morphisms and blowups over the affine scheme $S_2$ [Har, Chapter II, Exercise 4.9]. Each step is an isomorphism over the regular locus, so $X_n \to A_a \times_{U_a} S_2$ is an isomorphism over $A_a \times_{U_a} (S_2 \cap G)$. Lemma 12.32.13, with the model $A_a \to U_a$, the open set $G$ and the points $\zeta_i \notin G$, gives $W_1 = \mathrm{Bl}_{\mathcal{H}} A_a$ with $W_1 \times_{U_a} S_2 \cong X_n$ and $W_1 \cong A_a$ over $G$. The ideal $\mathcal{K} \mathcal{O}_{W_1}$ is invertible, because $W_1$ dominates $A_a$. So $B(W_1)$ is the image of $\mathrm{Sing}\, W_1$. It is closed, it lies in $F_0$, and it misses every $\zeta_i$. A 2-dimensional component of $B(W_1)$ would be a component of $F_0$, with generic point some $\zeta_i$. So $\dim B(W_1) \le 1$. The model $W_1 \to U_a$ is an isomorphism over $\mathrm{Inv}(\mathcal{K}) \subseteq G$.

Step 2 (the curves). Theorem 12.36.8, applied to $W_1 \to U_a$ and $B(W_1)$, gives $W_2 \to W_1$, an isomorphism over $U_a \setminus B(W_1)$, with $W_2$ good off a finite set $F_1 \subseteq B(W_1)$ of closed points.

Step 3 (the points). The induction of Theorem 12.32.22, started at $W_2$ (Remark 12.32.23(a)), gives $W_3$, good over every point, with $W_3 \cong W_2$ over $U_a \setminus F_1$.

Put $Y' = W_3$. Each step is an isomorphism over $G$, so $Y' \cong A_a$ over $G$. As in Step 1 of the proof of Theorem 12.36.5, there is a projective birational $f \colon Y' \to A_a$, and it is an isomorphism over $A_a \setminus \alpha^{-1}(F_0)$. So $N_f \subseteq \alpha^{-1}(F_0) \subseteq \alpha^{-1}(Z^{\rm bad})$. If $\overline{\alpha^{-1}(F_0)}$ misses $Q_a$, then $\overline{N_f}$ misses $Q_a$, Lemma 12.26.20 gives (RB$_A^{\rm w}$), and Corollary 12.26.19, part 4, with K1 from Theorem 12.32.22, gives K2. If $F_0$ is closed in $V_1$, then $\alpha^{-1}(F_0)$ is closed and misses $L$, so the condition holds. $\square$

The closure condition is sufficient, and it is not known to be necessary. The construction does not tell which part of $\alpha^{-1}(F_0)$ the set $N_f$ fills, so we cannot test $\overline{N_f} \cap Q_a = \emptyset$ directly.

**Remark 12.36.10 (when the closure condition fails).**

1. The condition fails for Example 12.26.48 with $J = \mathcal{O}$. There $B^{\rm bad}$ contains two surfaces over $S^\circ \setminus \{q, q'\}$, so $F_0 \supseteq S^\circ$, and Remark 12.26.50 shows that $\overline{\alpha^{-1}(S^\circ)}$ meets $L$. Since $\alpha^{-1}(Z^{\rm bad}) = \alpha^{-1}(S^\circ)$, the intersection with $L$ is $Q_a$, so the closure of $\alpha^{-1}(F_0)$ meets $Q_a$. It also fails for the triple of Example 12.36.22 with $J = \mathcal{O}$.
2. This is not a counterexample to anything. Theorem 12.36.9 still gives $Y'$, and only the sufficient condition fails. For both choices (RB$_A^{\rm w}$) holds under $\mathrm{RelPrinc}_{4, \rm closed}(k)$, by Corollary 12.36.17 below. For Example 12.26.48 one may also go through the choice $J' = I_\Sigma$ of Remark 12.26.50.
3. The closure of $B$ in $V_2$ always misses $L$. Indeed $\overline{B} \subseteq \mathrm{Sing}\, V_2$, which is closed, and $L \subseteq \pi^{-1}(U_0) \subseteq U_2$. So the closure problem never comes from the singular points. It comes from the regular points of $\alpha^{-1}(F_0)$, which the steps of Theorem 12.36.9 over the surfaces and curves of $F_0$ may move. This is why the next part changes the choice in Step 2 instead.

### Making the bad image finite by a change of choice

The singular locus $B$ of $A$ can be a curve or a surface, and then $\alpha(B^{\rm bad})$ need not be finite. We now change the choice in Step 2 by a modification of $V_2$ over its singular locus. The modification first resolves $V_2$ at the generic points of the 2-dimensional components of $B$ (Proposition 12.36.13). This gives a model $h_1 \colon Y \to V_2$. The modification then resolves $Y$ at the generic points of the curves of $h_1(\mathrm{Sing}\, Y) \cap A$ (Proposition 12.36.12). These curves can lie inside surface components of $B$, so they are not always components of $B$. So the singular points of the new model over $U_1$ lie over finitely many closed points of $U_1$ (Theorem 12.36.14). The singular locus of the new model over $U_1$ is not made finite by this step, because a fibre over one of these closed points can contain a singular curve or a singular surface. This does not matter, because Definition 12.32.20 puts no condition on the closed fibre of an input (Remark 12.32.46, part 2). The change of choice uses no K1 and no local problem. Its tools are Lipman's resolution of excellent surfaces, Theorem 12.35.1 and Lemma B. First the bookkeeping for a change of choice.

**Lemma 12.36.11 (a change of choice over $\mathrm{Sing}\, V_2$).** Fix a choice in Step 2. Let $h \colon V_2^+ \to V_2$ be projective and birational, with $V_2^+$ normal and $h$ an isomorphism over $U_2$. Put $\pi^+ = \pi \circ h$ and $\alpha^+ = \alpha \circ h$, and mark with a $+$ the objects of Section 12.26 for $V_2^+$.

1. $V_2^+$ is the model of a choice in Step 2 in the wide sense, with the same output $W_0$ of K1, and its morphisms to $V_0$ and $V_1$ are $\pi^+$ and $\alpha^+$.
2. $L^+ = h^{-1}(L)$, $h$ maps $L^+$ isomorphically onto $L$, and $\alpha^+(L^+) = \alpha(L)$.
3. $Z_\alpha^+ = Z_\alpha$.
4. $B^+ \subseteq h^{-1}(B)$, so $\alpha^+(B^+) \subseteq \alpha(B)$, and $Z^{{\rm bad}, +} \subseteq Z^{\rm bad}$.

Lean: none.

Status: proved here.

*Proof.* (1) The scheme $V_2^+$ is projective, because $h$ is projective and $V_2$ is projective. Since $\pi^{-1}(U_0) \subseteq U_2$, the morphism $h$ is an isomorphism over $\pi^{-1}(U_0)$, and Lemma 12.26.1, part 2, applies. Its proof takes $W_0 = (V_2^+)_{U_0} = h^{-1}(\pi^{-1}(U_0))$, which $h$ maps isomorphically onto $\pi^{-1}(U_0) \cong W_0$. The morphisms to $V_0$ and $V_1$ are unique, because $V_0$ and $V_1$ are separated and $V_2^+$ is reduced.

(2) $(\pi^+)^{-1}(U_0) = h^{-1}(\pi^{-1}(U_0))$, and $h$ is an isomorphism there. Also $(\alpha^+)^{-1}(\mathrm{Sing}\, V_1) = h^{-1}(\alpha^{-1}(\mathrm{Sing}\, V_1))$.

(3) By Proposition 12.23.3, $Z_\alpha$ is the complement in $U_1$ of the union of the open sets over which $\alpha$ is an isomorphism, and the same holds for $\alpha^+$. Let $N \subseteq U_1$ be open. If $\alpha$ is an isomorphism over $N$, then $\alpha^{-1}(N) \cong N$ is regular, so $\alpha^{-1}(N) \subseteq U_2$, $h$ is an isomorphism over it, and $\alpha^+$ is an isomorphism over $N$. Conversely, let $\alpha^+$ be an isomorphism over $N$, with inverse $t \colon N \to (\alpha^+)^{-1}(N)$. Then $s = h \circ t$ is a section of $\alpha|_{\alpha^{-1}(N)} \colon \alpha^{-1}(N) \to N$. A section of a separated morphism is a closed immersion [Har, Chapter II, Exercise 4.8]. Its image is closed, irreducible and of dimension 4 in the integral 4-dimensional scheme $\alpha^{-1}(N)$, so it is all of $\alpha^{-1}(N)$. A surjective closed immersion into a reduced scheme is an isomorphism. So $s$ is an isomorphism, and $\alpha$ is an isomorphism over $N$, with inverse $s$.

(4) The points of $V_2^+$ over $U_2$ are regular, so $B^+ = A^+ \setminus U_2^+ \subseteq h^{-1}(A \setminus U_2) = h^{-1}(B)$, where $A^+ = h^{-1}(A)$. By part 3 the connected components of $Z_\alpha^+$ and of $Z_\alpha$ are the same. By part 2 a component is L-reaching for the new choice if and only if it is L-reaching for the old one. A component that meets $\alpha^+(B^+)$ meets $\alpha(B)$. So every bad component of the new choice is bad for the old one. $\square$

We also record that $\dim B \le 2$. Indeed $V_2$ is normal, so it is regular in codimension 1 (Serre's criterion R1), and $\mathrm{Sing}\, V_2$ has codimension at least 2.

**Proposition 12.36.12 (the curve step).** Fix a choice in Step 2. Let $h_1 \colon Y \to V_2$ be projective and birational, with $Y$ normal and $h_1$ an isomorphism over $U_2$, such that $\dim (h_1(\mathrm{Sing}\, Y) \cap A) \le 1$. Then there is a projective birational $h \colon V_2^+ \to V_2$, with $V_2^+$ normal and $h$ an isomorphism over $U_2$, such that $h(\mathrm{Sing}\, V_2^+) \cap A$ is a finite set of closed points of $V_2$. In particular $\alpha^+(B^+)$ is a finite set of closed points of $U_1$.

Lean: none.

Status: proved here, given Theorem 12.35.1.

*Proof.* Put $C = h_1(\mathrm{Sing}\, Y)$. It is closed in $V_2$, because $Y$ is excellent and $h_1$ is proper. It misses $U_2$, because $h_1^{-1}(U_2) \cong U_2$ is regular. Let $C_0$ be an irreducible component of $C$ that meets $A$. Then $C_0 \cap A$ is a nonempty open subset of $C_0$, so it is dense in $C_0$, and it lies in $C \cap A$, which has dimension at most 1. So $\dim C_0 \le 1$. If no component of $C$ of dimension 1 meets $A$, then $C \cap A$ is finite, and we take $V_2^+ = Y$ and $h = h_1$.

Otherwise let $p_1, \dots, p_m$ be the generic points of the components of $C$ of dimension 1 that meet $A$. They lie in $A$, and each has height 3 in $V_2$. Finitely many points of the quasi-projective variety $V_2$ lie in an affine open set, so the semilocalization $S$ of $V_2$ at the $p_i$ is affine. It is excellent and of dimension 3. Put $Y_S = Y \times_{V_2} S$ and $G = V_2 \setminus C$. Then $G$ is open, $Y_G$ is regular, $U_2 \subseteq G$, and the $p_i$ lie outside $G$.

We check the hypotheses of Theorem 12.35.1 for $N = Y_S$. It is integral and normal, because it is a localization of the integral normal scheme $Y$. It is projective over the affine excellent scheme $S$, so it is Noetherian, separated and excellent, and $\mathcal{O}(1)$ is an ample invertible sheaf on it. Its dimension is 3: a closed point of $Y_S$ maps to a closed point of $S$, which is some $p_i$, and it is closed in its fibre, so the dimension formula over the universally catenary scheme $V_2$ [Stacks, Tag 02JU] gives it height 3; no point has larger height. Theorem 12.35.1 gives a projective birational $Q \to Y_S$ with $Q$ regular and integral, an isomorphism over $\mathrm{Reg}\, Y_S \supseteq Y_S \times_{V_2} G$.

Lemma 12.32.13, with the model $h_1 \colon Y \to V_2$, the open set $G$, the points $p_i$ and $Q$, gives $W = \mathrm{Bl}_{\mathcal{H}} Y$ with $W \times_{V_2} S \cong Q$ and $W \times_{V_2} G \cong Y_G$. Let $V_2^+$ be the normalization of $W$, with $h \colon V_2^+ \to V_2$. The normalization is finite, because $W$ is excellent, and it is an isomorphism over the regular open sets $W \times_{V_2} G$ and $W \times_{V_2} S$. So $h$ is projective [Har, Chapter II, Exercise 4.9] and birational, and it is an isomorphism over $U_2 \subseteq G$.

Put $T = h(\mathrm{Sing}\, V_2^+) \cap A$. It is closed in $A$. It lies in $C \cap A$, because $V_2^+$ is regular over $G$, and it contains no $p_i$, because $V_2^+$ is regular over $S$. Suppose that $T$ has an irreducible component $T_0$ of dimension 1. Its closure in $V_2$ is an irreducible curve inside $C$, so it lies in a component $C_0$ of $C$ that meets $A$. By the first paragraph $\dim C_0 \le 1$, so $\overline{T_0} = C_0$, and the generic point of $C_0$ is some $p_i$. The set $T_0$ is closed in $A$ with closure $C_0$, so it contains the generic point $p_i$ of $C_0$. This contradicts $p_i \notin T$. So $T$ is finite. Its points are closed in the open set $A$, hence closed points of $V_2$. By Lemma 12.36.11, part 4, $B^+ \subseteq h^{-1}(T)$, so $\alpha^+(B^+) \subseteq \alpha(T)$. A morphism of varieties maps closed points to closed points, so $\alpha(T)$ is a finite set of closed points of $U_1$. $\square$

**Proposition 12.36.13 (the surface step).** Fix a choice in Step 2. There is a projective birational $h_1 \colon Y \to V_2$, with $Y$ normal and $h_1$ an isomorphism over $U_2$, such that $\dim (h_1(\mathrm{Sing}\, Y) \cap A) \le 1$.

Lean: none.

Status: proved here, given Theorem 12.5.7.

*Proof.* If $\dim B \le 1$, take $Y = V_2$, since $\mathrm{Sing}\, V_2 \cap A = B$. Otherwise $\dim B = 2$. Let $\zeta_1, \dots, \zeta_r$ be the generic points of the components of $B$ of dimension 2, and let $S_1$ be the semilocalization of $V_2$ at them. It is affine, integral, normal and excellent of dimension 2, and $\mathrm{Reg}\, S_1 = S_1 \cap U_2$. Theorem 12.5.7 gives a sequence that alternates normalizations, which are finite, with blowups of the reduced singular locus, and that ends at a regular integral scheme $X_n$. The composite $X_n \to S_1$ is projective, because it is a composite of finite morphisms and blowups over the affine scheme $S_1$, and it is an isomorphism over $\mathrm{Reg}\, S_1$, because each step is. Lemma 12.32.13, with $X = Y = V_2$, $\pi = \mathrm{id}$, $G = U_2$, the points $\zeta_j \notin U_2$ and $X_n$, gives $W_1 = \mathrm{Bl}_{\mathcal{H}} V_2$ with $W_1 \times_{V_2} S_1 \cong X_n$ and $W_1 \cong V_2$ over $U_2$. Let $Y$ be the normalization of $W_1$. As in the proof of Proposition 12.36.12, $h_1 \colon Y \to V_2$ is projective and birational, and it is an isomorphism over $U_2$ and over $S_1$. The set $h_1(\mathrm{Sing}\, Y) \cap A$ is closed in $A$, lies in $B$, and contains no $\zeta_j$. A 2-dimensional component of it would be a 2-dimensional component of $B$, whose generic point is some $\zeta_j$. So it has dimension at most 1. $\square$

The order of the two steps matters. A closed subset of $B$ that misses the generic points of all components of $B$ can still contain curves inside the surface components. So the surface step must come first. [CP19, Theorem 1.1] could replace Theorem 12.5.7 in the surface step, but the resolution of surfaces is enough.

**Theorem 12.36.14 (a finite bad image after a change of choice).** Fix a choice in Step 2. Then there is a projective birational morphism $h \colon V_2^+ \to V_2$, with $V_2^+$ normal and $h$ an isomorphism over $U_2$, such that $\alpha^+(B^+)$ is a finite set of closed points of $U_1$. The model $V_2^+$ is the model of a choice in Step 2 in the wide sense, with the same $W_0$, and $\alpha^+(B^{{\rm bad}, +})$ is finite. The proof uses neither K1 nor $\mathrm{RelPrinc}_{4, \rm closed}(k)$.

Lean: none.

Status: proved here, given Theorem 12.5.7 and Theorem 12.35.1.

*Proof.* Proposition 12.36.13 gives $h_1 \colon Y \to V_2$, and Proposition 12.36.12 gives $h$. Lemma 12.36.11, part 1, gives the last claims. $\square$

The theorem gives finiteness, not emptiness. The points of $\alpha^+(B^{{\rm bad}, +})$ still need the local problem, through Theorem 12.36.5. Lemma 12.32.13 leaves $V_2$ uncontrolled over a closed subset of $\mathrm{Sing}\, V_2$. Over $A$ this is harmless, by the finiteness arguments above. Over $\alpha^{-1}(\mathrm{Sing}\, V_1)$ it is harmless, because $h$ is an isomorphism over $U_2 \supseteq L$ (Lemma 12.36.11, part 2).

If the input (RB$_A$) is available, the same idea removes the bad points completely. For this we need Lemma B over an open set.

**Lemma 12.36.15 (Lemma B over an open set).** Let $X$, $\pi \colon Y \to X$ and $G$ be as in Lemma 12.32.13, and let $O \subseteq X$ be open. Let $Q \to Y_O = Y \times_X O$ be projective and birational, with $Q$ integral, and an isomorphism over $Y_O \times_X G$. Then there is a coherent ideal $\mathcal{H}_{\rm int} \subseteq \mathcal{O}_Y$ such that $W = \mathrm{Bl}_{\mathcal{H}_{\rm int}} Y$ satisfies $W \times_X O \cong Q$ over $Y_O$ and $W \times_X G \cong Y_G$ over $Y_G$.

Lean: none.

Status: proved here.

*Proof.* Take Steps 1, 2, 3 and 5 to 8 of the proof of Lemma 12.32.13, with $Y_O$ in place of $Y_S$ and with $V = O$. Step 4 served only to find an open set $V$ that contains $S$ and on which $\mathcal{H}_0$ restricts to $\mathcal{H}_S$, and here $\mathcal{H}_0|_{Y_O} = \mathcal{H}_O$ by construction. In Step 3, $\mathcal{H}_O$ is invertible on $Y_O \times_X G$ for the same reason as before. In Step 8, blowup commutes with restriction to the open set $Y_O$. $\square$

Suppose that (RB$_A$) holds for a choice, with $W_a \to A_a$. Apply Lemma 12.36.15 with $X = Y = V_2$, $\pi = \mathrm{id}$, $O = A_a$, $G = U_2$ and $Q = W_a$, and normalize. This gives a model $V_2^+$ as in Lemma 12.36.11 that is regular over $A_a$. By Lemma 12.36.11, part 4, every bad component of the new choice lies in $Z^{\rm bad}$, and $(\alpha^+)^{-1}(Z^{\rm bad}) \subseteq h^{-1}(A_a)$ is regular. So $Z^{{\rm bad}, +} = \emptyset$, and by Exercise 4 of Section 12.26, K2 holds for the new choice under K1. This proves again, by a change of choice, that (RB$_A$) gives K2 under K1 (Corollary 12.26.19, part 4). It adds nothing new for K2, but it shows that (RB$_A$) is a statement about choices in Step 2.

### Kernel K2 from the local problem

We put the pieces together. Here $k$ is any field, of any characteristic, and K1 means $\mathrm{K1}(k)$ of Definition 12.13.15, part 2.

**Theorem 12.36.16 (K2 from the local problem).** Let $k$ be a field, and assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$, or equivalently $\mathrm{RelRes}_{4, \rm closed}(k)$. Then:

1. $\mathrm{K1}(k)$ holds.
2. Let $(V_0, V_1, N)$ be a triple, and fix a choice in Step 2. Let $V_2^+$ be the model of Theorem 12.36.14. Then (RB$_A^{\rm w}$) holds for the choice $V_2^+$, and K2 holds for the triple in the wide sense, through the choice $V_2^+$, with the same $W_0$, and with Step 3 run with an output of K1 for the ideal $\mathcal{K}^+$ of $V_2^+$.
3. In part 2, (RB$_A^{\rm w}$) for $V_2^+$ needs only repairs in blowup form of the finitely many inputs $(U_a^+, \mathcal{K}^+, s, A_a^+ \times_{U_a^+} X_s)$, $s \in \alpha^+(B^{{\rm bad}, +})$.

Lean: none.

Status: proved here, as an implication. It rests on Theorem 12.21.2, Theorem 12.5.7, Theorem 12.35.1 and [Stacks, Tag 0C5R] through the results it uses. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open in characteristic $p$.

*Proof.* (1) This is Theorem 12.32.22.

(2) By Theorem 12.36.14, $V_2^+$ is the model of a choice in the wide sense with the same $W_0$, and $\alpha^+(B^{{\rm bad}, +})$ is finite. Theorem 12.36.5, parts 1 and 2, gives (RB$_A^{\rm w}$) for this choice. Corollary 12.26.19, part 4, with K1 from part 1, gives an output $W_1^+$ of Step 3 for the ideal $\mathcal{K}^+$ such that the Construction pair of $V_2^+$ satisfies (A$^{\rm w}$). This is K2 for the triple in the wide sense (Definition 12.23.2).

(3) This is Theorem 12.36.5, part 4. $\square$

Part 2 gives K2 for a new choice, not for the given one. The next corollary removes this restriction. It pulls the regular model of Theorem 12.36.5 for $V_2^+$ back to the given choice. The point is that $h$ changes $V_2$ only over $B$, whose closure stays away from $L$, and the local problem is then used only over finitely many closed points.

**Corollary 12.36.17 (every choice).** Let $k$ be a field, and assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Then for every triple and every choice in Step 2, in the standard sense or in the wide sense, (RB$_A^{\rm w}$) holds, with no further use of K1, and K2 holds for the triple with this choice. In particular K2 holds in the standard sense of Conjecture 12.1.10 and in the wide sense of Definition 12.23.2, for every triple.

Lean: none.

Status: proved here, as an implication, with the same inputs as Theorem 12.36.16.

*Proof.* Fix a choice, and let $h \colon V_2^+ \to V_2$ be given by Theorem 12.36.14. Put $A_a' = h^{-1}(A_a)$, an open subscheme of $V_2^+$, with the morphism $\alpha^+ \colon A_a' \to U_a$. We do not use the set $U_a^+$ of the new choice. By Lemma 12.36.11, $Z^{{\rm bad}, +} \subseteq Z^{\rm bad}$, so $U_a^+ \subseteq U_a$, and the model of Theorem 12.36.5 for $V_2^+$ would live over the smaller set $U_a^+$. We run the induction directly on $A_a'$.

Put $X = U_a$ and $I = \mathcal{K}$. We check that $A_a' \to X$ is a model with the properties used in Step 1 of the proof of Theorem 12.36.5. The scheme $A_a'$ is integral, and $A_a' \to U_a$ is projective and birational, as the restriction of $V_2^+ \to V_1$. The ideal $\mathcal{K} \mathcal{O}_{A_a'}$ is invertible, because $A_a'$ dominates $A_a = \mathrm{Bl}_{\mathcal{K}} U_a$. Over $\mathrm{Inv}(\mathcal{K}) = U_a \setminus Z^{\rm bad} = U_1 \setminus Z_\alpha$ the scheme $A_a$ is $A^\circ$, which is isomorphic to $U_1 \setminus Z_\alpha$ and so lies in $U_2$. The morphism $h$ is an isomorphism over $U_2$. So $A_a' \to U_a$ is an isomorphism over $\mathrm{Inv}(\mathcal{K})$. Its bad image is $F' = \alpha^+(\mathrm{Sing}\, A_a')$. Since $\mathrm{Sing}\, A_a' \subseteq B^+$, the set $F'$ lies in $\alpha^+(B^+)$, which is a finite set of closed points of $U_1$ by Theorem 12.36.14, and $F' \subseteq Z^{\rm bad}$ by Lemma 12.32.2, part 2.

The induction of Theorem 12.32.22, started at $A_a'$ (Remark 12.32.23(a)), gives a regular integral quasi-projective $W''$ with a projective birational morphism $\varphi \colon W'' \to A_a'$ that is an isomorphism over $(\alpha^+)^{-1}(U_a \setminus F')$. Put $g = h \circ \varphi \colon W'' \to A_a$. It is projective and birational, and $W''$ is regular. The morphism $h$ is an isomorphism over $A_a \setminus B^{\rm bad} = A_a \cap U_2$ (Lemma 12.26.4, part 3), and $\varphi$ is an isomorphism over the part of it that lies outside $\alpha^{-1}(F')$. So
$$N_g \subseteq B^{\rm bad} \cup \alpha^{-1}(F').$$
Both sets lie in $\alpha^{-1}(Z^{\rm bad})$. The closure of $B^{\rm bad}$ lies in $\mathrm{Sing}\, V_2$ and misses $L \subseteq U_2$. The set $\alpha^{-1}(F')$ is closed, because $F'$ is a finite set of closed points of $V_1$, and it misses $L$, because $\alpha(L) \subseteq \mathrm{Sing}\, V_1$. So $\overline{N_g}$ misses $L \supseteq Q_a$. Lemma 12.26.20 gives (RB$_A^{\rm w}$) for the given choice. Up to here no K1 was used beyond the choice itself.

Corollary 12.26.19, part 4, with K1 from Theorem 12.32.22, gives an output of Step 3 for the given choice with (A$^{\rm w}$). This is K2 for the triple, in the wide sense if the choice is in the wide sense and in the standard sense if the choice is standard (Proposition 12.26.18). A standard choice exists, because K1 holds. $\square$

So, under $\mathrm{RelPrinc}_{4, \rm closed}(k)$, item 1 of Problem 12.26.52, "for every choice", holds. Item 1 as posed asks whether K1 alone gives (RB$_A^{\rm w}$) for every choice, and this stays open: the proof above uses the local problem at the finitely many points of $F'$.

**Corollary 12.36.18 (Target T8 over an algebraically closed field from the local problem).** Let $k$ be algebraically closed of characteristic $p > 0$, and assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Then $\mathrm{Fund}_4$ holds over $k$, and $\mathrm{T8}(k)$ holds (Definition 12.13.1): Target T8 (Conjecture 12.1.1) holds for every variety of dimension 4 over $k$.

Lean: none.

Status: proved here, as an implication. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open.

*Proof.* K1 holds by Theorem 12.32.22. K2 holds for each triple, in the standard sense, by Corollary 12.36.17, and in the wide sense by Theorem 12.36.16. By Theorem 12.7.13, which is Proposition 12.1.12, K1 and K2 give $\mathrm{Fund}_4$ over $k$. K2 in the wide sense serves as well, by the paragraph after Definition 12.23.2. Proposition 12.1.7 then gives Target T8 for each integral variety of dimension 4 over $k$. Corollary 12.1.13 gives the same in one step. For $\mathrm{T8}(k)$ in the form of Definition 12.13.1: $\mathrm{K1}(k)$ and $\mathrm{K2}(k)$ give $\mathrm{Fund}_4(k)$ by Theorem 12.13.17, and Theorem 12.13.16 gives $\mathrm{T8}(k)$. $\square$

**Remark 12.36.19 (the field, the kernel K5, and the strength of the input).**

1. Why $k$ was algebraically closed. Over any field $k$, $\mathrm{RelPrinc}_{4, \rm closed}(k)$ gives $\mathrm{K1}(k)$ by Theorem 12.32.22. Proposition 12.36.3, Theorem 12.36.8, Lemma 12.32.13, Theorem 12.35.1 and Theorem 12.5.7 hold over any field, and the closed point arguments of this section use only that varieties are Jacobson schemes. But Theorems 12.36.5 to 12.36.16 run inside the framework of Section 12.26, whose conventions stated that $k$ is algebraically closed, and the conventions of Sections 12.16, 12.20 and 12.23 behind its lemmas stated this too. An earlier version did not recheck these results for a field that is not algebraically closed. Section 12.42 does the recheck (Proposition 12.42.1): the closure is used only in conventions and in citations of [Har, Chapter II, Theorem 7.17 and Proposition 7.16], which have replacements over every field.
2. The local problem over $\bar k$ does not give $\mathrm{T8}(k)$ for a field $k$ that is not algebraically closed. Corollary 12.36.18 gives $\mathrm{T8}(\bar k)$, and the step from $\mathrm{T8}(\bar k)$ to $\mathrm{T8}(k)$ is the kernel K5 (Conjecture 12.13.2). Theorem 12.13.14 reduces it to Galois descent with the hypothesis $\mathrm{H}_k(X)$ (part 1 of Conjecture 12.13.13, K5.1') and to the case of separably closed fields (part 2, K5.2). Both are open in dimension 4.
3. If $\mathrm{RelPrinc}_{4, \rm closed}(k)$ held for a field $k$ that is not algebraically closed, it would give $\mathrm{K1}(k)$, and Theorem 12.13.17 would give Construction 12.7.11 over $k$. To get $\mathrm{K2}(k)$ by the route of this section one needs the recheck of part 1. With it, Theorem 12.13.17 gives $\mathrm{Fund}_4(k)$, and Theorem 12.13.16 gives $\mathrm{T8}(k)$. Theorem 12.42.2 carries this out for every field.
4. The strength of the input. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is a genuine 4-dimensional local resolution problem: by Proposition 12.36.3 it is the resolution of normal germs over a regular 4-dimensional base, with an isomorphism over the punctured spectrum. It is implied by $\mathrm{R}^{\rm reg}(k)$ (the paragraph after Remark 12.36.4), which also gives (RB$_A$) directly (Corollary 12.26.19, part 2). It is comparable in strength to $\mathrm{R}^{\rm reg}(k)$ restricted to germs. It is not known to be weaker than the inputs that were already known to suffice for K2. What this section adds is that one local statement, at closed points, gives both kernels at once, and that no condition on the triple or on the choice is needed.

### Three tests

We test the reductions on the triples of Section 12.26 and on one new triple with a curve of bad points. The tests check the bookkeeping. They do not test the local problem itself.

**Example 12.36.20 (the test triple).** Take the test triple of Section 12.26 (Lemma 12.26.31) with the standard choice in Step 2. By Proposition 12.26.32, $V_2 = V_0$, $B = B^{\rm bad} = \{z, z'\}$ and $F = \alpha(B^{\rm bad}) = \{q, q'\}$, which is finite and closed in $V_1$. So Theorem 12.36.14 is not needed, and Theorem 12.36.5 applies directly, with the inputs $(U_a, \mathcal{K}, q, A_a \times_{U_a} X_q)$ and $(U_a, \mathcal{K}, q', A_a \times_{U_a} X_{q'})$. The blowup of the point $z$ in the first germ is a repair in blowup form. It is regular by the chart computation in the proof of Proposition 12.26.34, part 1. It is an isomorphism over $Y^*$, because $z$ is the only point of $B$ over $q$ and the blowup changes nothing off $z$. Its center $\{z\}$ lies in the closed fibre. The ideal $\mathcal{K}$ stays invertible, as a pullback. The same holds at $q'$ with $z'$. So Theorem 12.36.5, part 4, gives (RB$_A^{\rm w}$), and K2 follows under K1. This agrees with Proposition 12.26.34, where $\mathrm{Bl}_{\{z, z'\}} V_2$ even gives (RB) with no use of K1. The output of Step 3 in Proposition 12.26.35 shows that the same modification of $A$ can also come in a bad form, with a non-isomorphism locus whose closure meets $L$. Theorem 12.36.5 does not produce that model, because its repairs are local over $q$ and $q'$.

**Example 12.36.21 (Example 12.26.48 again).** In Example 12.26.48 take the choice $J' = I_\Sigma$ of Remark 12.26.50, where $\Sigma$ is the reduced singular locus of $V_0^{\rm w}$. For this choice $\alpha(B^{\rm bad}) \subseteq \{q, q'\}$ (Remark 12.26.50), which is finite and closed in $V_1$. The set $B^{\rm bad}$ over $q$ and $q'$ was not computed, and it may be empty over one or both of these points. So Theorem 12.36.5 applies with at most two inputs, the germs of $A_a$ over those of $q$ and $q'$ that lie in $\alpha(B^{\rm bad})$. Repairs in blowup form of these germs give the model $Y'$ of Lemma 12.26.43, by Theorem 12.36.5, part 4. Conversely, such a model $Y'$ gives the agreement hypothesis at $q$ and $q'$, and Proposition 12.36.6 then gives repairs of the germs, given the local problem for inputs with a regular model. So item 9 of Problem 12.26.52 is exactly the local problem at these at most two germs, modulo the local problem for inputs with a regular model. Remark 12.26.50 shows that the pair $(U_1, S)$ is not toric at $q$, even formally. This does not decide whether the germs of $A_a$ over $q$ and $q'$ are toric. Section 12.39 repairs them anyway and constructs the model $Y'$ (Theorems 12.39.7, 12.39.23 and 12.39.24). For the original choice $J = \mathcal{O}$ the closure condition of Theorem 12.36.9 fails (Remark 12.36.10), but Corollary 12.36.17 still gives (RB$_A^{\rm w}$) under $\mathrm{RelPrinc}_{4, \rm closed}(k)$. For Target T8 this triple is settled anyway, through $V_1' = \mathrm{Bl}_P V_1$ (Remark 12.26.50).

**Example 12.36.22 (a curve of bad points).** Work in $\mathbb{P}^5$ with coordinates $(x_0 : a : b : c : d : e)$, over $k$ of any characteristic, also $p = 2$. Let $V_1 = \{a d - b c + e^2 = 0\}$ and $P = [1:0:0:0:0:0]$, as in the test triple, so that $\mathrm{Sing}\, V_1 = \{P\}$ and $V_1' = \mathrm{Bl}_P V_1$ is regular (Lemma 12.26.31, part 1). Put
$$G = a c^2 - x_0 b^2 + d^3, \qquad S = V_1 \cap \{e = 0\} \cap \{G = 0\},$$
and let $\ell = \{b = c = d = e = 0\}$, $\ell^\circ = \ell \setminus \{P\}$ and $q = [0:1:0:0:0:0]$. Let $S'$ be the strict transform of $S$ in $V_1'$, and let $V_0$ be the normalization of $\mathrm{Bl}_{S'} V_1'$. Let $N$ be the largest set of Definition 12.6.1. Since $V_0$ dominates $V_1$, we have $\Gamma = V_0$ and may take $I = \mathcal{O}$. Take the standard choice $J = J' = \mathcal{O}$ in Step 2, so that $V_2 = V_0$ and $\pi = \mathrm{id}$.

1. $S$ is an irreducible surface, and $\mathrm{Sing}\, S \cap U_1 = \ell^\circ$.
2. In the chart $a = 1$ the variety $U_1$ has the coordinates $(x_0, b, c, e)$, with $d = b c - e^2$, and the ideal of $S$ is $(e, f)$ with $f = c^2 - x_0 b^2 + b^3 c^3$. Over this chart $A$ is the hypersurface $e T = f$ in $\mathbb{A}^5$ with the coordinates $(x_0, b, c, e, T)$, together with a regular chart. Over the other charts $A$ is regular. $A$ is normal, $B = \{b = c = e = T = 0\}$ is a curve isomorphic to $\mathbb{A}^1$, and $\alpha(B) = \ell^\circ$.
3. $Z_\alpha = S^\circ = S \setminus \{P\}$ is one bad component. So $Z^{\rm bad} = S^\circ$, $A_a = A$, $B^{\rm bad} = B$, and $F_0 = \alpha(B^{\rm bad}) = \ell^\circ$, which is not closed in $V_1$.
4. The closure of $\alpha^{-1}(\ell^\circ)$ in $V_2$ meets $L$. So the closure condition of Theorem 12.36.9 fails for this choice.
5. $\mathrm{Bl}_B A$ is regular. So (RB$_A$) holds with $W_a = \mathrm{Bl}_B A$.

Lean: none.

Status: proved here, by hand computation in every characteristic.

*Proof.* (1) In the chart $a = 1$, on $\{e = 0\}$, we have $d = b c$ and the coordinates $(x_0, b, c)$, and $S = \{f = 0\}$. The polynomial $f = -b^2 x_0 + c^2 (1 + b^3 c)$ is linear in $x_0$, and its coefficients $-b^2$ and $c^2 (1 + b^3 c)$ have no common factor, so $f$ is irreducible. The set $S \cap \{a = 0\}$ is 1-dimensional: there $b c = 0$ and $x_0 b^2 = d^3$. The surface $S$ is a complete intersection in $\mathbb{P}^5$, so each of its components has dimension 2 and meets the chart $a = 1$. So $S$ is irreducible. In the chart $a = 1$ the partial derivative $\partial f / \partial x_0 = -b^2$ vanishes only for $b = 0$, and then $f = c^2$, so the singular points of $S$ there have $b = c = 0$, which is $\ell^\circ$; and $f$ and its partial derivatives do vanish on $\ell^\circ$. In the chart $b = 1$ we have $c = a d$ and $G = a^3 d^2 - x_0 + d^3$, with $\partial G / \partial x_0 = -1$. In the chart $c = 1$ we have $b = a d$ and $G = a - x_0 a^2 d^2 + d^3$, with $\partial G / \partial x_0 = -a^2 d^2$; if $a = 0$ or $d = 0$, then $\partial G / \partial a = 1 - 2 x_0 a d^2 = 1$. In the chart $d = 1$ we have $a = b c$ and $G = b c^3 - x_0 b^2 + 1$; on $S$, $b \ne 0$, so $\partial G / \partial x_0 = -b^2 \ne 0$. So $S$ is regular off $\ell$ in these charts, and $\mathrm{Sing}\, S \cap U_1 = \ell^\circ$.

(2) On $V_1$ near the chart $a = 1$ we have $G = c^2 - x_0 b^2 + (b c - e^2)^3 \equiv f$ modulo $e$, so the ideal of $S$ is $(e, f)$. The elements $e$ and $f$ form a regular sequence, so $\mathrm{Bl}_{(e, f)}$ has the chart $e T = f$ and the chart $e = f T'$, which is the graph of a function and so is regular. Over the charts $b = 1$, $c = 1$ and $d = 1$, the surface $S$ is regular, and the blowup of a regular surface in a regular 4-fold is regular. The hypersurface $e T - f$ has the partial derivatives $T$, $e$, $b^2$, $2 x_0 b - 3 b^2 c^3$ and $-2 c - 3 b^3 c^2$ with respect to $e$, $T$, $x_0$, $b$ and $c$. They vanish with the equation exactly where $e = T = 0$, $b = 0$ and then $f = c^2 = 0$, that is, on the line $\{b = c = e = T = 0\}$, in every characteristic. A hypersurface is Cohen-Macaulay, and its singular locus has codimension 3, so $A$ is normal [Mat, Theorem 23.8]. The line maps onto $\ell^\circ$, which lies in the chart $a = 1$.

(3) Over $U_1 \setminus S$ the morphism $\alpha$ is an isomorphism, and over each point of $S^\circ$ its fibre has positive dimension. So $Z_\alpha = S^\circ$ (Proposition 12.23.3), which is irreducible. It meets $\alpha(B) = \ell^\circ$. Its closure $S$ contains $P$, and $P \in \alpha(L)$ by part 4. So $S^\circ$ is a bad component.

(4) Near $P$ put $x_0 = 1$ and use the chart $a$ of $V_1' \to V_1$: $a = A_1$, $b = A_1 B_1$, $c = A_1 C_1$, $d = A_1 D_1$ and $e = A_1 E_1$. The strict transform of $V_1$ is $D_1 = B_1 C_1 - E_1^2$, with the coordinates $(A_1, B_1, C_1, E_1)$. The pullback of $G$ is $A_1^2 (A_1 C_1^2 - B_1^2 + A_1 D_1^3)$, and $S' = \{E_1 = 0, \ h_P = 0\}$ with $h_P = A_1 C_1^2 + A_1 B_1^3 C_1^3 - B_1^2$. So the blowup of $S'$ has the chart $E_1 T = h_P$ in $\mathbb{A}^5$. Its singular points satisfy $E_1 = T = h_P = 0$ and $\partial h_P / \partial A_1 = C_1^2 (1 + B_1^3 C_1) = 0$. If $C_1 = 0$, then $h_P = -B_1^2$ gives $B_1 = 0$. If $1 + B_1^3 C_1 = 0$, then $h_P = -B_1^2 = 0$, which contradicts $B_1^3 C_1 = -1$. So the singular locus of this chart is the line $\{B_1 = C_1 = E_1 = T = 0\}$, of codimension 3, the chart is normal, and $V_0$ is this hypersurface there. The plane $\{B_1 = C_1 = E_1 = 0\}$, with the coordinates $(A_1, T)$, lies on $V_0$. Its points with $A_1 \ne 0$ lie over $\ell^\circ$, and they are all the points of the chart over $\ell^\circ$. So the plane is the closure of $\alpha^{-1}(\ell^\circ)$ in this chart. For $t \ne 0$ the point $(A_1, B_1, C_1, E_1, T) = (0, 0, 0, 0, t)$ lies over $P$, and it is a regular point of $V_0$, because $\partial (E_1 T - h_P) / \partial E_1 = t \ne 0$. Since $\pi = \mathrm{id}$, it lies in $L$. So $\overline{\alpha^{-1}(\ell^\circ)}$ meets $L$. Since $\alpha^{-1}(\ell^\circ) \subseteq \alpha^{-1}(Z^{\rm bad})$, the point lies in $Q_a$. This also shows $P \in \alpha(L)$.

(5) The curve $B$ lies in the chart $e T = f$. Blow up its ideal $(b, c, e, T)$ there. In the chart of $b$, with $c = b c'$, $e = b e'$, $T = b T'$, the strict transform is $e' T' = c'^2 - x_0 + b^4 c'^3$, which is linear in $x_0$. In the chart of $c$, with $b = c b'$, it is $e' T' = 1 - x_0 b'^2 + c^4 b'^3$. Here $\partial / \partial x_0 = -b'^2$; if $b' = 0$, then $e' T' = 1$, so $T' \ne 0$ and $\partial / \partial e' = T' \ne 0$. In the chart of $e$ it is $T' = c'^2 - x_0 b'^2 + e^4 b'^3 c'^3$, the graph of a function, and the chart of $T$ is the same with $e$ and $T$ exchanged. So $\mathrm{Bl}_B A$ is regular. It is projective and birational over $A$, and an isomorphism over $A \setminus B = \mathrm{Reg}\, A_a$. $\square$

So this triple has a curve of bad points whose image is not closed in $V_1$, and the closure condition of Theorem 12.36.9 fails for it. Still K2 holds for it under K1, by (RB$_A$) and Corollary 12.26.19, and no local problem is needed. Theorem 12.36.14 also applies: Lemma 12.32.13 at the generic point of $B$, with the blowup of the germ along $B$, which is regular by part 5, gives a choice whose bad image is a finite set of closed points of $\ell^\circ$, and Theorem 12.36.5 then treats these points. By Lemma 12.36.15 there is even a choice that is regular over $U_1$. The singularity of $A$ along $B$ is resolved by one blowup of the curve, also at the point $q$, where the transversal type $c^2 - x_0 b^2$ of $S$ along $\ell^\circ$ degenerates, and also for $p = 2$. In the test triple a regular curve of the same shape, $\sigma^\circ = \{b = c = e = T = 0\}$, has a closure that meets $L$ (Proposition 12.26.35). Here the curve is the singular locus, and its closure cannot meet $L$ (Remark 12.36.10, part 3).

### Problem 12.26.52 through the local problem

**Remark 12.36.23 (items 1, 2, 8 and 9 of Problem 12.26.52).**

1. Item 1. Under $\mathrm{RelPrinc}_{4, \rm closed}(k)$, (RB$_A^{\rm w}$) holds for every choice (Corollary 12.36.17). For a choice with $\alpha(B^{\rm bad})$ finite, repairs in blowup form at the germs of $A_a$ suffice (Theorem 12.36.5, part 4). Item 1 as posed, with K1 alone in place of the local problem, stays open.
2. Item 2. Let $B^{\rm bad}$ be finite. A modification of $A_a$ by blowups over the points of $B^{\rm bad}$ that is regular over them gives, at each $s \in \alpha(B^{\rm bad})$, a repair in blowup form of the input $(U_a, \mathcal{K}, s, A_a \times_{U_a} X_s)$: its center lies over the points of $B^{\rm bad}$ above $s$, which lie in the closed fibre, and $\mathcal{K}$ stays invertible as a pullback. So item 2 at the points of $B^{\rm bad}$ gives the inputs of Theorem 12.36.5, part 4. The converse is not known, because a repair may change the regular points of $\alpha^{-1}(s)$. So item 2 is a special case of the local problem in blowup form, with the center over the singular points, and the route of this section does not need it.
3. Item 8. The weaker agreement hypothesis at an isolated bad point is equivalent to the local problem at the germ of $A_a$, given the local problem for inputs with a regular model (Proposition 12.36.6). The statement $\mathrm{H}_{\rm iso}(k)$ asks for a normalized blowup over the point whose singular points have the form $e T = g$. This is a reduction to a special shape, not a resolution. We know no implication between $\mathrm{H}_{\rm iso}(k)$ and $\mathrm{RelPrinc}_{4, \rm closed}(k)$ in either direction. The route of this section does not need $\mathrm{H}_{\rm iso}(k)$.
4. Item 9. This is the local problem at the at most two germs of Example 12.36.21. Section 12.39 solves it in projective form and settles item 9 (Corollary 12.39.25).

Lean: none.

Status: proved here, as a list of implications.

**Problem 12.36.24 (what is open).**

1. $\mathrm{RelPrinc}_{4, \rm closed}(k)$, or equivalently $\mathrm{RelRes}_{4, \rm closed}(k)$, for an algebraically closed field $k$ of characteristic $p > 0$.
2. Whether every repair can be put in blowup form (Remark 12.32.27). Section 12.50 proves it under $\mathrm{SP}^{\rm w}$ (Proposition 12.50.11) and for the global statements over $k$ (Theorem 12.50.14). A positive answer would let Theorem 12.36.5 use only the germs of $A_a$, through part 4.
3. The relation between $\mathrm{H}_{\rm iso}(k)$ and $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and between $\mathrm{R}^{\rm reg}(k)$ and $\mathrm{RelRes}_{4, \rm closed}(k)$ in the direction not proved here.
4. The recheck of Sections 12.16, 12.20, 12.23 and 12.26 over a field that is not algebraically closed (Remark 12.36.19, part 1), and the kernel K5 (Conjecture 12.13.2). Section 12.42 does the recheck, so $\mathrm{RelPrinc}_{4, \rm closed}(k)$ gives $\mathrm{T8}(k)$ for every field $k$ (Theorem 12.42.2), and K5 stays open.
5. Item 1 of Problem 12.26.52 with K1 alone.
6. The blowup form of the repairs at the germs of Example 12.36.21. Section 12.39 gives repairs in projective form (Theorems 12.39.7 and 12.39.23).

Lean: none.

Status: open.

To sum up, over an algebraically closed field the kernel K2 follows from the same local statement at closed points that gives K1. The bad image of $A_a$ is first made finite by a change of choice in Step 2 that uses only the resolution of surfaces, the projective resolution in dimension 3 and Lemma B. The local problem then repairs the finitely many germs that are left, and the change of choice is pulled back to the original choice. So Target T8 over an algebraically closed field of characteristic $p$ reduces to $\mathrm{RelPrinc}_{4, \rm closed}(k)$. This statement is open, and it is a real 4-dimensional problem.

### Exercises

1. Let $M$ be an integral Noetherian scheme and $\mathcal{J}$ a nonzero coherent ideal. Show that the largest open set over which $\mathrm{Bl}_{\mathcal{J}} M \to M$ is an isomorphism is the set where $\mathcal{J}$ is invertible. Hint: Lemma 12.36.1, part 1, and [Har, Chapter II, Proposition 7.13].
2. In the proof of Proposition 12.36.3, show that the ideal $I = (r_1, \dots, r_m) \mathcal{O}_{X_0}$ satisfies $I \mathcal{O}_{X, s} = K$. Hint: the $r_i$ differ from the chosen generators of $K$ by units of $\mathcal{O}_{X, s}$.
3. Let $X$ be a variety over a field, $O \subseteq X$ open and $x \in O$ a point that is closed in $O$. Show that $x$ is a closed point of $X$. Hint: a point of a scheme of finite type over a field is closed if and only if its residue field is finite over the base field.
4. In Lemma 12.36.7, Step 1, give an example of a regular integral Noetherian scheme of dimension 2 that has a closed point with a local ring of dimension 1. Hint: take the spectrum of a discrete valuation ring $R$ with uniformizer $t$, and look at $\operatorname{Spec} R[x]$ and the maximal ideal $(t x - 1)$.
5. Show that a section of a separated morphism is a closed immersion, and use it to prove part 3 of Lemma 12.36.11. Hint: the section is the base change of the diagonal; see [Har, Chapter II, Exercise 4.8].
6. In Example 12.36.22, show that the fibre of $\mathrm{Bl}_B A \to A$ over the point of $B$ with coordinate $x_0$ is the quadric surface $\{e T - c^2 + x_0 b^2 = 0\}$ in $\mathbb{P}^3$ with the coordinates $(b : c : e : T)$. Show that for $p \ne 2$ it is smooth if $x_0 \ne 0$ and a cone if $x_0 = 0$, and that for $p = 2$ it is a cone for every $x_0$. Hint: the terms of $e T - f$ of degree 2 in $(b, c, e, T)$ are $e T - c^2 + x_0 b^2$. For $p = 2$, $c^2 - x_0 b^2 = (c - \sqrt{x_0}\, b)^2$, because $k$ is algebraically closed.
7. In Example 12.36.22, check the chart of $c$ in part 5 when $p = 2$. Hint: the partial derivative with respect to $x_0$ does not involve $p$.
8. Show that in the proof of Corollary 12.36.17 one cannot simply restrict the regular model of Theorem 12.36.5 for $V_2^+$ to $U_a$. Hint: Lemma 12.36.11, part 4, gives $Z^{{\rm good}, +} \supseteq Z^{\rm good}$, so $U_a^+ \subseteq U_a$.

### What this section does not prove

- $\mathrm{RelPrinc}_{4, \rm closed}(k)$, in any characteristic $p > 0$, or K1, K2, $\mathrm{Fund}_4$ or Target T8 unconditionally.
- That every repair can be put in blowup form.
- The converse implication from $\mathrm{RelRes}_{4, \rm closed}(k)$ to $\mathrm{R}^{\rm reg}(k)$.
- That K1 alone gives (RB$_A^{\rm w}$) for every choice in Step 2 (Problem 12.26.52, item 1, as posed).
- That the closure condition of Theorem 12.36.9 is necessary.
- $\mathrm{T8}(k)$ for a field $k$ that is not algebraically closed from $\mathrm{RelPrinc}_{4, \rm closed}(\bar k)$: that step is the kernel K5. Over such a field the results of this section need $\mathrm{RelPrinc}_{4, \rm closed}(k)$ over $k$ itself (Section 12.42).
- A repair of the germs of Example 12.36.21, or whether they are toric.

### Status

- Lemma 12.36.1, Proposition 12.36.3 and Proposition 12.36.6 are proved here.
- Theorem 12.36.5 is proved here. Part 3 uses K1, which comes from $\mathrm{RelPrinc}_{4, \rm closed}(k)$ through Theorem 12.32.22, which rests on Theorem 12.32.17 and on [CP19, Proposition 4.4] through Theorem 12.21.2.
- Lemma 12.36.7 and Theorem 12.36.8 are proved here, over any field, given Theorem 12.21.2 and [Stacks, Tag 0C5R]. The proof of that tag in the Stacks project omits some details.
- Theorem 12.36.9 is proved here, given the same inputs and Theorem 12.5.7, a theorem of Lipman [Lip78].
- Lemma 12.36.11, Lemma 12.36.15 and Proposition 12.36.13 are proved here, the last given Theorem 12.5.7.
- Proposition 12.36.12 and Theorem 12.36.14 are proved here, given Theorem 12.35.1, which rests on [CP19, Theorem 1.1], [CP19, Proposition 4.4], [Stacks, Tag 081T] and [CJS20, Theorem 0.1].
- Theorem 12.36.16 and Corollaries 12.36.17 and 12.36.18 are proved here, as implications from $\mathrm{RelPrinc}_{4, \rm closed}(k)$, given all the inputs above. $\mathrm{RelPrinc}_{4, \rm closed}(k)$ is open in characteristic $p$. So these results are a conditional reduction of Target T8, not a proof of it. Corollary 12.36.18 is stated over an algebraically closed field, and Theorem 12.42.2 gives the same reduction over every field.
- Examples 12.36.20 and 12.36.21 are proved here from the results of Section 12.26. Example 12.36.22 is proved here by hand computation.
- No result of this section is formalized in Lean.

The results come from a research note of this project and two referee reports on it. The material has not been refereed beyond these two reports. While we checked the note, we made these corrections. (1) Theorem 12.36.5, part 2, says that the deduction of (RB$_A^{\rm w}$) uses no further K1 once a choice is given, and that the choice already uses one output of K1. (2) In Lemma 12.36.7 the check that every closed point of $S^*$ and of $Y_{S^*}$ has a 2-dimensional local ring comes before the use of Tag 0C5R, and it covers all closed points, with the argument through the catenary rings $\mathcal{O}_{X, \eta_i}$. (3) The failure of the closure condition of Theorem 12.36.9 for Example 12.26.48 with $J = \mathcal{O}$ is not a counterexample. (RB$_A^{\rm w}$) holds for that choice under the local problem, by Corollary 12.36.17. (4) The pullback argument of the first report had a slip: it restricted a model over $U_a^+$ to $U_a$, but $U_a^+ \subseteq U_a$. Corollary 12.36.17 runs the induction of Theorem 12.32.22 directly on $h^{-1}(A_a) \to U_a$ instead. (5) Part 3 of Lemma 12.36.11 uses that a section of a separated morphism is a closed immersion, and that a surjective closed immersion onto a reduced scheme is an isomorphism. (6) The case of a 1-dimensional singular locus uses Theorem 12.35.1 on the affine semilocal scheme, which gives an integral resolution, in place of the projectivity clause of [CP19, Theorem 1.1] and a choice of a component. (7) The surface step uses the algorithmic form of Theorem 12.5.7, and proves projectivity and the isomorphism over the regular locus directly. (8) In the curve step, a component of $h_1(\mathrm{Sing}\, Y)$ that meets $A$ has dimension at most 1, because a dense open subset of it lies in a set of dimension at most 1. (9) Theorem 12.36.16 states that it gives K2 for a new choice with the same $W_0$, with Step 3 run with K1 for the new ideal, and Corollary 12.36.17 gives the original choice. (10) In Example 12.36.21 the pair $(U_1, S)$ is not toric at $q$, which does not decide whether the germs of $A_a$ are toric; $B^{\rm bad}$ over $q$ and $q'$ was not computed, so there are at most two germs; and the equivalence with the local problem holds modulo the local problem for inputs with a regular model. (11) Example 12.36.22 uses the triple built from $V_1$ and $V_0$, with the chart $e$ of $S$ in the proof of part 1, and part 4 computes that the closure of $\alpha^{-1}(\ell^\circ)$ meets $L$, which was left open in the note. (12) Remark 12.36.19, part 4, says that the local problem is a genuine 4-dimensional local resolution problem, comparable to $\mathrm{R}^{\rm reg}(k)$. (13) The singular points of the new model of Theorem 12.36.14 over $U_1$ lie over finitely many closed points of $U_1$, but the singular locus itself is not made finite; an earlier sentence said otherwise. The title of Theorem 12.36.14 and Example 12.36.22 now speak of a finite bad image, and the curve step is described at the curves of $h_1(\mathrm{Sing}\, Y) \cap A$, not at the components of $B$.

### Notes and references

The local problem and the reduction of K1 to it are the subject of Section 12.32. The analysis of K2 through resolution inputs on $A_a$ is Section 12.26. The projective resolution in dimension 3 is Section 12.35. The new points here are the identification of the bad image of $A_a$ with $\alpha(B^{\rm bad})$, the change of choice of Theorem 12.36.14, the pullback of Corollary 12.36.17, and the removal of the restriction on the model in Theorem R. The cited results are these.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. We use the numbering of the arXiv version. Used: Proposition 4.4, through Theorem 12.21.2, in Lemma 12.36.7 and through Theorem 12.32.22; Theorem 1.1, through Theorem 12.35.1, in Proposition 12.36.12, and mentioned after Proposition 12.36.13.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used: the theorem on p. 151, through Theorem 12.5.7, in Theorem 12.36.9 and Proposition 12.36.13.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Exercise 4.8 (sections of separated morphisms), Exercise 4.9 (composites of projective morphisms), Proposition 7.10(b) (Proj over a base with an ample sheaf is projective) and Proposition 7.13 (blowup of an invertible ideal).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Theorem 23.8 (Serre's criterion for normality) in Example 12.36.22 and for the bound $\dim B \le 2$.
- [Stacks] The Stacks Project Authors, The Stacks Project, https://stacks.math.columbia.edu. Used: Tag 0C5R (a proper birational morphism of integral Noetherian schemes regular of dimension 2 is a sequence of blowups in closed points) in Lemma 12.36.7; Tag 0805 (blowup and flat base change) in Theorem 12.36.5; Tag 02JU (the dimension formula) in Proposition 12.36.12.
