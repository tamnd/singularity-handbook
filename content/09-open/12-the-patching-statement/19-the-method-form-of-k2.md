---
title: The method form of K2
nodes: [SG000000BQ, SG000000BV, SG000000C6, SG000000C9, SG000000CC]
sources: [Har, Liu, Mat, ZS2, Ful93, KKMS, Gow05, Zar44, Abh66, Cut09, Tem13, Pil, CM17, CP08, CP09, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The method form of K2

The kernel K2 (Conjecture 12.1.10) asks that the principalizations of Construction 12.7.11 can be chosen so that the condition (A$^{\rm w}$) holds. Its Lean form asks for some pair $(V_2, V_3)$ with the properties of the construction and with (A$^{\rm w}$). As a statement of existence this is no better than $\mathrm{Fund}_4$: the model $W$ of $\mathrm{Fund}_4$ gives the trivial pair $V_2 = V_3 = W$, and the fundamental locus of $W \dashrightarrow W$ is empty (Remark 12.1.16 and Proposition 3.67.3, part 2). So a student who proves the Lean form of K2 has in fact proved $\mathrm{Fund}_4$, and the method of Zariski and Cutkosky has done no work. This section asks what a form of K2 must say so that the method does the work. The answer is a statement about a *repair*: we start from a given pair $(V_2, V_3)$ and we may change it only in a controlled way. The control decides everything. If the only control is that regular points stay regular, the statement is again $\mathrm{Fund}_4$. If the control is that $V_2$ does not change over its regular locus, we get a statement that the trivial pair does not prove. We call it the S-form of K2.

The section has six parts. First, we record that the set $N$ of $\mathrm{Fund}_4$ is quasi-compact in the Zariski-Riemann space (Lemma 12.19.1) [P]. So compactness is never the obstruction in this section. Second, we define the controls and the method forms (Definitions 12.19.2 and 12.19.3), and we place them (Theorem 12.19.4) [P]: with K1 each method form gives $\mathrm{Fund}_4$, the weak form collapses to $\mathrm{Fund}_4$ (Proposition 12.19.5), and the S-form follows from K1 and a projective resolution that is an isomorphism over the regular locus. The trivial pair is not a witness for the S-form. We prove the S-form when $V_2$ is toric (Proposition 12.19.6) [P], and we work it out at the point $z$ of Construction 3.24.19. Third, we prove the finite forms from the results of Section 12.18 (Theorems 12.19.7 and 12.19.8) [P], and we explain why these results are a test of the method and not a step of the proof (Remark 12.19.9). Fourth, we show that $\mathrm{Fund}_4$ is a local statement on the Zariski-Riemann space (Theorem 12.19.11) [P], and that the S-form follows from a local statement of the same kind (Theorem 12.19.12) [P]. The missing lemma is a statement of uniformity (Conjecture 12.19.13) [O]. Corollary 12.19.14 says exactly what it gives, and Example 12.19.15 shows that no formal argument proves it. Fifth, we state the open core (Conjecture 12.19.16) [O]. Sixth, we list the forms that are too optimistic (Remark 12.19.17), and we relate the S-form to the kernel K6 (Remark 12.19.18) [P].

Two lessons run through the section, and a student should keep them in mind. The first is that the finite results of Section 12.18 are *a test, not a step*. They show that no finite set of valuations is an obstruction, but they reach (A$^{\rm w}$) for a finite set by making the centers regular, and they never look at the fundamental locus. The second is that *the obstruction is uniformity, not compactness*. The set $N$ is quasi-compact, so finitely many open sets cover it. What fails is that the open set of valuations that one modification makes regular depends on the model that we modify. Example 12.19.15 shows the same failure in a toy model on the interval $[0, 1]$.

### Conventions

In this section $k$ is an algebraically closed field of any characteristic, and $K/k$ is a function field of transcendence degree 4. A *model* is as in Definition 12.2.1, and we write $c_X(\nu)$ for the center of a valuation $\nu$ on a model $X$. For a normal projective model $M$ we put $N_M = c_M^{-1}(\mathrm{Reg}\, M)$, the set of the valuations of $K/k$ with a regular center on $M$. For a valuation $\nu$ we write $Z_M(\nu)$ for the closure of $c_M(\nu)$ in $M$.

K1 is $\mathrm{Princ}_4^{\rm w}(k)$ (Definition 12.7.10, part 1, and Conjecture 12.1.9): for a regular quasi-projective 4-fold $U$ and a nonzero coherent ideal $I = \mathcal{O}_U(-D) I'$ with $V(I')$ of codimension at least 2, there is a projective birational $\sigma \colon W \to U$ with $W$ regular, $I \mathcal{O}_W$ invertible and $\sigma$ an isomorphism over $U \setminus V(I')$. *Strong K1* is $\mathrm{Princ}_4(k)$ (Definition 12.7.10, part 3), where $\sigma$ is a composite of blowups along regular centers that lie in the locus where the transform of $I$ is not invertible. In characteristic 0 both are theorems (Theorem 3.25.4, part 2). In characteristic $p$ both are open. We use K1 only on the regular quasi-projective open set $\beta^{-1}(U_1)$ of a projective model $V_3$, as Step 3 of Construction 12.7.11 does.

We fix a triple $(V_0, V_1, N)$ as in $\mathrm{Fund}_4$ (Definition 12.6.1), with $U_i = \mathrm{Reg}\, V_i$ and $N = N(V_0, V_1) = N_{V_0} \cup N_{V_1}$. An admissible pair $(V_2, V_3)$ is as in Definition 3.67.1, with the morphisms $\pi \colon V_2 \to V_0$, $\alpha \colon V_2 \to V_1$ and $\beta \colon V_3 \to V_1$, and with $\gamma \colon V_3 \dashrightarrow V_2$ a morphism on $\beta^{-1}(U_1)$. We write $U_2 = \mathrm{Reg}\, V_2$, $L$ for the set of the centers on $V_2$ of the $\nu \in N$ with $c_{V_1}(\nu)$ singular, $\Phi$ for the fundamental locus of $V_2 \dashrightarrow V_3$, $A = \alpha^{-1}(U_1)$ and $B = A \setminus U_2$. The set $\Phi$ is closed (Lemma 12.2.23), and it has codimension at least 2 (Theorem 12.2.24). The pair is *strong* if $\beta^{-1}(U_1) \to U_1$ is a composite of blowups along regular centers. The condition (A$^{\rm w}$) for the pair asks for an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and $\overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2$. For a finite set $N_0 \subseteq N$ the condition (A$^{\rm w}$)$(N_0)$ is the form of Definition 12.7.12 with the sets $L_0$ and $A_0$.

We write $\mathrm{Res}_4^{\rm iso, pr}(k)$ for the projective form of $\mathrm{Res}_4^{\rm iso}(k)$ (Definition 12.7.1, part 3): each normal projective 4-fold $X$ over $k$ has a projective birational morphism $h \colon Y \to X$ with $Y$ regular and $h$ an isomorphism over $\mathrm{Reg}\, X$. Definition 12.7.1 and Definition 12.17.1 ask only for a proper $h$. Chow's lemma makes a proper $h$ projective, but then $Y$ need not stay regular, so the projective form is a real extra hypothesis.

### What the literature says

In dimension 3 the patching of local resolutions into a global one is due to Zariski [Zar44] in characteristic 0, and to Abhyankar [Abh66], Cutkosky [Cut09] and Cossart and Piltant [CP08, CP09] in characteristic $p$. Piltant states it as a set of axioms [Pil]. Cutkosky explains the structure in [Cut09, Section 3, Step 4]. By the quasi-compactness of the Zariski-Riemann space, a resolution follows from patching finitely many local resolutions. A birational morphism is the blowup of an ideal sheaf, and principalization is needed, and he writes that it is essential to blow up only above the locus where the ideal sheaf is not principal. In dimension 3 a birational morphism of regular 3-folds factors over the generic point of a curve as a sequence of blowups of curves, and he writes that this fails completely in higher dimensions. So the patching in dimension 3 uses two inputs: a principalization that changes nothing where the ideal is already principal, and a structure theorem for birational maps over the generic points of curves. The first is the isomorphism clause of K1. In dimension 4 the second would be about surfaces in the fundamental locus, and Section 3.70 finds such a surface, $S_{13}$, in Construction 3.24.19.

No source that we know reduces global resolution to local uniformization in dimension at least 4. Temkin says that this reduction is not known in higher dimensions [Tem13, Section 1.2(ii)]. A sentence of the same content is attributed to the introduction of [CM17], but we have not checked the quote against the text. Remark 12.17.14 audits [Cut09, Section 17] in dimension 4, and Section 12.17 compares a blowup over the non-principal locus with a resolution that is an isomorphism over the regular locus. All the patching proofs that we know use one control: change a model only over the locus where an ideal is not principal. This is the control (Loc) of Definition 12.19.2, and it is what makes a method form of K2 differ from $\mathrm{Fund}_4$.

### Compactness

**Lemma 12.19.1 (quasi-compactness).**

1. Let $X$ be a model of $K/k$, and let $O \subseteq X$ be open. Then $c_X^{-1}(O)$ is open and quasi-compact in $\operatorname{ZR}(K/k)$.
2. For each normal projective model $M$, the set $N_M$ is open and quasi-compact. So $N = N_{V_0} \cup N_{V_1}$ is open and quasi-compact.
3. Let $(V_2, V_3)$ be an admissible pair. Then $N_{V_1} = c_{V_2}^{-1}(A)$. The set $E = c_{V_2}^{-1}(B)$ is closed in $N_{V_1}$, so it is quasi-compact.
4. Each point of a model is the center of a valuation of $K/k$.

Lean: no Lean statement has this form. The related facts on `main` are `Singularity.T8Compactness.isCompact_setOf_forall_mem` (the valuation rings that contain a given subalgebra form a compact set), `Singularity.T8Compactness.isCompact_setOf_hasCenterOn` (the valuations with a center on a finite set of charts form a compact set) and `Singularity.T8RegularLocus.isOpen_setOf_hasRegularCenterOn_of_isModel` (the set $N_M$ is open).

Status: proved here.

*Proof.* Part 1. The open set $O$ is a model. A valuation has a center on $O$ if and only if it has a center on $X$ that lies in $O$, because a center on $O$ is also a center on $X$, and a valuation has at most one center on the separated $X$ (Proposition 12.2.5). So $c_X^{-1}(O)$ is the set of the valuations with a center on $O$, and Lemma 12.3.5, applied to the model $O$, shows that it is open and quasi-compact. Part 2. $\mathrm{Reg}\, M$ is open (Theorem 12.3.6), so part 1 applies, and a finite union of quasi-compact sets is quasi-compact. Part 3. The center of $\nu$ on $V_1$ is $\alpha(c_{V_2}(\nu))$ (Proposition 12.2.13), so $c_{V_1}(\nu) \in U_1$ if and only if $c_{V_2}(\nu) \in A$. The set $B = A \cap \mathrm{Sing}\, V_2$ is closed in $A$, and $c_{V_2}$ is continuous (Lemma 12.3.5), so $E$ is closed in $N_{V_1}$. A closed subset of a quasi-compact space is quasi-compact. Part 4. A valuation ring of $K$ dominates the local ring of the point (Volume 3, Theorem 1.3.2), and it contains $k$. $\square$

Lemma 12.3.5 states part 1 for $O = X$. Part 2 corrects a claim of an earlier research note of this project, which said that $N$ is not quasi-compact. The handbook never made that claim. Remark 12.18.17, part 2, says only that $N$ is infinite.

### Controls and the method forms

A *repair* of an admissible pair $(V_2, V_3)$ is an admissible pair $(V_2', V_3')$ for the same triple, with projective birational morphisms $f \colon V_2' \to V_2$ and $g \colon V_3' \to V_3$ that are compatible with $\pi$, $\alpha$ and $\beta$. We write $U_2'$, $L'$, $\Phi'$, $A' = f^{-1}(A)$ and $B'$ for the sets of the repair. By Lemma 3.67.2, $L' = f^{-1}(L)$. Let $\mathrm{Ex}(f) \subseteq V_2$ be the closed set of the points over which $f$ is not an isomorphism.

**Definition 12.19.2 (controls).** The controls on $f$ are these.

- (W) $f^{-1}(U_2) \subseteq \mathrm{Reg}\, V_2'$. This is regular preservation.
- (B) $f$ is a composite of blowups along centers that are regular at each of their points over $U_2$, each followed by normalization.
- (Loc) (W) holds, and $\mathrm{Ex}(f) \cap U_2 \subseteq \Phi$. So $f$ changes the regular part of $V_2$ only inside the fundamental locus.
- (S) $\mathrm{Ex}(f) \cap U_2 = \emptyset$. So $f$ is an isomorphism over $U_2$.

The matching controls on $g$ are these.

- (W3) $g^{-1}(\beta^{-1}(U_1))$ is regular.
- (B3) Over $\beta^{-1}(U_1)$, $g$ is a composite of blowups along regular centers.
- (Loc3) (W3) holds, and $g$ is an isomorphism over $\beta^{-1}(U_1) \setminus \gamma^{-1}(\mathrm{Ex}(f))$.

Lean: the control (S) is encoded valuation by valuation by `Singularity.T8KernelTwoMethod.IsIsoAtCenter` (tamnd/singularity-lean#1015): $V_2'$ and $V_2$ have the same local ring at the center of each valuation with a regular center on $V_2$. The other controls have no Lean counterpart.

Status: definition.

We have (S) $\Rightarrow$ (Loc) $\Rightarrow$ (W) and (B) $\Rightarrow$ (W) (Exercise 1). The set in (Loc3) is open, because $\mathrm{Ex}(f)$ is closed and $\gamma$ is continuous on $\beta^{-1}(U_1)$. Under (W), properties 1 and 2 of Definition 3.67.1 hold for the repair, and under (W3) property 3 holds (Exercise 2). So only property 4 needs a check.

**Definition 12.19.3 (the method forms of K2).** Let $c \in \{\mathrm{W}, \mathrm{B}, \mathrm{Loc}, \mathrm{S}\}$, and let $(V_2, V_3)$ be an admissible pair.

1. $\mathrm{K2}^{\rm meth}_c(V_2, V_3)$ is the statement: there is a repair $(V_2', V_3')$ of $(V_2, V_3)$ such that $f$ satisfies $(c)$, $g$ satisfies (W3) if $c = \mathrm{W}$, (B3) if $c = \mathrm{B}$ and (Loc3) if $c \in \{\mathrm{Loc}, \mathrm{S}\}$, and $(V_2', V_3')$ satisfies (A$^{\rm w}$). The *strong form* also asks that the repair is a strong pair.
2. $\mathrm{K2}^{\rm meth}_c$ is the statement that $\mathrm{K2}^{\rm meth}_c(V_2, V_3)$ holds for each triple as in $\mathrm{Fund}_4$ and each admissible pair for it. We call $\mathrm{K2}^{\rm meth}_{\rm S}$ the *S-form* and $\mathrm{K2}^{\rm meth}_{\rm W}$ the *W-form* of K2.
3. For a finite set $N_0 \subseteq N$, the *finite form* $\mathrm{K2}^{\rm meth}_c(V_2, V_3; N_0)$ is the same statement with (A$^{\rm w}$)$(N_0)$ in place of (A$^{\rm w}$).

Lean: the S-form is `Singularity.T8KernelTwoMethod.KernelTwoMethodS`, and the W-form is `Singularity.T8KernelTwoMethod.KernelTwoMethodW` (tamnd/singularity-lean#1015). Both quantify over projective normal $V_0$ and $V_1$ and over all projective data as in Construction 12.7.11. In `KernelTwoMethodS` the clause on $V_3$ is (Loc3), stated valuation by valuation for the valuations with a regular center on $V_1$. The B-form, the Loc-form and the finite forms have no Lean counterpart.

Status: definition.

The strong B-form for all strong pairs is Problem 3.67.16, up to normalization: a composite of normalized blowups of the projective $V_2$ is the blowup of one ideal [Har, Chapter II, Theorem 7.17], and Problem 3.67.16 asks for blowups without normalization.

### Where the method forms sit

**Theorem 12.19.4 (where the method forms sit).**

1. Assume K1. Let $c$ be a control. If $\mathrm{K2}^{\rm meth}_c(V_2, V_3)$ holds for one admissible pair $(V_2, V_3)$ of the triple, then the conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1, N)$. So K1 and $\mathrm{K2}^{\rm meth}_c$ give $\mathrm{Fund}_4$.
2. $\mathrm{Fund}_4$ gives $\mathrm{K2}^{\rm meth}_{\rm W}$, with no use of K1 (Proposition 12.19.5). So, given K1, $\mathrm{K2}^{\rm meth}_{\rm W}$ is equivalent to $\mathrm{Fund}_4$.
3. Let $\mathrm{Fund}_4^\Phi(V_2, V_3)$ be the statement: there is a normal projective model $W$ that dominates $V_2$ and $V_3$, is regular at the centers of all the valuations in $N_{V_2} \cup N_{V_3}$, and such that $W \to V_2$ is an isomorphism over $U_2 \setminus \Phi$. Then $\mathrm{Fund}_4^\Phi(V_2, V_3)$ gives $\mathrm{K2}^{\rm meth}_{\rm Loc}(V_2, V_3)$.
4. Assume K1. Assume that there is a projective birational morphism $h \colon Y \to V_2$ that is an isomorphism over $U_2$ and such that $h^{-1}(A)$ is regular. Then $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3)$ holds, with $B' = \emptyset$. With strong K1 and a strong pair, the repair is strong. In particular, K1 and $\mathrm{Res}_4^{\rm iso, pr}(k)$ give the S-form.
5. Let $(V_2', V_3')$ be a repair of $(V_2, V_3)$ such that $f$ satisfies (S). Then $f^{-1}(\Phi \cap U_2) \subseteq \Phi'$. So if $\Phi \cap U_2 \ne \emptyset$, no repair with $\Phi' \cap f^{-1}(U_2) = \emptyset$ satisfies (S). In particular no pair of the form $(W, W)$ is a witness for $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3)$. This happens: for each strong pair $(V_2, V_3)$ of Construction 3.24.19 with $V_2 = V_0$, the generic point $\xi$ of $S_{13}$ lies in $\Phi \cap U_2$.

Lean: part 1 for $c = \mathrm{S}$ is `Singularity.T8KernelTwoMethod.kernelTwoProjective_of_kernelTwoMethodS` and `Singularity.T8KernelTwoMethod.fundamentalPairProjective_of_kernelTwoMethodS` (tamnd/singularity-lean#1015). They take as hypotheses `Singularity.T8KernelTwoMethod.CutkoskyDataExistsProjective` (the existence of data, Construction 12.7.11) and `Singularity.T8KernelsQP.RemovalStepProjective` (Step 5). In the handbook both come from K1; in Lean the second comes from K1 by `Singularity.T8KernelsQP.removalStepProjective_of_kernelOne`, and the first has no Lean proof from K1. Part 2 is `Singularity.T8KernelTwoMethod.kernelTwoMethodW_of_fundamentalPairProjective` and `Singularity.T8KernelTwoMethod.kernelTwoMethodW_iff`. Parts 3, 4 and 5 have no Lean counterpart. Part 5 is about Construction 3.24.19, which is not in Lean, so the statement that the trivial pair is not a witness is not a Lean theorem.

Status: proved here.

So K1 and $\mathrm{Res}_4^{\rm iso, pr}$ give the S-form, the S-form gives the Loc-form, and each of them gives $\mathrm{Fund}_4$ with K1. Whether $\mathrm{Fund}_4$ gives the S-form is open. Part 5 says only that the trivial pair does not give it. It does follow from $\mathrm{Fund}_4$ together with (LU$_p$), K6 and the projective form of $\mathrm{Res}_4^{\rm iso}$ (Remark 12.19.18). So the S-form does not collapse only relative to K6: it is a new input as long as K6 is open.

*Proof.* Part 1. A repair is an admissible pair with (A$^{\rm w}$). The proof of Theorem 12.7.13, Steps 5 and 6, uses only properties 1 to 4 of Definition 3.67.1, the condition (A$^{\rm w}$), and K1 on the regular quasi-projective open set $\tilde U_2$. So it applies to the repair and gives $\mathrm{Fund}_4$ for the triple. Compare Proposition 3.67.3, part 1, which states this for each admissible pair under $\mathrm{Princ}_4$. With K1, Construction 12.7.11 gives an admissible pair for each triple, so K1 and $\mathrm{K2}^{\rm meth}_c$ give $\mathrm{Fund}_4$.

Part 2 is Proposition 12.19.5.

Part 3. Let $W$ be as in $\mathrm{Fund}_4^\Phi(V_2, V_3)$, with $f \colon W \to V_2$ and $g \colon W \to V_3$, and put $V_2' = V_3' = W$. As in the proof of Proposition 3.67.3, part 2, $(W, W)$ is an admissible pair with $\Phi' = \emptyset$, so it is a repair. By Lemma 12.19.1, part 4, each point of $W$ over $U_2$ is the center of a valuation in $N_{V_2}$, so it is regular. This is (W), and with the hypothesis it gives (Loc). In the same way each point of $W$ over $\beta^{-1}(U_1) \subseteq \mathrm{Reg}\, V_3$ is regular, which is (W3). For (Loc3), let $O_2 = V_2 \setminus \mathrm{Ex}(f)$ and $\delta = g \circ f^{-1} \colon O_2 \to V_3$, a birational morphism. Let $y \in \beta^{-1}(U_1)$ with $\gamma(y) \in O_2$. The composite $\delta \circ \gamma$ is a birational morphism from the open set $\gamma^{-1}(O_2) \cap \beta^{-1}(U_1)$ to $V_3$, so it is the inclusion (Lemma 12.2.11), and $\delta(\gamma(y)) = y$. Put $O_2' = O_2 \cap \delta^{-1}(\beta^{-1}(U_1))$ and $Y_0 = \gamma^{-1}(O_2') \cap \beta^{-1}(U_1)$. Then $\gamma(y) \in O_2'$, and by Lemma 12.2.11 again $\gamma \circ \delta$ is the identity of $O_2'$ and $\delta \circ \gamma$ is the identity of $Y_0$. So $\gamma \colon Y_0 \to O_2'$ is an isomorphism. On $f^{-1}(O_2')$ we have $g = \delta \circ f$, so $g$ maps $f^{-1}(O_2')$ isomorphically onto the open set $Y_0$. Let $w = f^{-1}(\gamma(y))$. Then $g(w) = y$, and $w$ is the only point of $g^{-1}(y)$ in the open set $f^{-1}(O_2')$, with residue field $\kappa(y)$. So $\{w\}$ is open and closed in the fiber $g^{-1}(y)$. The morphism $g$ is proper and birational and $V_3$ is normal, so the fiber is connected by Zariski's Main Theorem [Har, Chapter III, Corollary 11.4]. So $g^{-1}(y) = \{w\}$. The set $C = g(W \setminus f^{-1}(O_2'))$ is closed, because $g$ is proper, and $y \notin C$. Over $Y_0 \setminus C$, a neighbourhood of $y$, the morphism $g$ is an isomorphism. This is (Loc3). Finally (A$^{\rm w}$) holds with $\tilde U_2 = \mathrm{Reg}\, W$, because $\Phi' = \emptyset$ and $L' \subseteq f^{-1}(U_2) \subseteq \mathrm{Reg}\, W$.

Part 4. Step 1: the model $V_2'$. Let $V_2'$ be the normalization of $Y$, with $f \colon V_2' \to V_2$. It is a normal projective model, and $f$ is projective and birational. The normalization is an isomorphism over the normal open sets $h^{-1}(U_2) \cong U_2$ and $h^{-1}(A)$. So $f$ is an isomorphism over $U_2$, which is (S), and $A' = f^{-1}(A) \cong h^{-1}(A)$ is regular. By [Har, Chapter II, Theorem 7.17], $V_2' = \mathrm{Bl}_I V_2$ for a coherent ideal $I$, and $I \mathcal{O}_{V_2'}$ is invertible.

Step 2: the model $V_3'$. This step uses only that $V_2' = \mathrm{Bl}_I V_2$ is normal and satisfies (W), and we use it again in Proposition 12.19.6 and Theorems 12.19.7, 12.19.8 and 12.19.12. Put $U = \beta^{-1}(U_1)$, a regular quasi-projective 4-fold, and let $\gamma \colon U \to V_2$ be the morphism of property 4. Apply K1 to the ideal $\gamma^{-1} I \cdot \mathcal{O}_U = \mathcal{O}_U(-D) I''$. It gives a projective birational $\sigma \colon W' \to U$ with $W'$ regular, $I \mathcal{O}_{W'}$ invertible, and $\sigma$ an isomorphism over $U \setminus V(I'')$. Since $I \mathcal{O}_{W'}$ is invertible, $\gamma \circ \sigma$ factors through $\mathrm{Bl}_I V_2 = V_2'$ [Har, Chapter II, Proposition 7.14]. The morphism $\sigma$ is projective and birational and $U$ is quasi-projective, so $W' = \mathrm{Bl}_H U$ for a coherent ideal $H$ [Har, Chapter II, Theorem 7.17]. Let $H^\sharp$ be the extension of $H$ to $V_3$ of Lemma 12.7.7, part 1, and let $g \colon V_3' \to V_3$ be the normalization of $\mathrm{Bl}_{H^\sharp} V_3$. Blowups commute with restriction to open sets, and $W'$ is regular, so normal. So $g^{-1}(U) \cong W'$. Now we check the properties of the repair. Properties 1 and 2 hold by (W), since $L' = f^{-1}(L) \subseteq f^{-1}(U_2) \subseteq \mathrm{Reg}\, V_2'$. Property 3 and (W3) hold, because $g^{-1}(U) \cong W'$ is regular. Property 4 holds, because $V_3' \dashrightarrow V_2'$ agrees on a dense open set with the morphism $W' \to V_2'$ (Lemma 12.2.11). For (Loc3), let $y \in U$ with $\gamma(y) \notin \mathrm{Ex}(f)$. Near $\gamma(y)$ the model $V_2'$ is $V_2$, and $I \mathcal{O}_{V_2'}$ is invertible, so $I$ is invertible near $\gamma(y)$. So $\gamma^{-1} I \cdot \mathcal{O}_U$ is principal near $y$. There it equals $\mathcal{O}_U(-D)$, so $I''$ is the unit ideal near $y$ and $y \notin V(I'')$. So $\sigma$, and with it $g$, is an isomorphism over a neighbourhood of $y$. If K1 is strong, the centers of $\sigma$ lie over the locus where $\gamma^{-1} I \cdot \mathcal{O}_U$ is not invertible, so the same argument applies, and if the pair is strong, then $g^{-1}(U) \to U \to U_1$ is a composite of blowups along regular centers, so the repair is strong.

Step 3: (A$^{\rm w}$). Take $\tilde U_2 = \mathrm{Reg}\, V_2'$. It contains $L'$ by (S), and it contains $A'$. So $\overline{\Phi' \cap \tilde U_2} \cap A' \subseteq A' \subseteq \tilde U_2$, and $B' = A' \setminus \mathrm{Reg}\, V_2' = \emptyset$. For the last claim, apply $\mathrm{Res}_4^{\rm iso, pr}(k)$ to $V_2$.

Part 5. Let $p \in f^{-1}(U_2)$, and assume that $V_2' \dashrightarrow V_3'$ is defined at $p$. Composing with $g$, the map $V_2' \dashrightarrow V_3$ is defined at $p$. By (S), $f$ is an isomorphism over the open set $U_2$, so $V_2 \dashrightarrow V_3$ is defined at $f(p)$, and $f(p) \notin \Phi$. This proves $f^{-1}(\Phi \cap U_2) \subseteq \Phi'$. For $(W, W)$ the fundamental locus is empty. For Construction 3.24.19, Corollary 3.70.6, part 1, gives $\xi \in \Phi$ for each strong pair with $V_2 = V_0$. The closure $S_{13}$ of $\xi$ contains the point $p_2 \in L \subseteq U_2$, and $U_2$ is open, so $\xi \in U_2$. $\square$

The hypothesis of part 4 can also be given on $A$ alone. If $J$ is a coherent ideal on $A$ with $V(J) \subseteq B$ such that the normalized blowup of $A$ along $J$ is regular, then the extension $J^\sharp + I_{\bar B}^n$ of Lemma 12.7.7, part 2, has its cosupport in $\bar B \subseteq \mathrm{Sing}\, V_2$, and its normalized blowup is an $h$ as in part 4.

**Proposition 12.19.5 (the W-form collapses).** $\mathrm{Fund}_4$ for the pair $(V_2, V_3)$ gives $\mathrm{K2}^{\rm meth}_{\rm W}(V_2, V_3)$, with the repair $(W, W)$, where $W$ is the model of $\mathrm{Fund}_4$. The repair is strong if $W \to V_1$ is a composite of blowups along regular centers over $U_1$, and $\mathrm{Fund}_4$ does not give that.

Lean: `Singularity.T8KernelTwoMethod.kernelTwoMethodW_of_fundamentalPairProjective` and `Singularity.T8KernelTwoMethod.kernelTwoMethodW_iff` (tamnd/singularity-lean#1015). The trivial pair also gives data for each pair: `Singularity.T8KernelTwoMethod.cutkoskyDataExistsProjective_of_fundamentalPairProjective`. The remark on the strong reading has no Lean counterpart.

Status: proved here.

*Proof.* $\mathrm{Fund}_4$ for $(V_2, V_3)$ gives a normal projective model $W$ that dominates $V_2$ and $V_3$, so also $V_0$ and $V_1$, and is regular at the centers of all the valuations in $N_{V_2} \cup N_{V_3}$. By Lemma 12.19.1, part 4, each point of $W$ over $U_2$ is regular, which is (W), and each point of $W$ over $\beta^{-1}(U_1) \subseteq \mathrm{Reg}\, V_3$ is regular, which is (W3) and property 3. The map $W \dashrightarrow W$ is the identity, so property 4 holds and $\Phi' = \emptyset$. Then (A$^{\rm w}$) holds with $\tilde U_2 = \mathrm{Reg}\, W$, which contains $L'$. $\square$

This is the main lesson of the first half of the section. A method form whose only control is regular preservation is a restatement of $\mathrm{Fund}_4$. The same trivial pair proves the Lean form of K2 from $\mathrm{Fund}_4$. The controls that make a difference are those that forbid a change of $U_2$ away from $\Phi$: (Loc), (S), and in a weaker sense (B).

**Proposition 12.19.6 (toric $V_2$).** Let $(V_2, V_3)$ be an admissible pair, and assume that $V_2$ is a toric variety for a split torus $T$.

1. K1 gives $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3)$, with $B' = \emptyset$.
2. Assume in addition that $V_1$ and $V_3$ are toric for the torus $T$ and that $\beta$ and $\gamma$ are equivariant. Then the conclusion of part 1 holds with no conjecture: the toric principalization of Theorem 3.25.4, part 3, replaces K1.

Lean: none.

Status: proved here, given the first sentence of Proposition 12.17.31, part 1, and the toric facts of [CLS, Theorem 11.1.9] and [KKMS, Chapter I].

*Proof.* Part 1. Let $\Sigma$ be the fan of $V_2$. By Proposition 12.17.31, part 1, $\mathrm{Reg}\, V_2$ is the union of the open sets $X_\sigma$ for the regular cones $\sigma \in \Sigma$. This holds over each field. A sequence of star subdivisions gives a regular refinement $\Sigma'$ of $\Sigma$ that keeps each regular cone of $\Sigma$, and the toric morphism $h \colon X_{\Sigma'} \to V_2$ is projective [CLS, Theorem 11.1.9]. The argument is combinatorial, and projectivity over $k$ comes from a relatively ample invariant divisor [KKMS, Chapter I, Section 2]. So $h$ is an isomorphism over $\mathrm{Reg}\, V_2$, and $X_{\Sigma'}$ is regular. Theorem 12.19.4, part 4, applies.

Part 2. The regular locus $U_1$ of the toric variety $V_1$ is a union of orbits, by Proposition 12.17.31, part 1, so it is invariant, and so is $U = \beta^{-1}(U_1)$, because $\beta$ is equivariant. So $U$ is the toric variety of a subfan $\Delta$ of the fan of $V_3$, and all the cones of $\Delta$ are regular. The projective toric morphism $h$ is the normalized blowup of an invariant ideal $I$ on $V_2$ [KKMS, Chapter I, Section 2], so we may run Step 2 of the proof of Theorem 12.19.4, part 4, with this $I$ and with $V_2' = X_{\Sigma'}$. The map $\gamma \colon U \to V_2$ is equivariant, so $\gamma^{-1} I \cdot \mathcal{O}_U$ is invariant, and on each invariant affine chart of $U$ it is generated by monomials. In place of K1 we need a projective birational toric $\sigma \colon W' \to U$ with $W'$ regular, with the ideal invertible on $W'$, and with $\sigma$ an isomorphism where the ideal is already invertible. The ideal defines a piecewise linear function on $|\Delta|$, the minimum of the linear forms of its monomials, and the ideal is invertible on $X_\delta$ exactly when this function is linear on $\delta$. Subdivide each cone of $\Delta$ into the domains of linearity of the function. This is the normalized blowup of the ideal, so it is projective, and it does not change the cones on which the function is linear. Then resolve the new fan with [CLS, Theorem 11.1.9], which keeps the regular cones. The result is a toric $\sigma$ as required, and Theorem 3.25.4, part 3, records it. The rest of Step 2 and Step 3 do not use K1. $\square$

For a strong repair in part 2 one needs a toric principalization by blowups along regular centers that is an isomorphism where the ideal is invertible. Goward gives a principalization of monomial ideals by blowups along regular centers in each characteristic [Gow05]. We have not checked that its centers lie in the locus where the ideal is not invertible.

For Construction 3.24.19 with $V_2 = V_0$, the models $V_0$, $V_1$ and $V_2$ are toric for one torus, and $V_3$ can be chosen toric as well. So part 2 recovers the toric solution of Remark 3.67.12, part 3. Section 3.70 therefore does not refute the S-form. By Corollary 3.70.6, part 4, each solution must change $V_2$ at $z$, and if it is an isomorphism near $\xi$, it must make the points of $\Xi$ over $z$ regular, where $\Xi$ is the closure of the point over $\xi$. The next subsection shows how the toric solution does both.

### A worked example: the point $z$ of Construction 3.24.19

We use the notation of Construction 3.24.19 and of the start of Section 3.70, in the coordinates $(t, x, y, z)$ of $N = \mathbb{Z}^4$. Write $g_1 = (0,0,1,3)$, $g_2 = (0,1,1,1)$ and $g_3 = (0,2,1,0)$ for the rays of $\sigma_0$, and $r' = (-2,1,1,1)$. The singular point $z \in B$ of $V_2 = V_0$ is the fixed point of the cone $D' = \langle g_1, g_2, g_3, r' \rangle$, of determinant $-2$. We find the singular locus of the chart $U_{D'}$, and a toric resolution of $U_{D'}$ that is an isomorphism over its regular locus.

First, the faces of $D'$. The face $\sigma_0 = \langle g_1, g_2, g_3 \rangle$ is regular, because $D = \langle \sigma_0, r \rangle$ has determinant 1. The vector
$$w = \tfrac12 (g_2 + r') = (-1, 1, 1, 1)$$
is in $N$, and it is in the relative interior of the face $\langle g_2, r' \rangle$. It is not in $\mathbb{Z} g_2 + \mathbb{Z} r'$, so this face is not regular. Next, $r' = 2w - g_2$, so
$$\det \langle g_1, g_2, g_3, r' \rangle = 2 \det \langle g_1, g_2, g_3, w \rangle, \qquad \det \langle w, g_1, g_3, r' \rangle = \pm \det \langle w, g_1, g_2, g_3 \rangle.$$
Since $\det D' = -2$, both cones $\langle w, g_1, g_2, g_3 \rangle$ and $\langle w, g_1, g_3, r' \rangle$ have determinant $\pm 1$. So the face $\langle g_1, g_3, r' \rangle$ and its faces $\langle g_1, r' \rangle$ and $\langle g_3, r' \rangle$ are regular. The faces of $D'$ that are not regular are therefore exactly the faces that contain $\langle g_2, r' \rangle$: the cone $D'$ itself, $\langle g_1, g_2, r' \rangle$, $\langle g_2, g_3, r' \rangle$ and $\langle g_2, r' \rangle$. By Proposition 12.17.31, part 1,
$$\mathrm{Sing}\, U_{D'} = V(\langle g_2, r' \rangle) \cap U_{D'},$$
the closure of the orbit of $\langle g_2, r' \rangle$, a surface through $z$. The vector $w = v_5 + 2(e_x + e_y + e_z)$ is in the interior of $C'$, so this surface maps to the regular point $p_1'$ of $V_1$, and it lies in $B$.

Second, the star subdivision at $w$. It replaces each cone that contains $w$, that is, each cone that has $\langle g_2, r' \rangle$ as a face, by the joins of $w$ with its faces that do not contain $w$. On $D'$ it gives the two regular cones $\langle w, g_1, g_2, g_3 \rangle$ and $\langle w, g_1, g_3, r' \rangle$ and their faces. So over $U_{D'}$ the star at $w$ is a toric resolution $f$, and it is an isomorphism exactly over $U_{D'} \setminus V(\langle g_2, r' \rangle) = \mathrm{Reg}\, U_{D'}$. Over $U_{D'}$ we have $\mathrm{Ex}(f) = \mathrm{Sing}\, U_{D'}$, which contains $z$.

Third, the three features. The repair changes $V_2$ at $z$, as Theorem 3.70.5, part 2, demands. The face $F_{13} = \langle g_1, g_3 \rangle$ and the cone $\sigma_0$ do not contain $\langle g_2, r' \rangle$, so neither $\xi$ nor $\eta_\Gamma$ lies in $\mathrm{Ex}(f)$, and $f$ is an isomorphism near both. By Theorem 12.19.4, part 5, the closure $\Xi = V(F_{13})$ of the point over $\xi$ stays in $\Phi'$. Its points over $z$ are the orbits of the cones that contain $F_{13}$ and whose relative interior lies in the interior of $D'$. These are $\langle w, g_1, g_3 \rangle$, $\langle w, g_1, g_2, g_3 \rangle$ and $\langle w, g_1, g_3, r' \rangle$, all regular. So the points of $\Xi$ over $z$ are regular, as Corollary 3.70.6, part 4, demands. The repair does not remove $\Xi$ from the fundamental locus. It wins because $\Xi \cap A'$ becomes regular, and then (A$^{\rm w}$) cannot fail along $\Xi$.

### Finite sets of valuations

**Theorem 12.19.7 (finite sets with $\mathrm{LU}^{\rm iso}$).** Assume K1. Let $(V_2, V_3)$ be an admissible pair and $N_0 \subseteq N$ a finite set. Let $\nu_1, \dots, \nu_m$ be the members of $N_0$ with $c_{V_2}(\nu_i) \in B$. Assume that $\mathrm{LU}^{\rm iso}(\nu_1; V_2)$ holds, and that for $i \ge 2$, $\mathrm{LU}^{\rm iso}(\nu_i; M)$ holds for each normal projective model $M$ that dominates $V_2$. Then $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3; N_0)$ holds, with a repair with these properties.

1. $f$ is an isomorphism over $V_2 \setminus \bigcup_i Z_{V_2}(\nu_i)$, and $\bigcup_i Z_{V_2}(\nu_i) \subseteq \mathrm{Sing}\, V_2$.
2. The center on $V_2'$ of each $\nu \in N_0$ is regular.
3. (A$^{\rm w}$)$(N_0)$ holds with $\tilde U_2 = \mathrm{Reg}\, V_2'$.

With strong K1 and a strong pair, the repair is strong.

Lean: none.

Status: proved here, given K1.

*Proof.* Step 1. Each $\nu \in N_0$ has $c_{V_2}(\nu) \in L \cup A$. If $c_{V_1}(\nu)$ is singular, then $c_{V_2}(\nu) \in L \subseteq U_2$. Otherwise $c_{V_2}(\nu) \in A$. Since $L \cup (A \cap U_2) \subseteq U_2$, the members of $N_0$ with a singular center on $V_2$ are exactly $\nu_1, \dots, \nu_m$.

Step 2. Put $M_0 = V_2$. If $c_{M_{i-1}}(\nu_i)$ is singular, let $M_i \to M_{i-1}$ be the morphism of $\mathrm{LU}^{\rm iso}(\nu_i; M_{i-1})$. It is an isomorphism over $M_{i-1} \setminus Z_{M_{i-1}}(\nu_i)$, and $Z_{M_{i-1}}(\nu_i) \subseteq \mathrm{Sing}\, M_{i-1}$, because the singular locus is closed. Otherwise put $M_i = M_{i-1}$. By induction, the preimage of $U_2$ in $M_{i-1}$ is isomorphic to $U_2$, so it is regular and disjoint from $Z_{M_{i-1}}(\nu_i)$. So each step is an isomorphism over the preimage of $U_2$, and regular centers stay regular. The image of $Z_{M_{i-1}}(\nu_i)$ in $V_2$ lies in $Z_{V_2}(\nu_i)$, which lies in $\mathrm{Sing}\, V_2$ because $c_{V_2}(\nu_i) \in B$. Put $V_2' = M_m$. The composite $f$ is an isomorphism over $V_2 \setminus \bigcup_i Z_{V_2}(\nu_i) \supseteq U_2$, which gives part 1 and (S). Each $\nu_i$ has a regular center on $M_i$, and it stays regular. With Step 1 this gives part 2.

Step 3. $V_2'$ is a normal projective model and $f$ is projective and birational, so $V_2' = \mathrm{Bl}_I V_2$ for a coherent ideal $I$ [Har, Chapter II, Theorem 7.17]. Step 2 of the proof of Theorem 12.19.4, part 4, builds $V_3'$ and gives properties 1 to 4 and (Loc3), and the strong repair under the strong hypotheses.

Step 4. The set $A_0'$ consists of the centers of members of $N_0$, and they are regular by part 2. So $\overline{\Phi' \cap \tilde U_2} \cap A_0' \subseteq A_0' \subseteq \mathrm{Reg}\, V_2' = \tilde U_2$, and $L_0' \subseteq L' \subseteq \tilde U_2$. $\square$

The hypothesis asks more for $\nu_i$ with $i \ge 2$ than for $\nu_1$, because $\mathrm{LU}^{\rm iso}$ is applied on $M_{i-1}$ and not on $V_2$. Definition 12.18.34 asks for $\mathrm{LU}^{\rm iso}(\nu; M)$ on every normal projective $M$, but several results of Section 12.18 prove it only on the models that satisfy a condition. Such a result is a valid instance only if the condition holds on $V_2$ and is stable under the modifications of Step 2. The valid instances are these.

- Divisorial valuations (Corollary 12.18.44) and Abhyankar valuations of rank 1 (Theorems 12.18.41 and 12.18.43). They have $\mathrm{LU}^{\rm iso}$ on every model.
- Abhyankar valuations $\nu$ of rank 2 whose coarsening $\eta$ of rank 1 has a center of height 1 on $V_2$ (Theorem 12.18.61). This condition is stable. If $\operatorname{ht} P = 1$ on $V_2$, then $\mathcal{O}_{V_2, x_\eta}$ is a normal local domain of dimension 1, so it is a discrete valuation ring [Mat, Theorem 11.2]. It is dominated by $\mathcal{O}_\eta$, and a valuation ring is maximal for domination, so $\mathcal{O}_{V_2, x_\eta} = \mathcal{O}_\eta$. On a model $M$ that dominates $V_2$, the local ring at the center of $\eta$ lies between $\mathcal{O}_{V_2, x_\eta}$ and $\mathcal{O}_\eta$, so it is $\mathcal{O}_\eta$ again, and $\operatorname{ht} P = 1$ on $M$ (Exercise 6).
- At most one further Abhyankar valuation $\nu$ of rank 2 that satisfies (H$_\eta$) on $V_2$ (Theorem 12.18.66), or that has $P = \mathfrak{m}$ on $V_2$ (Corollary 12.18.67, part 2). It must be processed first, as $\nu_1$.

Theorem 12.18.66 is not an instance in general. Its condition (H$_\eta$) asks that $\mathcal{O}_{M, x_\eta}$ is regular of dimension $r_1$ with a regular system of parameters whose values form a basis of $\eta K$. This holds on one model, and it is not stable under modification. An earlier step of Step 2 is an isomorphism only off $Z_{M_{j-1}}(\nu_j)$, and this set may contain the center of the coarsening of a later $\nu_i$. Then (H$_\eta$) can fail on $M_{i-1}$. The same caveat applies to Theorem 12.18.59, Corollary 12.18.67, part 2, and Theorems 12.18.102 and 12.18.103. Each of them proves $\mathrm{LU}^{\rm iso}(\nu; M)$ for one model $M$, and the condition $P = \mathfrak{m}$ on $M$ is not stable either. The result also holds for a later $\nu_i$ if (H$_\eta$) holds on $V_2$ and $x_\eta(\nu_i) \notin Z_{V_2}(\nu_j)$ for the $\nu_j$ processed before it, because then the earlier steps do not touch $x_\eta(\nu_i)$.

**Theorem 12.19.8 (finite sets with $\mathrm{LU}^{\rm reg}$).** In Theorem 12.19.7, assume instead that $\mathrm{LU}^{\rm reg}(\nu_1; V_2)$ holds, and that for $i \ge 2$, $\mathrm{LU}^{\rm reg}(\nu_i; M)$ holds for each normal projective model $M$ that dominates $V_2$. Then $\mathrm{K2}^{\rm meth}_{\rm W}(V_2, V_3; N_0)$ holds. The morphism $g$ is an isomorphism over the part of $\beta^{-1}(U_1)$ where $\gamma^{-1} I \cdot \mathcal{O}$ is invertible, with $V_2' = \mathrm{Bl}_I V_2$.

Lean: none. The finite tool of Section 12.18, `Singularity.T8FiniteFundamental.simultaneous_of_regularPreservingLU`, builds $W$ over the normalized join and not a repair of a pair.

Status: proved here, given K1.

*Proof.* Run the proof of Theorem 12.19.7 with $\mathrm{LU}^{\rm reg}$ in place of $\mathrm{LU}^{\rm iso}$. Each step keeps the preimage of the regular locus regular (Definition 12.18.13), so regular centers stay regular and $f$ satisfies (W). Step 2 of the proof of Theorem 12.19.4, part 4, needs only (W), and its argument for (Loc3) gives the isomorphism over the part where $\gamma^{-1} I \cdot \mathcal{O}$ is invertible. $\square$

The conditional instances are the Abhyankar valuations of rank 2 (Theorem 12.18.90) and, more generally, the Abhyankar valuations of each rank (Theorem 12.18.106). Both assume $n \le 4$ and Hypotheses 12.18.70 and 12.18.86, the embedded resolution of surfaces of [CJS20]. They give $\mathrm{LU}^{\rm reg}$ on every model, so the order does not matter. Corollary 12.18.67, part 1, gives $\mathrm{LU}^{\rm reg}(\nu; M)$ only on the models with $x_\eta \in \mathrm{Sing}\, M$, so it is a valid instance only for $\nu_1$.

**Remark 12.19.9 (why the finite results are a test and not a step).** Theorems 12.19.7 and 12.19.8 reach (A$^{\rm w}$)$(N_0)$ by making every center in $A_0'$ regular. They never use $\Phi'$. So the finite form carries no information about the patching. It is simultaneous local uniformization of the members of $N_0$ that lie over $B$, together with K1 on the side of $V_3$. The finite results show that no single finite set of valuations is an obstruction. They do not say how to cover the set $E = c_{V_2}^{-1}(B)$, which is infinite but quasi-compact (Lemma 12.19.1, part 3). This is the precise sense of item 3 of the list "Relation to the rest of the handbook" in Section 12.18: the finite form is a test of the method, not a step of the proof of Target T8.

Status: proved here.

### From finite sets to the whole space

In Definition 12.18.13, $\mathrm{LU}^{\rm reg}(\omega)$ gives, for each normal projective model $M$, a modification $W_M \to M$, and so an open set $\mathcal{N}_M = c_{W_M}^{-1}(\mathrm{Reg}\, W_M)$ that contains $\omega$. This open set depends on $M$. To pass from finitely many valuations to all of $N$ we need open sets that do not depend on $M$. The next definition changes the order of the quantifiers.

**Definition 12.19.10 (local forms of $\mathrm{LU}$).** Let $\omega \in \operatorname{ZR}(K/k)$.

1. $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds if there is an open neighbourhood $\mathcal{N}$ of $\omega$ in $\operatorname{ZR}(K/k)$ with this property: for each normal projective model $M$ there is a projective birational $f \colon M' \to M$, with $M'$ a normal projective model, such that $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, M'$ and $c_{M'}(\omega') \in \mathrm{Reg}\, M'$ for all $\omega' \in \mathcal{N}$.
2. $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ is the same, with "$f$ is an isomorphism over $\mathrm{Reg}\, M$" in place of "$f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, M'$".

Lean: part 1 is `Singularity.T8KernelTwoMethod.RegularPreservingLULocal` (tamnd/singularity-lean#1015), for an $\omega$ with a regular center on a projective normal model $M_1$ and with $\mathcal{N}$ inside $N_{M_1}$. For such an $\omega$ this is the same statement, because $N_{M_1}$ is an open neighbourhood of $\omega$. Part 2 has no Lean counterpart.

Status: definition.

**Theorem 12.19.11 ($\mathrm{Fund}_4$ is local on the Zariski-Riemann space).** The following are equivalent.

1. $\mathrm{Fund}_4$ holds for each pair of normal projective models of $K/k$.
2. $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for each $\omega \in \operatorname{ZR}(K/k)$ that has a regular center on some normal projective model.

Lean: the direction from part 1 to part 2 is `Singularity.T8KernelTwoMethod.regularPreservingLULocal_of_fundamentalPairProjective` (tamnd/singularity-lean#1015). The converse has no Lean counterpart. It would need the quasi-compactness of $N_M$ in Lean, a projective normal model that dominates two projective normal models, and an iteration.

Status: proved here.

*Proof.* Part 2 gives part 1. Let $V_0$ and $V_1$ be normal projective models. Each $\omega \in N = N(V_0, V_1)$ has a regular center on $V_0$ or on $V_1$, so part 2 gives an open set $\mathcal{N}_\omega \ni \omega$. By Lemma 12.19.1, part 2, $N$ is quasi-compact, so finitely many of these sets, $\mathcal{N}_1, \dots, \mathcal{N}_m$, cover it. Let $M_0$ be the normalized join of $V_0$ and $V_1$ (Definition 12.18.1, part 1). Apply part 2 for the $i$-th set to $M_{i-1}$, to get $M_i \to M_{i-1}$ that keeps the preimage of $\mathrm{Reg}\, M_{i-1}$ regular and makes the center of each $\omega' \in \mathcal{N}_i$ regular. A center that is regular on $M_j$ stays regular on $M_i$ for $i > j$. So $W = M_m$ dominates $V_0$ and $V_1$, and it is regular at the center of each member of $N$. This is the conclusion of $\mathrm{Fund}_4$.

Part 1 gives part 2. Let $M_1$ be a normal projective model on which $\omega$ has a regular center, and put $\mathcal{N} = N_{M_1}$, an open set by Lemma 12.19.1, part 2. Let $M$ be a normal projective model. $\mathrm{Fund}_4$ for $(M, M_1)$ gives a normal projective $W$ that dominates $M$ and $M_1$ and is regular at the centers of all the members of $N(M, M_1) \supseteq N_M \cup \mathcal{N}$. Each point of $W$ over $\mathrm{Reg}\, M$ is the center of a member of $N_M$ (Lemma 12.19.1, part 4), so it is regular. $\square$

Theorem 12.19.11 is close to Proposition 12.18.16 and Remark 12.18.17, part 2. What it adds is the exact order of the quantifiers.

**Theorem 12.19.12 (the analogue for K2).** Assume K1, and let $(V_2, V_3)$ be an admissible pair. If $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ holds for each $\omega \in E = c_{V_2}^{-1}(B)$, then $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3)$ holds, with $B' = \emptyset$. If $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for each $\omega \in E$, then $\mathrm{K2}^{\rm meth}_{\rm W}(V_2, V_3)$ holds.

Lean: none.

Status: proved here, given K1.

*Proof.* By Lemma 12.19.1, part 3, $E$ is quasi-compact. Cover it by finitely many of the open sets $\mathcal{N}_1, \dots, \mathcal{N}_m$ of $\mathrm{LU}^{\rm iso}_{\rm loc}$, and iterate as in the proof of Theorem 12.19.11, starting from $M_0 = V_2$. Each step is an isomorphism over the regular locus of the model that it modifies, so the composite $f \colon V_2' \to V_2$ is an isomorphism over $U_2$. Let $a' \in A'$. By Lemma 12.19.1, part 4, $a'$ is the center of a valuation $\omega$, and $c_{V_2}(\omega) = f(a') \in A$. If $f(a') \in U_2$, then $a'$ is regular, because $f$ is an isomorphism there. If $f(a') \in B$, then $\omega \in E$, so $\omega$ lies in some $\mathcal{N}_i$, and its center is regular on $M_i$ and stays regular. So $A' \subseteq \mathrm{Reg}\, V_2'$. Now $V_2' = \mathrm{Bl}_I V_2$ [Har, Chapter II, Theorem 7.17], and Steps 2 and 3 of the proof of Theorem 12.19.4, part 4, finish the proof. For the W-variant, use $\mathrm{LU}^{\rm reg}_{\rm loc}$, and note that Step 2 needs only (W). $\square$

**Conjecture 12.19.13 (the uniformity lemma).**

1. (UL) For each $\omega \in \operatorname{ZR}(K/k)$ with $\mathrm{LU}^{\rm reg}(\omega)$, $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds.
2. (UL$^{\rm iso}$) For each $\omega \in \operatorname{ZR}(K/k)$ with $\mathrm{LU}^{\rm iso}(\omega)$, $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ holds.

Equivalently, (UL) says: for each $\omega$ with $\mathrm{LU}^{\rm reg}(\omega)$ there are a normal projective model $M_1$ and an open set $O \subseteq M_1$ with $c_{M_1}(\omega) \in O$, such that for each normal projective model $M$ there is a projective birational $f \colon M' \to M$, with $M'$ a normal projective model, that keeps the preimage of $\mathrm{Reg}\, M$ regular and makes regular the center of each valuation whose center on $M_1$ lies in $O$. The same holds for (UL$^{\rm iso}$).

Lean: none. Lean has `Singularity.T8KernelTwoMethod.RegularPreservingLULocal` for the conclusion of part 1, but no statement of the conjecture.

Status: open.

*Proof of the equivalence.* The second form gives the first, with $\mathcal{N} = c_{M_1}^{-1}(O)$, which is open by Lemma 12.19.1, part 1. Conversely, let $\mathcal{N}$ be an open neighbourhood of $\omega$. The basic open sets $\operatorname{ZR}(K/k[S])$, $S$ finite, form a base of the topology (Definition 12.3.1), so there is a finite $S \subseteq \mathcal{O}_\omega$ with $\omega \in \operatorname{ZR}(K/k[S]) \subseteq \mathcal{N}$. Choose a finite set $T \subseteq \mathcal{O}_\omega$ that generates $K$ over $k$: for each generator $x$ of $K$, either $x$ or $1/x$ is in $\mathcal{O}_\omega$. Let $B$ be the integral closure of $k[S \cup T]$ in $K$. It is a finitely generated normal $k$-algebra with fraction field $K$, and $B \subseteq \mathcal{O}_\omega$, because a valuation ring is integrally closed. Embed $\operatorname{Spec} B$ in an affine space, take its closure in the projective space, and normalize. This gives a normal projective model $M_1$ in which $O = \operatorname{Spec} B$ is open, because the normalization is an isomorphism over the normal $\operatorname{Spec} B$. Then $c_{M_1}(\omega) \in O$, and $c_{M_1}^{-1}(O) = \operatorname{ZR}(K/B) \subseteq \operatorname{ZR}(K/k[S]) \subseteq \mathcal{N}$. So the modifications for $\mathcal{N}$ work for $O$. $\square$

The open set $O$ need not be regular. The second form shows that (UL) is a localized $\mathrm{Fund}_4$: it is $\mathrm{Fund}_4(M, M_1)$, restricted to the valuations that are centered in a small open set $O \subseteq M_1$. This is the shape of the argument of Zariski in dimension 3. There, $\mathrm{Fund}_3$ for a model and a small regular chart comes from principalization and from the factorization of birational maps of regular 3-folds over the generic points of curves.

**Corollary 12.19.14 (what the uniformity lemma gives).**

1. $\mathrm{Fund}_4$ holds for each pair of normal projective models of $K/k$ if and only if $\mathrm{LU}^{\rm reg}(\omega)$ holds for each $\omega$ that has a regular center on some normal projective model, and (UL) holds for these $\omega$.
2. Assume K1, and let $(V_2, V_3)$ be an admissible pair. If $\mathrm{LU}^{\rm iso}(\omega)$ and (UL$^{\rm iso}$) hold for each $\omega \in E$, then $\mathrm{K2}^{\rm meth}_{\rm S}(V_2, V_3)$ holds. This is a sufficient condition only.
3. (UL) is not a formal consequence of quasi-compactness, of the finite results and of the monotonicity of the regular loci (Example 12.19.15).
4. Remark 12.18.17, part 2, is the same obstruction seen from the other side. To combine the models $W_{\omega_1}, \dots, W_{\omega_m}$ of finitely many valuations is $\mathrm{Fund}$ for $m$ models, because the open set $\mathcal{N}_M$ shrinks when $M$ changes.

Lean: none.

Status: proved here.

*Proof.* Part 1. If the right side holds, then $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for each $\omega$ with a regular center on some normal projective model, and Theorem 12.19.11 gives $\mathrm{Fund}_4$. Conversely, let $\omega$ have a regular center on a normal projective model $M_1$. $\mathrm{Fund}_4$ gives $\mathrm{LU}^{\rm reg}(\omega)$ (Proposition 12.18.16, part 1), and Theorem 12.19.11 gives $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$, so the conclusion of (UL) holds for $\omega$. Part 2 is Theorem 12.19.12. Parts 3 and 4 are Example 12.19.15 and Remark 12.18.17, part 2. $\square$

Part 1 needs $\mathrm{LU}^{\rm reg}$ and not plain local uniformization. Local uniformization of $\omega$ does not give $\mathrm{LU}^{\rm reg}(\omega)$: regular preservation is what Section 12.18 has to work for (Definition 12.18.13 and Theorem 12.18.15). Also, $\mathrm{Fund}_4$ gives local uniformization only for the valuations with a regular center on some model, which is not all of local uniformization. For the S-form, part 2 is a sufficient condition, and we do not know whether it is necessary.

**Example 12.19.15 (an abstract patching system).** This example shows that no formal argument gives (UL). Let $X = [0, 1]$. A *stage* is a finite sequence $s = (x_1, \dots, x_k)$ of points of $X$, and its *regular set* is
$$R(s) = X \cap \bigcup_{i=1}^{k} (x_i - 4^{-i}, x_i + 4^{-i}).$$
A stage $t$ *dominates* $s$ if $t$ extends $s$.

1. If $t$ dominates $s$, then $R(s) \subseteq R(t)$. This is monotone regular preservation.
2. For each stage $s$ and each $x \in X$ there is a stage $t$ that dominates $s$ with $x \in R(t)$. This is the pointwise form, the analogue of $\mathrm{LU}^{\rm reg}$.
3. Each finite subset of $X$ lies in $R(t)$ for some $t$. This is the finite form.
4. $X$ is compact, but no $R(s)$ is all of $X$. This is the failure of $\mathrm{Fund}$.

Lean: none.

Status: proved here. It is a heuristic about formal arguments only. It says nothing about whether (UL) holds for $\operatorname{ZR}(K/k)$.

*Proof.* Each $R(s)$ is open in $X$, and extending $s$ only adds intervals, which gives part 1. For part 2, append $x$ to $s$. The new interval has the radius $4^{-(k+1)} > 0$, so it contains $x$. For part 3, append the points one by one. For part 4, the total length of $R(s)$ is at most $\sum_{i \ge 1} 2 \cdot 4^{-i} = 2/3 < 1$. $\square$

The radius of the interval that a step provides shrinks with the stage. That is exactly the failure of (UL). If the radius did not depend on the stage, compactness would give a global stage (Exercise 5). The example also shows the obstruction of Remark 12.18.17, part 2, the analogue of row O10 of Remark 12.19.17. Let $t_1, \dots, t_m$ be stages that each cover a part of $X$. To combine them we must concatenate them, and concatenation moves the points of the later stages to later positions, so their radii shrink. The combined stage need not cover the union of the parts.

### The open core

**Conjecture 12.19.16 (the core form of K2).** Assume strong K1. Let $(V_2, V_3)$ be a strong admissible pair that Construction 12.7.11 produces. Then there is a projective birational $f \colon V_2' \to V_2$, with $V_2'$ a normal projective model, that is an isomorphism over $U_2$, and an open set $\tilde U_2 \subseteq \mathrm{Reg}\, V_2'$ that contains $L'$, such that
$$\overline{\Phi' \cap \tilde U_2} \cap A' \subseteq \tilde U_2,$$
where $V_3'$ is built from $f$ by K1 as in Step 2 of the proof of Theorem 12.19.4, part 4, and $\Phi'$ is the fundamental locus of $V_2' \dashrightarrow V_3'$.

Lean: none. `Singularity.T8KernelTwoMethod.KernelTwoMethodS` is universal over all projective data, not only over the strong pairs of Construction 12.7.11, so it is stronger than this conjecture.

Status: open.

What we know about it.

- Given K1, the conjecture is the S-form for the pairs of Construction 12.7.11. So it gives $\mathrm{Fund}_4$ with K1 (Theorem 12.19.4, part 1), and then Target T8.
- The trivial pair does not prove it when $\Phi \cap U_2 \ne \emptyset$ (Theorem 12.19.4, part 5), and this happens in Construction 3.24.19. We do not know whether it follows from $\mathrm{Fund}_4$ alone. It follows from $\mathrm{Fund}_4$, (LU$_p$) and K6, given the projective form of $\mathrm{Res}_4^{\rm iso}$ (Remark 12.19.18).
- It says how to patch: change $V_2$ only over its singular locus, and principalize again on the side of $V_3$.
- Known instances: toric $V_2$ (Proposition 12.19.6; for Construction 3.24.19 this is Remark 3.67.12, part 3), and the finite forms of Theorem 12.19.7.
- Sufficient conditions, given K1: (i) a projective modification of $V_2$ that is an isomorphism over $U_2$ and regular over $A$ (Theorem 12.19.4, part 4), and (ii) pointwise $\mathrm{LU}^{\rm iso}$ and (UL$^{\rm iso}$) on $E$ (Theorem 12.19.12).
- The open parts are (a) pointwise $\mathrm{LU}^{\rm iso}$ for the valuations in $E$ that are not of the types of Theorem 12.19.7, and (b) the uniformity (UL$^{\rm iso}$). Part (b) is open even for divisorial $\omega$. Each neighbourhood of $\omega$ contains $\operatorname{ZR}(K/B)$ for an affine chart $\operatorname{Spec} B$, and so valuations centered at every point of $\operatorname{Spec} B$ (Exercise 3). So $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ is a local resolution statement, not a statement about $\omega$ alone.

Two open remarks go with the conjecture. First, a refinement that we expect but have not proved: in (ii) it should suffice to take the $\omega \in E$ with $c_{V_2}(\omega) \in \overline{\Phi \cap U_2}$, written $E_\Phi$, because (A$^{\rm w}$) looks only at $\overline{\Phi' \cap \tilde U_2}$. The proof would need control of $\Phi'$ over $U_2$ under the principalization on the side of $V_3$, and we do not have it. Second, the first test outside the toric case would be a form of Construction 3.24.19 with a non-toric $V_2$ whose set $B$ meets $\overline{S_{13}}$. Remark 3.70.7, part 1, lists 72 and 426 candidate cones, but no such model has been built, and Section 3.70 does not decide the S-form there.

### Forms that are too optimistic

**Remark 12.19.17 (the forms O1 to O11).** The table lists the forms of K2, and of the patching step, that one might try first. The tags are those of the results sections: [P] proved here, [O] open.

| Row | Form | Verdict | Where |
|---|---|---|---|
| O1 | K2 as the existence of some $(V_2, V_3)$ with (A$^{\rm w}$), the Lean `Singularity.T8KernelsQP.KernelTwoProjective` | collapses to $\mathrm{Fund}_4$, given Step 5 | Remark 12.1.16, `Singularity.T8KernelsQP.kernelTwoProjective_iff` |
| O2 | the W-form, universal over pairs, with the control (W) only | collapses: $\mathrm{Fund}_4$ gives it [P] | Proposition 12.19.5 |
| O3 | repairs along curves, each step an isomorphism off a set of dimension at most 1 | for strong pairs of Construction 3.24.19, never a morphism over $\eta_\Gamma$; whether such a repair can reach (A$^{\rm w}$) is not decided [O] | Corollary 3.70.6, part 3 |
| O4 | $f$ an isomorphism off $\Gamma$ (Conjecture 3.24.25, strong reading), with $V_3'$ strong over $U_1$ | false | Corollary 3.70.6, part 2 |
| O5 | $f$ an isomorphism near $z \in B$, in the strong case | false: (A$^{\rm w}$) fails | Theorem 3.70.5, part 2 |
| O6 | an S-repair with $V_2' \dashrightarrow V_3'$ a morphism over $\eta_\Gamma$ | false for every S-repair of a strong pair of Construction 3.24.19 [P] | the proof below |
| O7 | localized gluing: $f$ an isomorphism near a specialization of a singular center | false | Lemma 12.18.11, Example 12.18.12 |
| O8 | pointwise $\mathrm{LU}^{\rm reg}$ and the quasi-compactness of $N$ give $\mathrm{Fund}_4$ by a formal argument | false as a formal implication [P] | Example 12.19.15 |
| O9 | the obstruction is that $N$ is not quasi-compact | false: $N$ is quasi-compact [P] | Lemma 12.19.1 |
| O10 | the models $W_{\omega_1}, \dots, W_{\omega_m}$ of the finite results combine | not false, but it is $\mathrm{Fund}$ for $m$ models | Remark 12.18.17, part 2 |
| O11 | the S-form and the Loc-form | open [O]; not refuted by Section 3.70; true for toric $V_2$ given K1; follows from $\mathrm{Fund}_4$ given (LU$_p$), K6 and the projective form of $\mathrm{Res}_4^{\rm iso}$ | Theorem 12.19.4, Proposition 12.19.6, Remark 12.19.18 |

Status: proved here for the rows marked [P]; the other rows that say false are known from the sections cited, and the rows marked [O] are open.

*Proof of row O6.* It needs only the original pair $(V_2, V_3)$ to be strong, and it covers every S-repair, strong or not. Let $(V_2, V_3)$ be a strong pair of Construction 3.24.19 with $V_2 = V_0$. By Corollary 3.70.6, part 1, $\Gamma \subseteq S_{13} \subseteq \Phi$, so $\eta_\Gamma \in \Phi$. The point $\eta_\Gamma$ is a generization of $p_2 \in \Gamma \cap L \subseteq U_2$, and $U_2$ is open, so $\eta_\Gamma \in U_2$. The same holds for $\xi$. Let $(V_2', V_3')$ be an S-repair. Then $f$ is an isomorphism near the point $\eta'$ over $\eta_\Gamma$, and by Theorem 12.19.4, part 5, $\eta' \in \Phi'$. So $V_2' \dashrightarrow V_3'$ is not a morphism over $\eta_\Gamma$. In the same way the point $\xi'$ over $\xi$ lies in $\Phi'$, and so does its closure $\Xi$, because $\Phi'$ is closed. The image $f(\Xi)$ is closed and irreducible and contains $\xi$, so it is $S_{13}$, which contains $p_2$. So $\Xi$ meets $f^{-1}(L) = L'$. Now assume that $(V_2', V_3')$ satisfies (A$^{\rm w}$) with an open set $\tilde U_2 \supseteq L'$. Then $\Xi \cap \tilde U_2$ is a nonempty open subset of the irreducible set $\Xi$, and it lies in $\Phi'$, so $\Xi \subseteq \overline{\Phi' \cap \tilde U_2}$. Hence $\Xi \cap A' \subseteq \tilde U_2 \subseteq \mathrm{Reg}\, V_2'$. So an S-repair must leave $\Xi$ in $\Phi'$, and it can win only by making $\Xi \cap A'$ regular, as the worked example does. $\square$

The proof does not need Lemma 3.70.4 for the repair. So Remark 3.70.7, part 3, which says that the case of pairs that are not strong is open, is no obstacle here: only $(V_2, V_3)$ needs to be strong.

### The S-form and the kernel K6

**Remark 12.19.18 (the S-form and K6).** Let $p$ be a prime, and let $k$ run over the algebraically closed fields of characteristic $p$.

1. K1 and $\mathrm{Res}_4^{\rm iso, pr}(k)$ give the S-form (Theorem 12.19.4, part 4). The S-form and K1 give $\mathrm{Fund}_4(k)$ (Theorem 12.19.4, part 1).
2. Conversely, assume $\mathrm{Fund}_4(k)$ and (LU$_p$) for each such $k$. Then (LU$_p$) gives $\mathrm{LU}_4^-(k)$, and Theorem 12.7.2 gives $\mathrm{Res}_4^{\rm pr}(k)$, so $\mathrm{RM}_4(k)$. K6 at $p$ (Definition 12.17.1, part 2) then gives $\mathrm{Res}_4^{\rm iso}(k)$, with proper resolutions. If these resolutions can be chosen projective, then $\mathrm{Res}_4^{\rm iso, pr}(k)$ holds, and with K1 part 1 gives the S-form.
3. So the S-form is a new input only as long as K6, with projective resolutions, is open. As a route to Target T8 it does not compete with K6 as a statement: given (LU$_p$), K1, K6 and projectivity, the S-form, $\mathrm{Fund}_4$ and $\mathrm{Res}_4^{\rm iso, pr}$ all hold together.
4. The hypothesis of Theorem 12.19.4, part 4, asks for less than $\mathrm{Res}_4^{\rm iso, pr}$: only a projective modification of $V_2$ that is an isomorphism over $U_2$ and regular over $A$. The 4-fold $A = \alpha^{-1}(U_1)$ has a projective birational morphism to the regular $U_1$, which is the setting of $\mathrm{K6}^{\rm reg}$ (Definition 12.17.1, part 4). We do not know a proof of the S-form from $\mathrm{K6}^{\rm reg}$, because $\mathrm{K6}^{\rm reg}$ gives proper resolutions and does not ask that they extend over $V_2$.

Lean: none. The Lean form of K6 is `Singularity.T8KernelSix.KernelSix`, and no Lean statement relates it to `Singularity.T8KernelTwoMethod.KernelTwoMethodS`.

Status: proved here, given Theorem 12.7.2 and Definition 12.17.1.

### Relation to the rest of the handbook

1. Conjecture 12.1.10 and its Lean form are statements of existence, and Remark 12.1.16 shows that the Lean form is $\mathrm{Fund}_4$ given Step 5. Definition 12.19.3 and Conjecture 12.19.16 give a form of K2 that is not proved by the trivial pair.
2. Problem 3.67.16 is the strong B-form for strong pairs, up to normalization. Theorem 12.19.4, part 4, shows that the S-form follows from K1 and $\mathrm{Res}_4^{\rm iso}$ in its projective form, and that it gives $\mathrm{Fund}_4$ with K1. Remark 3.67.12, part 3, is Proposition 12.19.6 for Construction 3.24.19.
3. Section 3.70 refutes the forms O3 to O6 of Remark 12.19.17 in their strong readings, but not the S-form. The worked example shows how the toric S-repair meets the conditions of Corollary 3.70.6, part 4.
4. Section 12.18 proves the finite results that Theorems 12.19.7 and 12.19.8 turn into finite method forms. Remark 12.19.9 explains why they are a test and not a step. Lemma 12.19.1 and Conjecture 12.19.13 make Remark 12.18.17, part 2, precise: $N$ is quasi-compact, and the obstruction is uniformity.
5. Section 12.17 states K6. Remark 12.19.18 shows that the S-form is new only as long as K6 with projective resolutions is open.
6. Lemma 12.19.1, part 1, extends Lemma 12.3.5 from a model to its open sets.

### Lean

The Lean file `Singularity/Valuation/T8KernelTwoMethod.lean` (namespace `Singularity.T8KernelTwoMethod`, tamnd/singularity-lean#1015) states the method forms and proves the parts of this section that are formal consequences of the statements of `Singularity/Valuation/T8KernelsQP.lean`. It defines `IsIsoAtCenter` (the control (S), valuation by valuation), `CutkoskyDataExistsProjective` (the existence of data as in Construction 12.7.11), `KernelTwoMethodS` (the S-form, with the clause (Loc3) on $V_3$), `KernelTwoMethodW` (the W-form) and `RegularPreservingLULocal` ($\mathrm{LU}^{\rm reg}_{\rm loc}$). It proves `kernelTwoProjective_of_kernelTwoMethodS` and `fundamentalPairProjective_of_kernelTwoMethodS` (Theorem 12.19.4, part 1, for the S-form), `cutkoskyDataExistsProjective_of_fundamentalPairProjective`, `kernelTwoMethodW_of_fundamentalPairProjective` and `kernelTwoMethodW_iff` (Theorem 12.19.4, part 2, and Proposition 12.19.5), and `regularPreservingLULocal_of_fundamentalPairProjective` (one direction of Theorem 12.19.11). `KernelTwoMethodS` is open in Lean, as in the handbook.

These statements have no Lean counterpart: Lemma 12.19.1 (Lean has only the related compactness and openness facts named in its Lean line), the controls other than (S), the B-form, the Loc-form and the finite forms, Theorem 12.19.4, parts 3, 4 and 5, Proposition 12.19.6, Theorems 12.19.7, 12.19.8 and 12.19.12, the converse direction of Theorem 12.19.11, $\mathrm{LU}^{\rm iso}_{\rm loc}$, Conjectures 12.19.13 and 12.19.16, Corollary 12.19.14, Example 12.19.15 and Remarks 12.19.9, 12.19.17 and 12.19.18. The statement that the trivial pair is not a witness for the S-form is a remark about Construction 3.24.19, which is not in Lean, so the Lean file keeps it in a docstring and does not state it as a theorem.

### Exercises

1. Show that (S) gives (Loc), that (Loc) gives (W), and that (B) gives (W). Hint: for (B), the blowup of a regular scheme along a regular closed subscheme is regular [Liu, Theorem 8.1.19], and normalization is an isomorphism over a normal open set. Use induction on the number of blowups.
2. Let $f \colon V_2' \to V_2$ and $g \colon V_3' \to V_3$ be projective birational, with $V_2'$ and $V_3'$ normal projective models, and assume (W) and (W3). Show that $(V_2', V_3')$ has properties 1, 2 and 3 of Definition 3.67.1. Hint: Lemma 3.67.2 gives $L' = f^{-1}(L)$, and $L \subseteq U_2$.
3. Let $\omega$ be a valuation of $K/k$ and $\mathcal{N}$ an open neighbourhood of $\omega$ in $\operatorname{ZR}(K/k)$. Show that there is an affine model $\operatorname{Spec} B$ such that each point of $\operatorname{Spec} B$ is the center of a member of $\mathcal{N}$. Conclude that a finite set of valuations is never open in $\operatorname{ZR}(K/k)$. Hint: use the proof of the equivalence in Conjecture 12.19.13 and Lemma 12.19.1, part 4. Distinct points are centers of distinct valuations.
4. In the worked example, check that $\det D' = -2$, that $w \notin \mathbb{Z} g_2 + \mathbb{Z} r'$, and that $\langle w, g_1, g_2, g_3 \rangle$ and $\langle w, g_1, g_3, r' \rangle$ have determinant $\pm 1$. Then check that $w = v_5 + 2(e_x + e_y + e_z)$. Hint: $r' - 2w = -g_2$, and the $3 \times 3$ minor of $(g_1, g_2, g_3)$ in the last three coordinates is $\det \begin{pmatrix} 0 & 1 & 3 \\ 1 & 1 & 1 \\ 2 & 1 & 0 \end{pmatrix} = -1$.
5. In Example 12.19.15, replace the radius $4^{-i}$ by a constant $\rho > 0$. Show that some stage $s$ has $R(s) = X$. Hint: take the points $j\rho$ for $0 \le j \le 1/\rho$.
6. Let $\nu$ be an Abhyankar valuation of rank 2 with coarsening $\eta$, and let $M$ be a normal projective model on which the center of $\eta$ has height 1. Show that the center of $\eta$ has height 1 on each normal projective model that dominates $M$. Hint: [Mat, Theorem 11.2], and a valuation ring is maximal for domination among the local rings of $K$.
7. Let $(W, W)$ be a repair of $(V_2, V_3)$ such that $W \to V_2$ is an isomorphism over $U_2$. Show directly that $\Phi \cap U_2 = \emptyset$. Hint: over $U_2$ the map $V_2 \dashrightarrow V_3$ is the inverse of $W \to V_2$ followed by $W \to V_3$.
8. In Proposition 12.19.6, part 2, show that $\beta^{-1}(U_1)$ is a union of orbits and that an invariant ideal on an affine toric variety is generated by monomials. Hint: Proposition 12.17.31, part 1, and the grading of the coordinate ring by the characters of $T$.

### What this section does not prove

- It does not prove the S-form, the Loc-form or Conjecture 12.19.16. It proves them only for toric $V_2$ (Proposition 12.19.6), and their finite forms only for the valuations listed after Theorem 12.19.7.
- It does not prove (UL) or (UL$^{\rm iso}$) (Conjecture 12.19.13), and it does not prove the refinement to $E_\Phi$.
- It does not prove that the S-form fails to follow from $\mathrm{Fund}_4$. Theorem 12.19.4, part 5, says only that the trivial pair is not a witness, and Remark 12.19.18 shows that the S-form follows from $\mathrm{Fund}_4$ given (LU$_p$), K6 and projective resolutions.
- It does not build a non-toric test case of Construction 3.24.19.
- Example 12.19.15 is a heuristic about formal arguments. It does not show that (UL) fails for $\operatorname{ZR}(K/k)$.
- It does not check that the centers of [Gow05] lie in the locus where the ideal is not invertible, so it does not prove the strong form of Proposition 12.19.6, part 2.
- It does not prove K1, K6, $\mathrm{Res}_4^{\rm iso}$ or its projective form in characteristic $p$.
- It does not prove the cited results: Zariski's Main Theorem in the form of [Har, Chapter III, Corollary 11.4], the facts on blowups of [Har], [Liu, Theorem 8.1.19], [Mat, Theorem 11.2], the toric facts of [CLS], [KKMS] and [Ful93], and the results of Sections 3.70, 12.17 and 12.18 that we quote.

### Status

- Lemma 12.19.1, Theorem 12.19.4, Propositions 12.19.5 and 12.19.6, Theorems 12.19.7, 12.19.8, 12.19.11 and 12.19.12, Corollary 12.19.14, Example 12.19.15, the equivalence in Conjecture 12.19.13, the proof of row O6 of Remark 12.19.17, and Remarks 12.19.9 and 12.19.18 are proved here. Theorems 12.19.7, 12.19.8 and 12.19.12 and parts 1 and 4 of Theorem 12.19.4 assume K1. Proposition 12.19.6, part 2, uses no conjecture. Definitions 12.19.2, 12.19.3 and 12.19.10 are definitions. Conjectures 12.19.13 and 12.19.16 are open.
- The section comes from the research note on K2 in method form of this project, and from its referee report. One referee has checked the proofs. No outside expert has read them yet. In the note, Lemma 3.1 was a cross-reference and is Lemma 12.19.1 here, Definitions 3.2 and 3.3 are Definitions 12.19.2 and 12.19.3, Theorem 3.4 is Theorem 12.19.4, Proposition 3.5 is Proposition 12.19.5, Proposition 3.6 is Proposition 12.19.6, Theorems 3.7 and 3.8 are Theorems 12.19.7 and 12.19.8, Remark 3.9 is Remark 12.19.9, Definition 3.10 is Definition 12.19.10, Theorems 3.11 and 3.12 are Theorems 12.19.11 and 12.19.12, the uniformity lemma is Conjecture 12.19.13, Corollary 3.13 is Corollary 12.19.14, Example 3.14 is Example 12.19.15, the core form of Section 4.2 is Conjecture 12.19.16, and the table of Section 3.5 is Remark 12.19.17. Remark 12.19.18 is new.
- We made these corrections to the note, after its referee report. Theorem 12.19.4, part 1, cites the proof of Theorem 12.7.13 and Proposition 3.67.3, part 1, because a repair need not come from Construction 12.7.11. Part 3 has the step with Zariski's Main Theorem. Part 4 uses the isomorphism clause of K1 for (Loc3), it asks for a projective resolution, and it no longer says that the S-form lies strictly between a resolution and $\mathrm{Fund}_4$. Part 5 says "strong pair" and holds for every S-repair. Proposition 12.19.6 cites Proposition 12.17.31 and states the equivariance that part 2 needs. The list of instances of Theorem 12.19.7 drops Theorem 12.18.66, and it explains why Theorem 12.18.61 is stable. Theorem 12.19.8 cites Theorem 12.18.106 in place of an older note. Corollary 12.19.14, part 1, has $\mathrm{LU}^{\rm reg}$ in place of local uniformization, and part 2 has the pointwise hypothesis and says that it is only sufficient. The rows O3, O4, O5, O6 and O11 of Remark 12.19.17 have the fixes of the report, and row O6 has a new proof.
- The research note on $\mathrm{Fund}_4$ for two and for finitely many valuations of this project said in three places that $N$ is not quasi-compact. Lemma 12.19.1 corrects this, and the note now says that the obstruction is uniformity. The handbook never made the claim.
- In Lean, the statements listed in the subsection Lean are in tamnd/singularity-lean#1015.

### Notes and references

- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Proposition 7.14 (the universal property of the blowup) and Theorem 7.17 (a projective birational morphism is a blowup), in Theorems 12.19.4, 12.19.7 and 12.19.12; Chapter III, Corollary 11.4 (Zariski's Main Theorem, connected fibers), in Theorem 12.19.4, part 3.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Theorem 8.1.19, the blowup of a regular scheme along a regular closed subscheme is regular, in Definition 12.19.2 and Exercise 1.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 11.2 (a normal noetherian local domain of dimension 1 is a discrete valuation ring), for the stability of the condition of Theorem 12.18.61.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II (1960). Used: Chapter VI, for the Zariski-Riemann space and the existence of valuations that dominate a local ring, through Section 12.3.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Sections 2.1 and 3.1, for the orbits and the affine charts in Proposition 12.19.6 and the worked example.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties (2011). Used: Theorem 11.1.9, regular refinements by star subdivisions that keep the regular cones, with a projective morphism, in Proposition 12.19.6.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I (1973). Used: Chapter I, Section 2, for projective toric morphisms over each field and their description as normalized blowups of invariant ideals, in Proposition 12.19.6.
- [Gow05] R. Goward, A simple algorithm for principalization of monomial ideals, Trans. Amer. Math. Soc. 357 (2005), 4805 to 4812. Used: for the strong form of Proposition 12.19.6, part 2, with the caveat stated there.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Not opened. Used: in the literature subsection, through the account of Section 12.6.
- [Abh66] S. S. Abhyankar, Resolution of Singularities of Embedded Algebraic Surfaces (1966). Not opened. Used: in the literature subsection.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59 to 127, arXiv:math/0606530. Used: Section 3, Step 4, quoted in the literature subsection; Sections 15 and 16 through the citations of Section 12.7. Remark 12.17.14 audits Section 17.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Used: Section 1.2(ii), the remark that the reduction of global resolution to local uniformization is not known in higher dimensions.
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013). Not opened. Used: in the literature subsection, for the axioms of the patching in dimension 3.
- [CM17] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, arXiv:1711.02726. Used: a sentence of the introduction, which we have not checked against the text.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Not re-read. Used: in the literature subsection.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Not re-read. Used: in the literature subsection.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020, arXiv:0905.2191. Used: through Hypotheses 12.18.70 and 12.18.86, in the conditional instances of Theorem 12.19.8.
