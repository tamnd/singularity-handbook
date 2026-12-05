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

### What the uniformity lemma is equivalent to

Conjecture 12.19.13 is stated for one valuation at a time, but it is not a statement about one valuation. Each open neighbourhood $\mathcal{N}$ of $\omega$ contains the trivial valuation, and it contains all the valuations that are centered in a nonempty open set of a model (Exercise 3). So $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ asks for a resolution over a nonempty open set of a model, uniformly in the model $M$ that we modify. This subsection makes this exact. We collect the valuations with $\mathrm{LU}^{\rm reg}_{\rm loc}$ into one open set, the good set $\mathcal{G}(K)$ (Definition 12.19.19 and Lemma 12.19.20). The good set is empty or contains the trivial valuation (Proposition 12.19.21). For $K = k(x_1, \dots, x_4)$ with $k$ infinite it is empty or all of $\operatorname{ZR}(K/k)$, and it is all of $\operatorname{ZR}(K/k)$ exactly when each normal projective model of $K$ has a resolution (Theorem 12.19.22). The closed points of $\operatorname{ZR}(K/k)$ are the smallest class to which a topological reduction can go (Propositions 12.19.24 and 12.19.25). Then we transfer a resolution from a rational subfield (Lemma 12.19.26 and Proposition 12.19.27), we say what the patching property on an open set of a model gives (Proposition 12.19.28), we compare with the proofs in dimension 3 (Remark 12.19.29), and we list the open problems (Problem 12.19.31).

Conventions for this subsection. Here $k$ is any field and $K/k$ is a function field, unless we say otherwise. Definitions 12.2.1 and 12.3.1, Lemma 12.19.1, the definitions of $N_M$, $\mathrm{LU}^{\rm reg}$ (Definition 12.18.13), $\mathrm{LU}^{\rm iso}$ (Definition 12.18.34) and Definition 12.19.10, and the proof of the equivalence in Conjecture 12.19.13 do not use that $k$ is algebraically closed or that $K$ has transcendence degree 4. So we use them in this generality. When we quote a result of Section 12.18, we assume the hypotheses of that section on $k$. We write $\omega_0$ for the trivial valuation, with $\mathcal{O}_{\omega_0} = K$.

**Definition 12.19.19 (the patching property and the good set).** Let $\mathcal{U} \subseteq \operatorname{ZR}(K/k)$.

1. $P(\mathcal{U})$ holds if for each normal projective model $M$ there are a normal projective model $W$ and a birational morphism $f \colon W \to M$ with $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$ and $\mathcal{U} \subseteq N_W$. $P^{\rm iso}(\mathcal{U})$ is the same, with "$f$ is an isomorphism over $\mathrm{Reg}\, M$" in place of "$f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$".
2. The *good set* $\mathcal{G}(K)$ is the union of the open sets $\mathcal{N} \subseteq \operatorname{ZR}(K/k)$ with $P(\mathcal{N})$. The set $\mathcal{G}^{\rm iso}(K)$ is the union of the open sets $\mathcal{N}$ with $P^{\rm iso}(\mathcal{N})$.
3. $\mathrm{GP}(K)$ (generic patching) is the statement: there are a normal projective model $M_1$ and a nonempty open set $O \subseteq \mathrm{Reg}\, M_1$ with $P(c_{M_1}^{-1}(O))$. $\mathrm{GP}^{\rm iso}(K)$ is the same statement with $P^{\rm iso}$.
4. $\mathrm{Res}^{\rm w}(K)$ is the statement: for each normal projective model $M$ there is a birational morphism $W \to M$ from a regular projective model $W$. $\mathrm{Res}^{\rm iso}(K)$ is the same statement, with $W \to M$ an isomorphism over $\mathrm{Reg}\, M$.

Lean: the Lean statements are in progress. On `main`, $P(\{\omega\})$ is `Singularity.T8FiniteFundamental.RegularPreservingLU`. The good set, $\mathrm{GP}(K)$ and $\mathrm{Res}^{\rm w}(K)$ have no Lean counterpart yet.

Status: definition.

A morphism between projective $k$-schemes is projective, so $f$ is projective. By Definition 12.18.13, $\mathrm{LU}^{\rm reg}(\omega)$ is $P(\{\omega\})$, and by Definition 12.19.10, $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ says that $P(\mathcal{N})$ holds for an open set $\mathcal{N} \ni \omega$. In the same way $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ says that $P^{\rm iso}(\mathcal{N})$ holds for an open set $\mathcal{N} \ni \omega$. If $\omega$ has $\mathrm{LU}^{\rm iso}$, then $P^{\rm iso}(\{\omega\})$ holds: if the center of $\omega$ on $M$ is regular, take $W = M$, and if it is singular, then $Z_M(\omega) \subseteq \mathrm{Sing}\, M$. The statement $\mathrm{Res}^{\rm w}(K)$ is equivalent to this one: each projective variety $X$ with function field $K$ has a projective birational morphism from a regular projective variety. For one direction apply $\mathrm{Res}^{\rm w}(K)$ to the normalization of $X$, which is finite over $X$. The other direction is the case of a normal $X$. We make no claim here about proper varieties that are not projective.

**Lemma 12.19.20 (closure properties).** Let $\mathcal{U}$, $\mathcal{U}'$, $\mathcal{U}_1$ and $\mathcal{U}_2$ be subsets of $\operatorname{ZR}(K/k)$.

1. If $\mathcal{U}' \subseteq \mathcal{U}$ and $P(\mathcal{U})$ holds, then $P(\mathcal{U}')$ holds.
2. If $P(\mathcal{U}_1)$ and $P(\mathcal{U}_2)$ hold, then $P(\mathcal{U}_1 \cup \mathcal{U}_2)$ holds.
3. $P(\emptyset)$ holds. If $Q \subseteq \mathcal{G}(K)$ is quasi-compact, then $P(Q)$ holds.
4. $\mathcal{G}(K)$ is open. A valuation $\omega$ is in $\mathcal{G}(K)$ if and only if $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds. Each $\omega \in \mathcal{G}(K)$ has $\mathrm{LU}^{\rm reg}$. So (UL) holds for $K$ if and only if $\mathcal{G}(K)$ is the set of the valuations with $\mathrm{LU}^{\rm reg}$.
5. These are equivalent: $\mathcal{G}(K) = \operatorname{ZR}(K/k)$; $P(\operatorname{ZR}(K/k))$; $\mathrm{Res}^{\rm w}(K)$.
6. (Regular chart.) Let $M_1$ be a normal projective model and $O \subseteq M_1$ an open set with $P(c_{M_1}^{-1}(O))$. Then there are a normal projective model $W_1$ and an open set $O_1 \subseteq \mathrm{Reg}\, W_1$ with $c_{W_1}^{-1}(O_1) = c_{M_1}^{-1}(O)$, so $P(c_{W_1}^{-1}(O_1))$ holds. If $O$ is nonempty, then $O_1$ is nonempty.

Each part also holds for $P^{\rm iso}$, $\mathcal{G}^{\rm iso}(K)$, $\mathrm{LU}^{\rm iso}_{\rm loc}$ and $\mathrm{Res}^{\rm iso}(K)$. In part 4 the iso form reads: each $\omega \in \mathcal{G}^{\rm iso}(K)$ has $P^{\rm iso}(\{\omega\})$, and (UL$^{\rm iso}$) holds for $K$ if and only if $\mathcal{G}^{\rm iso}(K)$ contains each valuation with $\mathrm{LU}^{\rm iso}$.

Lean: the Lean statements are in progress. Part 2 for finitely many valuations is the induction in `Singularity.T8FiniteFundamental.simultaneous_of_regularPreservingLU`. The quasi-compactness that part 5 uses is the instance `Singularity.ZariskiRiemann.compactSpace`.

Status: proved here.

*Proof.* Part 1. The model $W$ for $\mathcal{U}$ also works for $\mathcal{U}'$.

Part 2. Let $M$ be a normal projective model. $P(\mathcal{U}_1)$ gives $f_1 \colon W_1 \to M$. $P(\mathcal{U}_2)$, applied to $W_1$, gives $f_2 \colon W_2 \to W_1$. Put $f = f_1 \circ f_2$. Then
$$f^{-1}(\mathrm{Reg}\, M) = f_2^{-1}(f_1^{-1}(\mathrm{Reg}\, M)) \subseteq f_2^{-1}(\mathrm{Reg}\, W_1) \subseteq \mathrm{Reg}\, W_2.$$
Let $v \in \mathcal{U}_1$. Its center on $W_1$ is regular, and $f_2(c_{W_2}(v)) = c_{W_1}(v)$ (Proposition 12.2.13). So $c_{W_2}(v) \in f_2^{-1}(\mathrm{Reg}\, W_1) \subseteq \mathrm{Reg}\, W_2$. Each $v \in \mathcal{U}_2$ has a regular center on $W_2$ by the choice of $f_2$. For $P^{\rm iso}$: $f_1$ is an isomorphism over $\mathrm{Reg}\, M$, so $f_1^{-1}(\mathrm{Reg}\, M) \cong \mathrm{Reg}\, M$ is regular and lies in $\mathrm{Reg}\, W_1$. The morphism $f_2$ is an isomorphism over $\mathrm{Reg}\, W_1$, so over $f_1^{-1}(\mathrm{Reg}\, M)$. So $f$ is an isomorphism over $\mathrm{Reg}\, M$.

Part 3. For $P(\emptyset)$ take $W = M$. Each $\omega \in Q$ lies in an open set $\mathcal{N}_\omega$ with $P(\mathcal{N}_\omega)$. Finitely many of these sets cover $Q$. Part 2 and induction give $P$ for their union, and part 1 gives $P(Q)$.

Part 4. $\mathcal{G}(K)$ is a union of open sets, so it is open. A valuation $\omega$ is in $\mathcal{G}(K)$ if and only if it lies in an open set $\mathcal{N}$ with $P(\mathcal{N})$, and this is $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$. Then $P(\{\omega\})$ holds by part 1, and this is $\mathrm{LU}^{\rm reg}(\omega)$. So $\mathcal{G}(K)$ is contained in the set of the valuations with $\mathrm{LU}^{\rm reg}$, and (UL) says that it contains this set.

Part 5. Assume $\mathcal{G}(K) = \operatorname{ZR}(K/k)$. The space $\operatorname{ZR}(K/k)$ is quasi-compact (Theorem 12.3.2), so part 3 gives $P(\operatorname{ZR}(K/k))$. Conversely, $\operatorname{ZR}(K/k)$ is open, so $P(\operatorname{ZR}(K/k))$ gives $\mathcal{G}(K) = \operatorname{ZR}(K/k)$. Assume $P(\operatorname{ZR}(K/k))$, and let $M$ be a normal projective model, with $W \to M$ as in $P$. Each point of $W$ is the center of a valuation (Lemma 12.19.1, part 4), and the center of each valuation on $W$ is regular. So $W$ is regular, and $\mathrm{Res}^{\rm w}(K)$ holds. Conversely, let $W \to M$ be as in $\mathrm{Res}^{\rm w}(K)$. Then $f^{-1}(\mathrm{Reg}\, M) \subseteq W = \mathrm{Reg}\, W$. Each valuation of $K/k$ has a center on the projective $W$ (Proposition 12.2.8), and this center is regular. So $\operatorname{ZR}(K/k) \subseteq N_W$.

Part 6. Apply $P(c_{M_1}^{-1}(O))$ to $M = M_1$. This gives $f \colon W_1 \to M_1$. Put $O_1 = f^{-1}(O)$. Each valuation has a center on $W_1$ and on $M_1$ (Proposition 12.2.8), and $f(c_{W_1}(v)) = c_{M_1}(v)$ (Proposition 12.2.13). So $v$ is centered in $O_1$ on $W_1$ if and only if it is centered in $O$ on $M_1$, and $c_{W_1}^{-1}(O_1) = c_{M_1}^{-1}(O)$. Each $y \in O_1$ is the center of a valuation $v$ (Lemma 12.19.1, part 4). This $v$ is in $c_{M_1}^{-1}(O) \subseteq N_{W_1}$, so $y$ is regular. The morphism $f$ is proper and birational, so it is surjective, and $O_1 \ne \emptyset$ if $O \ne \emptyset$.

The iso forms have the same proofs, with the iso form of part 2. $\square$

So in (UL) we may always take the open set $O$ of the second form inside the regular locus of $M_1$. By Theorem 12.19.11, $\mathrm{Fund}_4$ holds for all pairs of normal projective models of $K$ if and only if $\mathcal{G}(K)$ contains each valuation with a regular center on some normal projective model. Here the clause on the regular locus in $P$ costs nothing: each point of the model $W$ of $\mathrm{Fund}_4$ over $\mathrm{Reg}\, V_0$ is the center of a valuation with a regular center on $V_0$ (Lemma 12.19.1, part 4), so it is regular.

**Proposition 12.19.21 (generization and the trivial valuation).**

1. The closure of $\{v\}$ in $\operatorname{ZR}(K/k)$ is $\{w : \mathcal{O}_w \subseteq \mathcal{O}_v\}$.
2. Each open set $\mathcal{N} \subseteq \operatorname{ZR}(K/k)$ is stable under generization: if $w \in \mathcal{N}$ and $\mathcal{O}_w \subseteq \mathcal{O}_v$, then $v \in \mathcal{N}$. Each nonempty open set contains $\omega_0$.
3. $\mathcal{G}(K)$ is stable under generization, and $\mathcal{G}(K) \ne \emptyset$ if and only if $\omega_0 \in \mathcal{G}(K)$.
4. $\mathrm{LU}^{\rm reg}(\omega_0)$ and $\mathrm{LU}^{\rm iso}(\omega_0)$ hold. So (UL) for $\omega_0$ says the same as $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega_0)$, and it is not empty of content.
5. If $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for one $\omega$, then $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega_0)$ holds. Also, $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega_0)$ holds if and only if $\mathrm{GP}(K)$ holds.

Parts 3 and 5 also hold for the iso forms.

Lean: part 1 is `Singularity.ZariskiRiemann.mem_closure_singleton_iff` and `Singularity.ZariskiRiemann.closure_singleton`, and $\omega_0$ is `Singularity.ZariskiRiemann.top`. The Lean statements of the other parts are in progress.

Status: proved here.

*Proof.* Part 1. The basic open sets are $\operatorname{ZR}(K/k[S]) = \{v : S \subseteq \mathcal{O}_v\}$ for finite sets $S \subseteq K$ (Definition 12.3.1). Let $\mathcal{O}_w \subseteq \mathcal{O}_v$. If a basic open set contains $w$, then $S \subseteq \mathcal{O}_w \subseteq \mathcal{O}_v$, so it contains $v$. So $w$ is in the closure of $\{v\}$. Conversely, let $s \in \mathcal{O}_w$ with $s \notin \mathcal{O}_v$. Then $\operatorname{ZR}(K/k[s])$ is an open set that contains $w$ and not $v$, so $w$ is not in the closure of $\{v\}$. This is also Volume 3, Proposition 1.5.5.

Part 2. Let $w \in \mathcal{N}$ and $\mathcal{O}_w \subseteq \mathcal{O}_v$. By part 1, $w$ is in the closure of $\{v\}$, so each open set that contains $w$ contains $v$. Each valuation ring of $K/k$ lies in $K = \mathcal{O}_{\omega_0}$, so a nonempty open set contains $\omega_0$. This is Exercises 1 and 6 of Section 12.3.

Part 3. $\mathcal{G}(K)$ is open (Lemma 12.19.20, part 4), so part 2 applies.

Part 4. On each model $M$ the ring $K = \mathcal{O}_{\omega_0}$ dominates the local ring $K$ of the generic point, so the center of $\omega_0$ is the generic point. Its local ring is a field, so it is regular, and $W = M$ works in Definitions 12.18.13 and 12.18.34. So the hypothesis of (UL) for $\omega_0$ is true, and (UL) for $\omega_0$ is its conclusion $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega_0)$.

Part 5. An open set $\mathcal{N} \ni \omega$ with $P(\mathcal{N})$ contains $\omega_0$ by part 2. This gives the first claim. Now let $\mathcal{N} \ni \omega_0$ be open with $P(\mathcal{N})$. The proof of the equivalence in Conjecture 12.19.13 uses only that $\mathcal{N}$ is an open neighbourhood. It gives a normal projective model $M_1$ and an open set $O \subseteq M_1$ with $c_{M_1}(\omega_0) \in O$ and $c_{M_1}^{-1}(O) \subseteq \mathcal{N}$. By Lemma 12.19.20, part 1, $P(c_{M_1}^{-1}(O))$ holds, and $O$ is nonempty. Lemma 12.19.20, part 6, gives a normal projective model $W_1$ and a nonempty open set $O_1 \subseteq \mathrm{Reg}\, W_1$ with $P(c_{W_1}^{-1}(O_1))$. This is $\mathrm{GP}(K)$. Conversely, $\mathrm{GP}(K)$ gives the set $c_{M_1}^{-1}(O)$, which is open (Lemma 12.19.1, part 1) and satisfies $P$. The nonempty open set $O$ contains the generic point of $M_1$, which is the center of $\omega_0$. So $\omega_0 \in c_{M_1}^{-1}(O)$. The iso forms have the same proof. $\square$

So $\mathrm{LU}^{\rm reg}_{\rm loc}$ for one valuation already gives $\mathrm{GP}(K)$, a statement about all the valuations that are centered in a nonempty open set of a model. No property of $\omega$ alone can give it.

**Theorem 12.19.22 (the rational case).** Let $k$ be an infinite field, and let $K = k(x_1, x_2, x_3, x_4)$. The following are equivalent.

1. $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for at least one $\omega \in \operatorname{ZR}(K/k)$. That is, $\mathcal{G}(K) \ne \emptyset$.
2. $\mathrm{GP}(K)$.
3. $\mathcal{G}(K) = \operatorname{ZR}(K/k)$.
4. $\mathrm{Res}^{\rm w}(K)$.
5. For each pair $V_0$, $V_1$ of normal projective models of $K$ there is a normal projective model $W$ that dominates $V_0$ and $V_1$ and on which each valuation in $N(V_0, V_1) = N_{V_0} \cup N_{V_1}$ has a regular center. This is the conclusion of $\mathrm{Fund}_4$ for all pairs.
6. (UL) holds for $K$.
7. For each nonzero coherent ideal $I \subseteq \mathcal{O}_{\mathbb{P}^4}$ there is a projective birational morphism $\sigma \colon W \to \mathbb{P}^4_k$, with $W$ a regular projective model of $K$, such that $I \mathcal{O}_W$ is invertible.

So $\mathcal{G}(K)$ is empty or all of $\operatorname{ZR}(K/k)$. Parts 1 to 4 are also equivalent in the iso forms: $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ for one $\omega$, $\mathrm{GP}^{\rm iso}(K)$, $\mathcal{G}^{\rm iso}(K) = \operatorname{ZR}(K/k)$ and $\mathrm{Res}^{\rm iso}(K)$. Also, $\mathrm{Res}^{\rm iso}(K)$ gives, for each nonzero coherent ideal $I$ on $\mathbb{P}^4_k$, a $\sigma$ as in part 7 that is in addition an isomorphism over the open set where $I$ is invertible. This is the conclusion of K1 for $(\mathbb{P}^4_k, I)$.

Lean: the Lean statements are in progress. On `main`, the implication from part 5 to $\mathrm{LU}^{\rm reg}_{\rm loc}$ at the valuations with a regular center on some model is `Singularity.T8KernelTwoMethod.regularPreservingLULocal_of_fundamentalPairProjective`.

Status: proved here. One referee has checked the proof.

*Proof.* We first prove the short implications.

(1) $\Leftrightarrow$ (2) is Proposition 12.19.21, part 5. (3) $\Leftrightarrow$ (4) is Lemma 12.19.20, part 5.

(3) $\Rightarrow$ (6). If $\mathcal{G}(K) = \operatorname{ZR}(K/k)$, then $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for each $\omega$ (Lemma 12.19.20, part 4), and this is the conclusion of (UL). (6) $\Rightarrow$ (1). $\mathrm{LU}^{\rm reg}(\omega_0)$ holds (Proposition 12.19.21, part 4), so (UL) gives $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega_0)$.

(4) $\Rightarrow$ (5). Let $M_0$ be the normalized join of $V_0$ and $V_1$ (Definition 12.18.1, part 1), a normal projective model that dominates both. $\mathrm{Res}^{\rm w}(K)$ gives a regular projective model $W$ with a birational morphism $W \to M_0$. Each center on $W$ is regular.

(5) $\Rightarrow$ (4). Let $M$ be a normal projective model. Apply part 5 to the pair $(M, \mathbb{P}^4_k)$, where $\mathbb{P}^4_k$ is a model of $K$ by $x_i = X_i/X_0$. The scheme $\mathbb{P}^4_k$ is regular and proper, so each valuation has a regular center on it (Proposition 12.2.8), and $N_{\mathbb{P}^4} = \operatorname{ZR}(K/k)$. So each valuation has a regular center on $W$. Each point of $W$ is a center (Lemma 12.19.1, part 4), so $W$ is regular, and $W \to M$ is as in $\mathrm{Res}^{\rm w}(K)$. This step uses only that $K$ has one regular projective model.

(4) $\Rightarrow$ (7). Let $Y$ be the normalization of $\mathrm{Bl}_I \mathbb{P}^4_k$. It is a normal projective model, because the normalization is finite. $\mathrm{Res}^{\rm w}(K)$ gives a regular projective $W$ with a birational morphism $W \to Y$. The ideal $I \mathcal{O}_{\mathrm{Bl}_I}$ is invertible, so its pullbacks $I \mathcal{O}_Y$ and $I \mathcal{O}_W$ are invertible. The composite $\sigma \colon W \to \mathbb{P}^4_k$ is a morphism between projective schemes, so it is projective.

(7) $\Rightarrow$ (4). Let $M$ be a normal projective model, and let $\Gamma$ be the join of $\mathbb{P}^4_k$ and $M$ (Definition 12.2.18), the closure of the graph of $\mathbb{P}^4_k \dashrightarrow M$. The projection $\Gamma \to \mathbb{P}^4_k$ is projective and birational (Proposition 12.2.19, part 3). So $\Gamma \cong \mathrm{Bl}_I \mathbb{P}^4_k$ over $\mathbb{P}^4_k$ for a nonzero coherent ideal $I$ [Har, Chapter II, Theorem 7.17], [Liu, Theorem 8.1.24]. Part 7 gives $\sigma \colon W \to \mathbb{P}^4_k$ with $I \mathcal{O}_W$ invertible. By the universal property of the blowup [Har, Chapter II, Proposition 7.14], $\sigma$ factors through $\Gamma$. The composite $W \to \Gamma \to M$ is a birational morphism from a regular projective model.

For the iso forms of (1) to (4), the same proofs work with the iso forms of Lemma 12.19.20 and Proposition 12.19.21. For the claim on K1, let $Y$ and $W$ be as in the proof of (4) $\Rightarrow$ (7), with $W \to Y$ an isomorphism over $\mathrm{Reg}\, Y$, and let $U^\circ$ be the open set where $I$ is invertible. The blowup is an isomorphism over $U^\circ$, and $U^\circ$ is regular, so normal. So $\tau \colon Y \to \mathbb{P}^4_k$ is an isomorphism over $U^\circ$, and $\tau^{-1}(U^\circ) \subseteq \mathrm{Reg}\, Y$. So $W \to \mathbb{P}^4_k$ is an isomorphism over $U^\circ$. Compare Proposition 12.16.2, part 2.

It remains to prove (2) $\Rightarrow$ (3). We do this in five steps.

*Step 1 (a chart).* By $\mathrm{GP}(K)$ there are a normal projective model $M_1$ and a nonempty open set $O \subseteq M_1$ with $P(c_{M_1}^{-1}(O))$.

*Step 2 (automorphisms).* Let $X$ be a model, with its identification $\iota \colon k(X) \to K$, and let $\sigma \in \mathrm{Aut}(K/k)$. Let $\sigma X$ be the same $k$-scheme with the identification $\sigma \circ \iota$. Then $\sigma X$ is a model. Its local rings, as subrings of $K$, are the rings $\sigma(\mathcal{O}_{X,x})$. For a valuation $v$ let $\sigma v$ be the valuation with the ring $\sigma(\mathcal{O}_v)$, and for a set $\mathcal{U}$ of valuations put $\sigma \mathcal{U} = \{\sigma v : v \in \mathcal{U}\}$. Then $\mathcal{O}_v$ dominates $\sigma(\mathcal{O}_{X,x})$ if and only if $\sigma^{-1}(\mathcal{O}_v)$ dominates $\mathcal{O}_{X,x}$. So $c_{\sigma X}(v) = c_X(\sigma^{-1} v)$. The regular locus is a property of the scheme, so $\mathrm{Reg}\, \sigma X = \mathrm{Reg}\, X$. A morphism $f \colon W \to M$ is a birational morphism of models if and only if it is a birational morphism $\sigma W \to \sigma M$, because the condition $\iota_M = \iota_W \circ f^\sharp$ on function fields is kept when we compose both identifications with $\sigma$.

We show that $P(\mathcal{U})$ gives $P(\sigma \mathcal{U})$. Let $M$ be a normal projective model. Apply $P(\mathcal{U})$ to $\sigma^{-1} M$. This gives $f \colon W \to \sigma^{-1} M$ with $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$ and $\mathcal{U} \subseteq N_W$. Then $f \colon \sigma W \to M$ is a birational morphism with the same regular loci. For $v \in \sigma \mathcal{U}$ we have $c_{\sigma W}(v) = c_W(\sigma^{-1} v) \in \mathrm{Reg}\, W$. So $\sigma W$ is as in $P(\sigma \mathcal{U})$. The same argument gives $P^{\rm iso}(\mathcal{U}) \Rightarrow P^{\rm iso}(\sigma \mathcal{U})$, because "$f$ is an isomorphism over $\mathrm{Reg}\, M$" is a property of the morphism of schemes.

Now let $X$ be a proper model and $\varphi$ an automorphism of the $k$-scheme $X$. Let $\varphi^\sharp \colon k(X) \to k(X)$ be the induced map at the generic point, and put $\sigma = \iota \circ \varphi^\sharp \circ \iota^{-1}$. Then $\iota \circ \varphi^\sharp = \sigma \circ \iota$, so $\varphi \colon X \to \sigma X$ is a birational morphism of models, and it is an isomorphism. By Proposition 12.2.13, $c_{\sigma X}(v) = \varphi(c_X(v))$, so $c_X(\sigma^{-1} v) = \varphi(c_X(v))$. Hence, for an open set $V \subseteq X$,
$$c_X^{-1}(\varphi(V)) = \sigma^{-1}\big(c_X^{-1}(V)\big).$$
So $P(c_X^{-1}(V))$ gives $P(c_X^{-1}(\varphi(V)))$, and the same holds for $P^{\rm iso}$.

*Step 3 (from $M_1$ to $\mathbb{P}^4$).* Let $\mathbb{A}^4 = \{X_0 \ne 0\} = \operatorname{Spec} B \subseteq \mathbb{P}^4_k$, with $B = k[x_1, \dots, x_4]$. Choose a nonempty affine open set $\operatorname{Spec} A \subseteq O$. The rings $A$ and $B$ are affine models of $K$. Each generator of $A$ is a quotient of two elements of $B$, so $A \subseteq B_h$ for some nonzero $h \in B$. In the same way $B \subseteq A_g$ for some nonzero $g \in A$. Write $h = c/g^m$ with $c \in A$, and put $f = gc \in A$. Then $f \ne 0$, and $1/h = g^{m+1}/f \in A_f$. So $A \subseteq B_h \subseteq A_f$, and $A_f = (B_h)_f$. Write $f = f'/h^n$ with $f' \in B$. Then $(B_h)_f = B_{hf'}$, so $A_f = B_{hf'}$. Let $D \subseteq \operatorname{Spec} A$ be the set where $f \ne 0$, and $V \subseteq \mathbb{A}^4$ the set where $hf' \ne 0$. Both are nonempty open sets. A valuation has a center on $M_1$ in $D$ if and only if it has a center on $D = \operatorname{Spec} A_f$ (proof of Lemma 12.19.1, part 1), and by Lemma 12.2.3 this holds if and only if $A_f \subseteq \mathcal{O}_v$. The same holds for $V$ and $B_{hf'}$. So
$$c_{M_1}^{-1}(D) = \{v : A_f \subseteq \mathcal{O}_v\} = c_{\mathbb{P}^4}^{-1}(V),$$
and by Lemma 12.19.20, part 1, $P(c_{\mathbb{P}^4}^{-1}(V))$ holds.

*Step 4 (translations).* For $a = (a_1, \dots, a_4) \in k^4$ let $\tau_a$ be the automorphism of $\mathbb{P}^4_k$ with $X_0 \mapsto X_0$ and $X_i \mapsto X_i + a_i X_0$. It maps $\mathbb{A}^4$ onto itself, and on $\mathbb{A}^4$ it is a translation. We have $\tau_a \tau_b = \tau_{a+b}$. By Step 2, $P(c_{\mathbb{P}^4}^{-1}(\tau_a(V)))$ holds for each $a \in k^4$.

We show that finitely many sets $\tau_a(V)$ cover $\mathbb{A}^4$. Put $Z = \mathbb{A}^4 \setminus V$, a closed set with $Z \ne \mathbb{A}^4$. The space $\mathbb{A}^4$ is noetherian, so among the finite intersections $\tau_{a_1}(Z) \cap \dots \cap \tau_{a_m}(Z)$ there is a minimal one, $Y$. By minimality $Y \cap \tau_a(Z) = Y$ for each $a$, so $Y = \bigcap_{a \in k^4} \tau_a(Z)$. Then $\tau_b(Y) = \bigcap_a \tau_{a+b}(Z) = Y$ for each $b$. So the ideal $J \subseteq B$ of $Y$ is stable under each substitution $x \mapsto x + b$, $b \in k^4$. Also $J \ne 0$, because $Y \subseteq Z \ne \mathbb{A}^4$. Let $F \in J$ be nonzero of the smallest degree $d$. For each $b \in k^4$ the polynomial $F(x + b) - F(x)$ is in $J$ and has degree less than $d$, so it is zero. At $x = 0$ this gives $F(b) = F(0)$ for each $b \in k^4$. A polynomial that vanishes on $k^4$ is zero, because $k$ is infinite. So $F = F(0)$ is a nonzero constant, $J = B$, and $Y = \emptyset$. So there are $a_1, \dots, a_m$ with $\tau_{a_1}(V) \cup \dots \cup \tau_{a_m}(V) = \mathbb{A}^4$. The set $c_{\mathbb{P}^4}^{-1}(\mathbb{A}^4)$ is the union of the sets $c_{\mathbb{P}^4}^{-1}(\tau_{a_i}(V))$, and Lemma 12.19.20, part 2, gives $P(c_{\mathbb{P}^4}^{-1}(\mathbb{A}^4))$.

*Step 5 (the charts at infinity).* For $j = 1, \dots, 4$, the exchange of $X_0$ and $X_j$ is an automorphism of $\mathbb{P}^4_k$ that maps $\{X_0 \ne 0\}$ onto $\{X_j \ne 0\}$. By Step 2, $P(c_{\mathbb{P}^4}^{-1}(\{X_j \ne 0\}))$ holds for $j = 0, \dots, 4$. These five sets cover $\mathbb{P}^4_k$, and each valuation has a center on the proper $\mathbb{P}^4_k$ (Proposition 12.2.8). So the union of the five sets of valuations is $\operatorname{ZR}(K/k)$, and Lemma 12.19.20, parts 2 and 5, gives $P(\operatorname{ZR}(K/k))$ and $\mathcal{G}(K) = \operatorname{ZR}(K/k)$.

The iso forms use the same steps, with the iso forms of Lemma 12.19.20. $\square$

The proof does not use dimension 4. For $K = k(x_1, \dots, x_n)$ with $k$ infinite, the same proof works with $\mathbb{P}^n_k$, and part 5 becomes the conclusion of $\mathrm{Fund}_n$. Step 2 is the locality of Axiom I of Piltant (Remark 12.19.29) in another form. Step 4 is the only place where we use that $k$ is infinite.

**Remark 12.19.23 (what Theorem 12.19.22 says).** Let $k$ be infinite and $K = k(x_1, \dots, x_4)$.

1. For each $\omega \in \operatorname{ZR}(K/k)$, $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ is equivalent to $\mathrm{Res}^{\rm w}(K)$, and $\mathrm{LU}^{\rm iso}_{\rm loc}(\omega)$ is equivalent to $\mathrm{Res}^{\rm iso}(K)$ (Proposition 12.19.21 and Theorem 12.19.22). (UL) for $\omega$ is the implication from $\mathrm{LU}^{\rm reg}(\omega)$ to $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$. So only when $\mathrm{LU}^{\rm reg}(\omega)$ is known is (UL) for $\omega$ also equivalent to $\mathrm{Res}^{\rm w}(K)$. For $k$ algebraically closed, $\mathrm{LU}^{\rm reg}(\omega)$ is known with no condition for $\omega_0$, for divisorial $\omega$ (Corollary 12.18.44 with Lemma 12.18.35), and for Abhyankar $\omega$ of rank 1, among them those of rank 1 and rational rank 4 (Theorems 12.18.41 and 12.18.43 with Lemma 12.18.35). For Abhyankar $\omega$ of rank 2 it is known given [CJS20] (Theorem 12.18.90, with Hypotheses 12.18.70 and 12.18.86), and for rank 3 or 4 given the same hypotheses (Theorem 12.18.106). Resolution of rational 4-folds in characteristic $p$, even in the weak form $\mathrm{Res}^{\rm w}(K)$, is open [O].
2. The class of rational 4-folds is large. For example, let $a, b \in k[x_1, \dots, x_4]$ be coprime, with $a \ne 0$, and let $F = a y + b$. By the lemma of Gauss, $F$ is irreducible in $k[x_1, \dots, x_4, y]$, so the hypersurface $F = 0$ in $\mathbb{A}^5_k$ is integral. It is rational, because $y = -b/a$ on it. We do not claim that resolution for rational 4-folds gives resolution for all 4-folds.
3. (UL) for all function fields $K$ of transcendence degree 4 over $k$ lies between $\mathrm{Res}^{\rm w}$ for rational $K$ and $\mathrm{Res}^{\rm w}$ for all $K$. (UL) for all $K$ gives (UL) for $k(x_1, \dots, x_4)$, so $\mathrm{Res}^{\rm w}$ for it. Conversely, $\mathrm{Res}^{\rm w}(K)$ gives $\mathcal{G}(K) = \operatorname{ZR}(K/k)$ (Lemma 12.19.20, part 5), and so (UL) for $K$. So Theorem 12.19.22 is a reduction, not a proof: (UL) for $\omega_0$ of a rational $K$ is exactly as hard as $\mathrm{Res}^{\rm w}$ for rational 4-folds.
4. This agrees with what is known. For $n \le 3$ and $k$ algebraically closed, each function field of transcendence degree $n$ has $\mathrm{Res}^{\rm w}$: in dimension 3 by Theorems 12.6.10 and 12.6.11, after [Cut09] for characteristic other than 2, 3 and 5 and after [CP08, CP09] in general, and in dimension at most 2 by Section 12.5 and [Abh66]. In characteristic 0 this holds in each dimension [Hir64]. In these cases Lemma 12.19.20, part 5, gives $\mathcal{G}(K) = \operatorname{ZR}(K/k)$.
5. Finite fields. Let $k$ be finite. If $\kappa(\omega) = k$, then the center of $\omega$ on each model is a $k$-rational point, and each element of $\mathrm{Aut}(K/k)$ keeps the residue field. Let the open set $O$ of Step 1 have no $k$-rational point. Then no $\sigma \in \mathrm{Aut}(K/k)$ maps a member of $c_{M_1}^{-1}(O)$ to a valuation $\omega$ with $\kappa(\omega) = k$: the valuation $\sigma^{-1}\omega$ would have the residue field $k$ and a center in $O$, and this center would be a $k$-rational point. For example, for $k = \mathbb{F}_q$ take $M_1 = \mathbb{P}^4_k$ and for $O$ the set of the points of $\mathbb{A}^4$ where $x_1^q - x_1 \ne 0$. It has no $k$-rational point. So Step 4 fails for such $O$, whatever group of automorphisms we use. Theorem 12.19.22 over a finite field is open [O].
6. An extension. The proof of (2) $\Rightarrow$ (3) uses only a normal projective model $X$ of $K$ and a group $\Gamma$ of automorphisms of the $k$-scheme $X$ such that $X$ has no nonempty proper closed subset that is stable under $\Gamma$. Indeed, Step 3 works for any normal projective $X$ in place of $\mathbb{P}^4_k$ (with an affine open set of $X$ in place of $\mathbb{A}^4$), and the covering argument of Step 4 gives a minimal finite intersection $Y = \bigcap_{\gamma} \gamma(Z)$ that is stable under $\Gamma$, so $Y = \emptyset$. Examples are $\mathbb{P}^n_k$ with $\mathrm{PGL}_{n+1}(k)$ for $k$ infinite, and an abelian variety $A$ of dimension 4 over an algebraically closed $k$, with the translations by the points of $A(k)$. For $A$: a nonempty closed set $Y$ stable under the translations contains a closed point $y$, so it contains the dense set $y + A(k)$, and $Y = A$. So parts 1 to 6 of Theorem 12.19.22 are equivalent for the function field of an abelian 4-fold over an algebraically closed field, with the same proofs. Part 5 to part 4 needs one regular projective model, and $A$ is one.

Lean: none.

Status: proved here for the logic. The resolution of rational 4-folds in characteristic $p$ and Theorem 12.19.22 over a finite field are open.

**Proposition 12.19.24 (closed points).** Let $K/k$ be a function field.

1. A valuation $\omega$ is a closed point of $\operatorname{ZR}(K/k)$ if and only if $\kappa(\omega)$ is algebraic over $k$. If $k$ is algebraically closed, these are the valuations with $\kappa(\omega) = k$.
2. Each nonempty closed subset of $\operatorname{ZR}(K/k)$ contains a closed point. So for each $v$ there is a closed point $w$ with $\mathcal{O}_w \subseteq \mathcal{O}_v$.
3. An open subset of $\operatorname{ZR}(K/k)$ that contains all closed points is $\operatorname{ZR}(K/k)$.
4. Let $\mathcal{C} \subseteq \operatorname{ZR}(K/k)$ be a set such that each open set that contains $\mathcal{C}$ is $\operatorname{ZR}(K/k)$. Then $\mathcal{C}$ contains each closed point. So the closed points form the smallest set with the property of part 3.
5. $P(\operatorname{ZR}(K/k))$ holds if and only if $\mathrm{LU}^{\rm reg}_{\rm loc}(\omega)$ holds for each closed point $\omega$.
6. Assume that each closed point has $\mathrm{LU}^{\rm reg}$. Then these are equivalent: (UL) for $K$; (UL) for the closed points of $\operatorname{ZR}(K/k)$; $\mathrm{Res}^{\rm w}(K)$.

Parts 5 and 6 also hold for the iso forms.

Lean: the Lean statements are in progress. The topological input of part 2 is on `main`: `Singularity.ZariskiRiemann.instT0Space`, `Singularity.ZariskiRiemann.compactSpace` and the Mathlib lemma `IsClosed.exists_closed_singleton`.

Status: proved here.

*Proof.* Part 1. By Proposition 12.19.21, part 1, $\omega$ is closed if and only if no valuation ring of $K/k$ is strictly contained in $\mathcal{O}_\omega$. Let $\pi \colon \mathcal{O}_\omega \to \kappa(\omega)$ be the residue map.

Assume that $\kappa(\omega)$ is algebraic over $k$, and let $\mathcal{O}_w \subseteq \mathcal{O}_\omega$. Then $\mathfrak{m}_\omega \subseteq \mathfrak{m}_w$: if $x \in \mathfrak{m}_\omega$ is nonzero, then $1/x \notin \mathcal{O}_\omega$, so $1/x \notin \mathcal{O}_w$, and $x \in \mathfrak{m}_w$. So $\mathcal{O}_w \supseteq \mathfrak{m}_\omega = \ker \pi$, and $\mathcal{O}_w = \pi^{-1}(R)$ with $R = \pi(\mathcal{O}_w)$. The ring $R$ is a valuation ring of $\kappa(\omega)$: for $y \in \kappa(\omega)$ nonzero, write $y = \pi(x)$ with $x$ a unit of $\mathcal{O}_\omega$; then $x$ or $1/x$ is in $\mathcal{O}_w$, so $y$ or $1/y$ is in $R$. The ring $R$ contains $k$, and each element of $\kappa(\omega)$ is integral over $k$. A valuation ring is integrally closed, so $R = \kappa(\omega)$, and $\mathcal{O}_w = \mathcal{O}_\omega$. So $\omega$ is closed.

Assume that $t \in \kappa(\omega)$ is transcendental over $k$. The local ring $k[t]_{(t)} \subseteq \kappa(\omega)$ is dominated by a valuation ring $R$ of $\kappa(\omega)$ (Volume 3, Theorem 1.3.2). Then $t \in \mathfrak{m}_R$, so $R \ne \kappa(\omega)$. Put $\mathcal{O}_w = \pi^{-1}(R)$. It is a valuation ring of $K$: let $x \in K \setminus \mathcal{O}_w$. If $x \notin \mathcal{O}_\omega$, then $1/x \in \mathfrak{m}_\omega \subseteq \mathcal{O}_w$. If $x \in \mathcal{O}_\omega$, then $\pi(x) \notin R$, so $\pi(x) \ne 0$, $x$ is a unit of $\mathcal{O}_\omega$, and $\pi(1/x) = 1/\pi(x) \in R$, so $1/x \in \mathcal{O}_w$. It contains $k$, and $\mathcal{O}_w \subsetneq \mathcal{O}_\omega$. So $\omega$ is not closed. This is the composite of $\omega$ with the valuation of $R$ (Volume 3, Lemma 2.3.2). If $k$ is algebraically closed, then $\kappa(\omega)$ is algebraic over $k$ if and only if $\kappa(\omega) = k$.

Part 2. Let $C$ be a nonempty closed set. The space $\operatorname{ZR}(K/k)$ is quasi-compact (Theorem 12.3.2), so the intersection of a chain of nonempty closed subsets of $C$ is nonempty. By Zorn's lemma, $C$ contains a minimal nonempty closed set $C_0$. For $x \in C_0$ the closure of $\{x\}$ is a nonempty closed subset of $C_0$, so it is $C_0$. If $x, y \in C_0$, then $x$ and $y$ have the same closure, so $\mathcal{O}_x = \mathcal{O}_y$ by Proposition 12.19.21, part 1, and $x = y$. So $C_0 = \{x\}$, and $x$ is a closed point. Applied to the closure of $\{v\}$, this gives a closed $w$ in the closure of $\{v\}$, that is, with $\mathcal{O}_w \subseteq \mathcal{O}_v$.

Part 3. The complement of the open set is closed. If it is nonempty, it contains a closed point by part 2.

Part 4. If a closed point $\omega$ is not in $\mathcal{C}$, then $\operatorname{ZR}(K/k) \setminus \{\omega\}$ is open, it contains $\mathcal{C}$, and it is not $\operatorname{ZR}(K/k)$.

Part 5. If $P(\operatorname{ZR}(K/k))$ holds, then $\mathcal{G}(K) = \operatorname{ZR}(K/k)$ (Lemma 12.19.20, part 5), so each $\omega$ has $\mathrm{LU}^{\rm reg}_{\rm loc}$. Conversely, if each closed point has $\mathrm{LU}^{\rm reg}_{\rm loc}$, then the open set $\mathcal{G}(K)$ contains all closed points (Lemma 12.19.20, part 4), so it is $\operatorname{ZR}(K/k)$ by part 3, and Lemma 12.19.20, part 5, gives $P(\operatorname{ZR}(K/k))$.

Part 6. (UL) for $K$ gives (UL) for the closed points. With $\mathrm{LU}^{\rm reg}$ at the closed points, (UL) for the closed points gives $\mathrm{LU}^{\rm reg}_{\rm loc}$ at the closed points, so $P(\operatorname{ZR}(K/k))$ by part 5, and $\mathrm{Res}^{\rm w}(K)$ by Lemma 12.19.20, part 5. Finally $\mathrm{Res}^{\rm w}(K)$ gives $\mathcal{G}(K) = \operatorname{ZR}(K/k)$, so $\mathrm{LU}^{\rm reg}_{\rm loc}$ for each $\omega$, and (UL) for $K$. The iso forms have the same proofs. $\square$

So the right reduction of (UL) goes to the closed points, which are the finest valuations, and not to the divisorial valuations, which are among the coarsest. This is the same reduction as in Proposition 12.4.12, where Target T8 needs local uniformization only for the valuations of rank 1 with a residue field algebraic over $k$, and as the choice of the set $N$ in Theorem 12.6.6 and Corollary 12.6.9, which are the theorems of Cutkosky for the valuations with residue field $k$. In dimension 4, $\mathrm{LU}^{\rm reg}$ for the closed points of rank 1 that are not Abhyankar is itself open (Remark 12.18.69 and [Cut20, Section 1.1]).

**Proposition 12.19.25 (no reduction to special classes).** Let $K/k$ be a function field of transcendence degree 4, over any field $k$. Let $\mathcal{C}$ be one of these classes: (a) the divisorial valuations; (b) the valuations with $\kappa(\omega)$ transcendental over $k$; (c) the Abhyankar valuations; (d) the valuations of rank 1 and rational rank 4. Then there is an open set $\mathcal{N} \subseteq \operatorname{ZR}(K/k)$ with $\mathcal{C} \subseteq \mathcal{N} \ne \operatorname{ZR}(K/k)$. So an argument that uses only that $\mathcal{G}(K)$ is open, that $\mathcal{G}(K) \supseteq \mathcal{C}$ and that $\operatorname{ZR}(K/k)$ is quasi-compact cannot prove $\mathcal{G}(K) = \operatorname{ZR}(K/k)$.

Lean: none.

Status: proved here. The inference "$\mathcal{G}(K)$ is open, $\mathcal{G}(K) \supseteq \mathcal{C}$ and $\operatorname{ZR}(K/k)$ is quasi-compact, so $\mathcal{G}(K) = \operatorname{ZR}(K/k)$" is false [F]. The statement "$\mathcal{G}(K)$ contains the divisorial valuations, so $\mathcal{G}(K) = \operatorname{ZR}(K/k)$" is open for a general $K$ [O]. For $K = k(x_1, \dots, x_4)$ with $k$ infinite it is true, because $\mathcal{G}(K) \ne \emptyset$ already gives $\mathcal{G}(K) = \operatorname{ZR}(K/k)$ (Theorem 12.19.22).

*Proof.* It suffices to find a closed point $\omega \notin \mathcal{C}$, because then $\mathcal{N} = \operatorname{ZR}(K/k) \setminus \{\omega\}$ works. For the classes (a) and (b) no construction is needed. A divisorial valuation has a residue field of transcendence degree 3 over $k$, so no member of (a) or (b) is closed (Proposition 12.19.24, part 1), and any closed point works. A closed point exists by Proposition 12.19.24, part 2. For (c) and (d) we need a closed point that is not Abhyankar, and we construct one, the *arc valuation*.

Choose a transcendence basis $x_1, \dots, x_4$ of $K/k$. Then $K$ is finite over $E = k(x_1, \dots, x_4)$. Choose $\varphi_2, \varphi_3, \varphi_4 \in t\, k[[t]]$ such that $t, \varphi_2, \varphi_3, \varphi_4$ are algebraically independent over $k$ (see below). The map $\psi \colon k[x_1, \dots, x_4] \to k[[t]]$ with $x_1 \mapsto t$ and $x_i \mapsto \varphi_i$ is injective, so it extends to a field embedding $E \to k((t))$. Put $\nu(g) = \mathrm{ord}_t \psi(g)$ for $g \in E$. This is a valuation of $E/k$ with value group $\mathbb{Z}$, because $\nu(x_1) = 1$. Its valuation ring is $\psi^{-1}(k[[t]])$, and its residue field contains $k$ and embeds into $k[[t]]/(t) = k$, so it is $k$. Let $\omega$ be a valuation of $K$ that extends $\nu$ (Volume 3, Theorem 1.3.2). By the fundamental inequality (Volume 3, Theorem 3.1.2), the ramification index and the residue degree of $\omega$ over $\nu$ are finite. So the value group of $\omega$ contains $\mathbb{Z}$ with finite index, and $\omega$ has rank 1 and rational rank 1. Also $\kappa(\omega)$ is finite over $k$. So $\omega$ is a closed point (Proposition 12.19.24, part 1), and it is not Abhyankar, because $1 + 0 < 4$. So $\omega$ is not in any of the four classes.

The power series $\varphi_i$ exist. Let $k_0$ be the prime field of $k$. If $L \subseteq k_0((t))$ is a countable subfield, the elements of $k_0((t))$ that are algebraic over $L$ form a countable set: each is a root of one of countably many nonzero polynomials over $L$, and each such polynomial has finitely many roots. The set $t\, k_0[[t]]$ is uncountable. So we can choose $\varphi_2 \in t\, k_0[[t]]$ transcendental over $k_0(t)$, then $\varphi_3$ transcendental over $k_0(t, \varphi_2)$, and then $\varphi_4$ transcendental over $k_0(t, \varphi_2, \varphi_3)$. Then $t, \varphi_2, \varphi_3, \varphi_4$ are algebraically independent over $k_0$. They stay algebraically independent over $k$. Let $F \in k[X_1, \dots, X_4]$ with $F(t, \varphi_2, \varphi_3, \varphi_4) = 0$. Choose a basis $(e_j)$ of $k$ over $k_0$, and write $F = \sum_j e_j F_j$ with finitely many nonzero $F_j \in k_0[X_1, \dots, X_4]$. The coefficient of $t^m$ in $F(t, \varphi)$ is $\sum_j e_j c_{j,m}$, where $c_{j,m} \in k_0$ is the coefficient of $t^m$ in $F_j(t, \varphi)$. It is zero, and the $e_j$ are linearly independent over $k_0$, so each $c_{j,m} = 0$. So $F_j(t, \varphi) = 0$ for each $j$, each $F_j$ is zero, and $F = 0$. $\square$

Quasi-compactness does not help further. Lemma 12.19.20, part 3, gives $P$ on each quasi-compact subset of $\mathcal{G}(K)$. The obstruction is to show that a given point is in $\mathcal{G}(K)$, and Example 12.19.15 shows that quasi-compactness and pointwise $\mathrm{LU}^{\rm reg}$ do not give this by a formal argument.

**Lemma 12.19.26 (models over a subfield).** Let $F \subseteq K$ be a subfield that contains $k$, with $K/F$ finite and separable. Let $M$ be a normal projective model of $K$, and let $Q_0$ be a normal projective model of $F$. Then there is a normal projective model $Q$ of $F$ that dominates $Q_0$ and whose normalization in $K$ dominates $M$.

Lean: none.

Status: proved here.

*Proof.* Let $L$ be a Galois closure of $K/F$, with $\Gamma = \mathrm{Gal}(L/F)$ and $H = \mathrm{Gal}(L/K)$. For a normal projective model $X$ of a subfield of $L$ that contains $F$, let $X_L$ be its normalization in $L$. It is finite over $X$, so it is a normal projective model of $L$. For $\gamma \in \Gamma$ let $\gamma X_L$ be the model of Step 2 of the proof of Theorem 12.19.22, with the local rings $\gamma(\mathcal{O}_{X_L, x})$.

The local rings of $(Q_0)_L$ are the localizations of the integral closures in $L$ of the local rings of $Q_0$. These are subrings of $F$, and $\gamma$ fixes $F$, so $\gamma (Q_0)_L = (Q_0)_L$ as models. In the same way $h M_L = M_L$ for $h \in H$, because $h$ fixes $K$. Let $Z$ be the normalized join (Definition 12.18.1, part 1) of the finitely many models $\gamma M_L$, $\gamma \in \Gamma$, and of $(Q_0)_L$. It is a normal projective model of $L$. For $\gamma \in \Gamma$, the model $\gamma Z$ is the normalized join of the same family of models in another order, so $\gamma Z = Z$ as models: there is an isomorphism of models $Z \to \gamma Z$. Its underlying map is an automorphism of the $k$-scheme $Z$, and it is unique by Lemma 12.2.11. So $\Gamma$ acts on $Z$ by automorphisms of $k$-schemes, and the action on $L$ is the action of $\Gamma$.

The group $\Gamma$ is finite and $Z$ is projective, so the quotient $Z/\Gamma$ exists, it is projective, and $Z \to Z/\Gamma$ is finite (Mumford, Abelian Varieties, Section 7). The ring of invariants of a normal domain under a finite group is normal, with the invariant field as its fraction field. So $Q = Z/\Gamma$ is a normal projective model of $L^\Gamma = F$, and $Z$ is the normalization of $Q$ in $L$. In the same way $Z/H$ is normal with function field $L^H = K$ and finite over $Q$, so it is the normalization of $Q$ in $K$.

The morphism $Z \to (Q_0)_L \to Q_0$ is invariant under $\Gamma$: for $\gamma \in \Gamma$, both it and its composite with $\gamma$ are morphisms from $Z$ to $Q_0$ that induce the inclusion $F \subseteq L$, and two such morphisms are equal by the argument of Lemma 12.2.11 [Har, Chapter II, Exercise 4.2]. So it factors through $Q = Z/\Gamma$, and $Q$ dominates $Q_0$. In the same way the morphism $Z \to M_L$ is equivariant under $H$, so it gives a morphism $Z/H \to M_L/H$. Finally $M_L/H$ is normal, finite over $M$ and birational to $M$, and $M$ is normal, so $M_L/H = M$. So $Z/H$, the normalization of $Q$ in $K$, dominates $M$. $\square$

**Proposition 12.19.27 (transfer from a rational subfield, without regular preservation).** Let $F = k(x_1, \dots, x_4)$ and assume $\mathrm{Res}^{\rm w}(F)$. Let $M_1$ be a normal projective model of $K$, and let $\pi \colon M_1 \to \mathbb{P}^4_k$ be a finite morphism that is étale on a nonempty open set $O \subseteq M_1$. Then for each normal projective model $M$ of $K$ there is a normal projective model $W$ that dominates $M$ with $c_{M_1}^{-1}(O) \subseteq N_W$. The morphism $W \to M$ need not satisfy $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$.

Lean: none.

Status: proved here, given $\mathrm{Res}^{\rm w}(F)$ [C]. One referee has checked the proof.

*Proof.* The morphism $\pi$ is finite and dominant, so it makes $K$ a finite extension of $F = k(\mathbb{P}^4)$, and the extension is separable because $\pi$ is étale at the generic point. The model $M_1$ is normal and finite over $\mathbb{P}^4_k$, so it is the normalization of $\mathbb{P}^4_k$ in $K$. Lemma 12.19.26 gives a normal projective model $Y_F$ of $F$ that dominates $\mathbb{P}^4_k$ and whose normalization $Y_K$ in $K$ dominates $M$. $\mathrm{Res}^{\rm w}(F)$ gives a regular projective model $W_F$ with a birational morphism $W_F \to Y_F$. Let $W$ be the normalization of $W_F$ in $K$, a normal projective model of $K$. It dominates $Y_K$, so it dominates $M$, and it dominates $M_1$, the normalization of $\mathbb{P}^4_k$ in $K$. Let $h \colon W \to M_1$ be this morphism.

Put $W' = W_F \times_{\mathbb{P}^4} O$. The projection $W' \to W_F$ is étale, as a base change of $O \to \mathbb{P}^4_k$, so $W'$ is regular. It is flat over $W_F$, so each irreducible component of $W'$ dominates $W_F$, and its generic point lies in the generic fiber, which is the generic fiber of $O \to \mathbb{P}^4_k$, that is, $\operatorname{Spec} K$. So $W'$ is irreducible, and it is reduced because it is regular. So $W'$ is integral with function field $K$, and it is a model of $K$. Over an affine open set $\operatorname{Spec} C$ of $W_F$, the ring of $W$ is the integral closure of $C$ in $K$, and it maps into the rings of the normal $W'$ over $\operatorname{Spec} C$, which are integrally closed in $K$. This gives a morphism $W' \to W$ over $W_F$ [Har, Chapter II, Exercise 3.8]. The composites $W' \to W \to M_1$ and $W' \to O \subseteq M_1$ are birational morphisms of models of $K$, so they are equal (Lemma 12.2.11), and $W' \to W$ lands in $h^{-1}(O)$. The morphism $W' \to O$ is proper, as a base change of $W_F \to \mathbb{P}^4_k$, and $h^{-1}(O) \to O$ is separated, so $W' \to h^{-1}(O)$ is proper. It is quasi-finite, because $W' \to W_F$ is étale. So it is finite and birational onto the normal scheme $h^{-1}(O)$, and so it is an isomorphism. So $h^{-1}(O)$ is regular. Each valuation has a center on $W$ (Proposition 12.2.8), and a valuation whose center on $M_1$ is in $O$ has its center on $W$ in $h^{-1}(O)$ (Proposition 12.2.13). So $c_{M_1}^{-1}(O) \subseteq N_W$. $\square$

The proof does not use that $k$ is perfect. The missing clause is regular preservation, which Lemma 12.19.20, part 2, needs. If $k$ is perfect and infinite, one expects generic linear projections to give finitely many finite maps $\pi_j$ whose étale sets $O_j$ cover $\mathrm{Reg}\, M_1$. We do not prove this here. Without regular preservation the results for different $j$ do not combine, and this is the same patching problem as (UL).

**Proposition 12.19.28 (what $P$ on an open set gives).** Let $M_1$ be a normal projective model and $O \subseteq M_1$ an open set with $P(c_{M_1}^{-1}(O))$. Let $Y$ be a normal model of $K$ with a projective birational morphism $\tau \colon Y \to O$. Then there is a projective birational morphism $Y' \to Y$ with $Y'$ regular. If $P^{\rm iso}(c_{M_1}^{-1}(O))$ holds, then $Y' \to Y$ can be chosen to be an isomorphism over $\mathrm{Reg}\, Y$.

Lean: none.

Status: proved here. The converse is open [O].

*Proof.* The scheme $O$ is quasi-projective, so $\tau$ is the blowup of a nonzero coherent ideal $I \subseteq \mathcal{O}_O$ [Har, Chapter II, Theorem 7.17], [Liu, Theorem 8.1.24]. Extend $I$ to a coherent ideal $\tilde I \subseteq \mathcal{O}_{M_1}$ with $\tilde I|_O = I$ [Har, Chapter II, Exercise 5.15]. Let $g \colon M \to M_1$ be the normalization of $\mathrm{Bl}_{\tilde I} M_1$. It is a normal projective model. Blowup and normalization commute with restriction to open sets, and $Y$ is normal, so $g^{-1}(O) \cong Y$ over $O$. $P(c_{M_1}^{-1}(O))$ gives $f \colon W \to M$. Put $Y' = f^{-1}(g^{-1}(O))$. Then $Y' \to Y$ is projective and birational. Each point $y'$ of $Y'$ is the center of a valuation $v$ (Lemma 12.19.1, part 4), and $c_{M_1}(v) = g(f(y')) \in O$. So $v \in c_{M_1}^{-1}(O) \subseteq N_W$, and $y'$ is regular. For the iso form, $f$ is an isomorphism over $\mathrm{Reg}\, M$, and $\mathrm{Reg}\, Y = \mathrm{Reg}\, M \cap g^{-1}(O)$, because $g^{-1}(O)$ is open in $M$. $\square$

The converse is open. Given resolutions over $O$, we must extend them to a model $W \to M$ that keeps $\mathrm{Reg}\, M$ regular outside the preimage of $O$. The join of $M$ with a resolution over $O$ need not keep $\mathrm{Reg}\, M$ regular, so this is a localized $\mathrm{Fund}_4$, which is the content of (UL).

**Remark 12.19.29 (what the proofs in dimension 3 do).** The literature that we know has no uniformity lemma. It proves the statement for pairs directly.

1. Cutkosky's Theorem 15.1 (Theorem 12.6.6) gives $P(N_{V_1})$ in full for each pair, with $k$ algebraically closed and $\dim = 3$. Take for $N$ the valuations with residue field $k$ and a regular center on $V_0$ or $V_1$, and let $W$ be the model of the theorem, with $f \colon W \to V_0$ and $g \colon W \to V_1$. Each closed point of the open set $f^{-1}(\mathrm{Reg}\, V_0) \cup g^{-1}(\mathrm{Reg}\, V_1)$ is the center of a valuation with residue field $k$ (Lemma 12.6.8, part 3), and this valuation is in $N$, so the point is regular. The set $\mathrm{Sing}\, W$ is closed, and $W$ is of finite type over $k$, so each nonempty locally closed subset of $W$ has a closed point of $W$. So the whole open set is regular. By the analogue of Theorem 12.19.11 in dimension 3, each valuation with a regular center on some model is in $\mathcal{G}(K)$. With Theorems 12.6.10 and 12.6.11, $\mathcal{G}(K) = \operatorname{ZR}(K/k)$ in dimension 3, given local uniformization for the valuations with residue field $k$. Local uniformization enters only through quasi-compactness.
2. The inputs in dimension 3 are these. In [Cut09], the proof of Theorem 15.1 uses principalization (Theorem 12.6.3, [Cut09, Theorem 1.3]) three times: for $W_0 \to U_0$ with $U_0 = \mathrm{Reg}\, V_0$, for $W_1 \to U_1$, which gives $V_3$, and for $W_2 \to \tilde U_2$, which is an isomorphism away from the fundamental locus of $\tilde U_2 \dashrightarrow V_3$. It also uses the unique direct factorization of a birational extension of regular local rings of dimension 2 by quadratic transforms [Abh56, Theorem 3], and the count of dimensions that makes the fundamental locus have dimension at most 1.
3. In dimension 4 these inputs fail or are open. Direct factorization by monoidal transforms fails for regular local rings of dimension 3: $\mathrm{Fac}_3$ is false (Corollary 3.24.18), and Claim A fails on the toric pair of Construction 3.24.19 (Theorem 3.24.20). So the argument of uniqueness at the generic points of the components of the fundamental locus has no analogue at the components of dimension at most 1. At the components of dimension 2, the local rings at their generic points have dimension 2, and [Abh56] still applies there. Section 3.70 finds the surface $S_{13}$ in the fundamental locus, and principalization in dimension 4 is the kernel K1.
4. Piltant states the patching as a set of axioms [Pil]. We read them in the account of F. Cano, C. Roche and M. Spivakovsky, Reduction of singularities of three-dimensional line foliations, arXiv:1009.1348, Part III. There the axioms are stated for $k$ algebraically closed of characteristic 0, and the account says that Piltant's result is more general. Axiom V is plain local uniformization. Our reading is that the uniformity comes from the patching of pairs, which Piltant builds from Axioms III and IV. This is an inference from the axioms: we have not checked Piltant's proof. Axiom I, the locality, is Step 2 of the proof of Theorem 12.19.22 in another form.

Lean: none.

Status: a reading of [Cut09] and of the account of Piltant's axioms, with the argument of part 1 proved here. Piltant's proof is not checked.

**Remark 12.19.30 (local homogeneity).** Let $k$ be algebraically closed, let $x$ be a regular closed point of a model $X$, and put $R = \mathcal{O}_{X,x}$, with completion $\hat R \cong k[[x_1, \dots, x_4]]$. Let $I \subseteq R$ be an ideal that is primary to the maximal ideal $\mathfrak{m}$.

1. The map $R \to \hat R$ is flat, so blowup commutes with the base change: $\mathrm{Bl}_I \operatorname{Spec} R \times_R \hat R = \mathrm{Bl}_{I \hat R} \operatorname{Spec} \hat R$. The fiber over $x$ is $\operatorname{Proj} \bigoplus_n I^n/\mathfrak{m} I^n$, and $I^n/\mathfrak{m} I^n = I^n \hat R/\hat{\mathfrak{m}} I^n \hat R$, because these modules have finite length. So the two fibers over $x$ are the same.
2. The ring $R$ is excellent, so $R \to \hat R$ is a regular morphism, and so is its base change to the blowup. At a point of the fiber over $x$ the two local rings are related by a flat local map with regular fibers. So one is regular if and only if the other is [Mat, Theorem 23.7], and the same holds for normality [Mat, Theorem 23.9].
3. Each $\hat{\mathfrak{m}}$-primary ideal of $\hat R$ is $J \hat R$ for an $\mathfrak{m}$-primary ideal $J$ of $R$, because $R/\mathfrak{m}^N = \hat R/\hat{\mathfrak{m}}^N$.

So for the blowups of $\mathfrak{m}$-primary ideals, the fiber over $x$ and its regular locus depend only on the pair $(\hat R, I \hat R)$, with $\hat R \cong k[[x_1, \dots, x_4]]$, and this local problem is the same for every $K$. For ideals that are not $\mathfrak{m}$-primary this needs an approximation argument, which we do not give. Proposition 12.19.28 concerns all normal modifications of $O$, whose centers need not be $\mathfrak{m}$-primary at $x$. So this remark does not prove (UL) for any $K$. $P(c^{-1}(O))$ also needs the points of $O$ that are not closed, and the patching of the converse of Proposition 12.19.28.

Lean: none.

Status: the statement is proved here. Its use for (UL) is open [O].

**Problem 12.19.31 (open problems on the uniformity lemma).**

1. Decide Theorem 12.19.22 over a finite field $k$. Remark 12.19.23, part 5, shows that the method of automorphisms fails for some open sets. One option is to use automorphisms of $\mathbb{A}^4$ that are not affine, together with a base change argument.
2. Recover regular preservation in Proposition 12.19.27. A first test is a Galois extension $K/F$ of degree prime to $p$. A positive answer for each étale chart would bring (UL) for $K$, with $k$ perfect and infinite, close to $\mathrm{Res}^{\rm w}$ for rational 4-folds.
3. Piltant's axioms in dimension 4. Is there a form of the axioms in each dimension? Is Axiom IV, with the regular locus in place of Piltant's set of good points, the same as K1? What replaces Axiom III?
4. For a general $K$, does $\mathcal{G}(K) \supseteq \{\text{divisorial valuations}\}$ give $\mathcal{G}(K) = \operatorname{ZR}(K/k)$? Does the converse of Proposition 12.19.28 hold?

Lean: none.

Status: open.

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
