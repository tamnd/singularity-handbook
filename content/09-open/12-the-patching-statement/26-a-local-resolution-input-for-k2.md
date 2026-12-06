---
title: A local resolution input for K2
nodes: [SG000000BQ, SG000000C1, SG000000C5, SG000000C9, SG000000CC]
sources: [Har, Liu, Mat, CLS, EGA4, SGA2, Fos73, Lip69, BR19, Ber17, Hir64, CP08, CP09, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A local resolution input for K2

Section 12.23 proved a new case of K2. Fix a choice in Step 2 of Construction 12.7.11. If no connected component of the non-isomorphism locus $Z_\alpha$ meets $\alpha(B)$ and has a closure in $V_1$ that meets $\alpha(L)$, then (A$^{\rm w}$) holds for every output of Step 3 (Theorem 12.23.6). Problem 12.23.28 asks, in items 2 and 3, whether the freedom in Step 2 can always remove the configuration that this theorem excludes, and what a triple must look like if it cannot. This section studies these two questions.

It does four things.

First, it names the resolution input that removes the configuration. Call the components of $Z_\alpha$ that meet $\alpha(B)$ and reach $\alpha(L)$ the bad components, and call the points of $B$ over them $B^{\rm bad}$. A resolution of the points of $B^{\rm bad}$ with an isomorphism clause, called (RB), removes the configuration (Theorem 12.26.6). A weaker input on the open set $A_a$ of $V_2$ over the bad part, called (RB$_A$), and its weak form (RB$_A^{\rm w}$), give K2 under K1 (Proposition 12.26.18 and Corollary 12.26.19). These inputs suffice. We do not know that they are necessary.

Second, it shows three obstructions to getting (RB$_A^{\rm w}$) from K1 used as a black box. Every output of Step 3 can be spoiled by more blowups (Proposition 12.26.26). Strong principalization on $U_a$ does not reach (RB$_A^{\rm w}$) in Example 12.8.14 (Proposition 12.26.28). A reduction to a regular model needs exceptional divisors that stay away from $L$ (Lemma 12.26.25).

Third, it gives an explicit test triple that is not toric at its bad points, even formally (Lemma 12.26.31 and Propositions 12.26.32 to 12.26.36). It has the bad configuration for every standard choice in Step 2, and one point blowup at each of its two bad points removes it. So it is not a counterexample to anything. It shows where each route works and where it fails.

Fourth, it studies the choices in more detail. Preliminary modifications of $V_0$ and $V_1$ are allowed (Lemma 12.26.39). An agreement lemma (Lemma 12.26.43) and the embedded resolution of surfaces of Cossart, Jannsen and Saito give K2 under K1 when the bad points are of surface type (Theorem 12.26.45). This covers the bad points of the form $e T = g$ (Corollary 12.26.46). A variant of the test triple has bad points that are not of this form for any choice (Example 12.26.48 and Proposition 12.26.49), and the general statement reduces to a local statement $\mathrm{H}_{\rm iso}$ on isolated 4-fold singular points (Proposition 12.26.51). The section ends with what stays open (Problem 12.26.52).

### Conventions

We keep the notation of Construction 12.7.11 and of Section 12.23. The field $k$ is algebraically closed of characteristic $p \ge 0$, except where we say otherwise, and $(V_0, V_1, N)$ is a triple as in Definition 12.6.1, with $U_i = \mathrm{Reg}\, V_i$. For a choice in Step 2 we write $\pi \colon V_2 \to V_0$, $\alpha \colon V_2 \to V_1$, $U_2 = \mathrm{Reg}\, V_2$, $A = \alpha^{-1}(U_1)$, $B = A \setminus U_2$, $\Phi$ for the fundamental locus of $V_2 \dashrightarrow V_3$, and $L = \alpha^{-1}(\mathrm{Sing}\, V_1) \cap \pi^{-1}(U_0)$ (Lemma 3.67.2). We write $Z_\alpha$ for the non-isomorphism locus of $\alpha$ over $U_1$ (Proposition 12.23.3) and $A^\circ = \alpha^{-1}(U_1 \setminus Z_\alpha)$. The join of Step 1 is $\Gamma = \mathrm{Bl}_I V_0$, with projections $p_0 \colon \Gamma \to V_0$ and $p_1 \colon \Gamma \to V_1$. We write $I|_{U_0} = \mathcal{O}(-D) I'$ as in Lemma 12.7.9. The text of Step 3 calls $\alpha^{-1}(U_1)$ by the letter $Z$, and we call it $A$, as in Section 12.23. A *choice in Step 2* is a choice in the standard sense or in the wide sense (Definition 12.23.2). Where the difference matters, we say which one. A *Construction pair* is a pair that Steps 2 and 3 produce from a choice in Step 2. Its existence is conditional on K1, and a statement about a given pair does not use K1 again. Lemma 12.26.1, Definitions 12.26.3 and 12.26.5, Lemmas 12.26.4, 12.26.20 and 12.26.43, Proposition 12.26.18 and Corollary 12.26.19 hold over any field $k$, with $\mathrm{K1}(k)$ of Definition 12.13.15, part 2, in place of K1. Their proofs use the field only through K1 and through [Har, Chapter II, Theorem 7.17], which Corollary 12.32.14 replaces, and through results of Sections 12.16, 12.20 and 12.23 that hold over any field (Section 12.42). For toric varieties we write $\Lambda$ for the lattice of one-parameter subgroups and $\mathbb{T}$ for the torus, because $N$ is the set of valuations and $T$ is a coordinate below.

### Step 2 outputs and the set $Z_\alpha$

**Lemma 12.26.1 (the outputs of Step 2 in the wide sense).** Let $V$ be a normal projective model of $K$.

1. $V$ is the model $V_2$ of some choice in Step 2 in the wide sense if and only if $V$ dominates $V_0$ and $V_1$, and the restriction $V_{U_0} \to U_0$ of $V \to V_0$ is an output of K1 for $I|_{U_0}$.
2. Let $V_2$ come from a choice in Step 2, and let $h \colon Y \to V_2$ be a projective birational morphism with $Y$ normal. Then $Y$ is the model of some choice in Step 2 in the wide sense if and only if $Y$ is regular over $U_0$ and $h$ is an isomorphism over $\pi^{-1}(U_0 \setminus V(I'))$. In particular this holds if $h$ is an isomorphism over $\pi^{-1}(U_0)$.

Lean: none.

Status: proved here.

*Proof.* (1) If $V = V_2$, then $V$ dominates $\Gamma$, so it dominates $V_0$ and $V_1$, and $V_{U_0} = \pi^{-1}(U_0) \cong W_0$ is the output of K1 (Construction 12.7.11, Step 2). Conversely, let $V$ dominate $V_0$ and $V_1$. The morphism $V \to V_0 \times V_1$ maps the generic point into the graph of $V_0 \dashrightarrow V_1$, and $V$ is integral, so it factors through the closure $\Gamma$ of the graph with its reduced structure (Proposition 12.2.19). Over a field that is not perfect the product $V_0 \times_k V_1$ need not be reduced, and this is why we take the reduced structure. So $V$ dominates $\Gamma$. The morphism $\varphi \colon V \to V_0$ is a birational morphism of projective varieties, so it is projective [Har, Chapter II, Exercise 4.9], and $V \cong \mathrm{Bl}_M V_0$ for a coherent ideal $M$ (Corollary 12.32.14, which is [Har, Chapter II, Theorem 7.17] over any field). Blowups commute with restriction to open sets, so $V_{U_0} = \mathrm{Bl}_{M|_{U_0}} U_0$. It is an output of K1 by hypothesis, so Step 2 may take $W_0 = V_{U_0}$, $J = M|_{U_0}$ and $J' = M$. Then $X_1 = \mathrm{Bl}_M V_0 = V$. The ideal $I \mathcal{O}_\Gamma$ is invertible, and $V \to \Gamma$ is dominant with $V$ integral, so $I \mathcal{O}_V$ is invertible. So $\mathrm{Bl}_{I \mathcal{O}_{X_1}} X_1 = V$, which is normal, and $V_2 = V$.

(2) $Y$ dominates $V_2$, so it dominates $V_0$ and $V_1$, and it is projective. The map $Y_{U_0} \to U_0$ is projective and birational, and $I \mathcal{O}_Y$ is invertible because $I \mathcal{O}_{V_2}$ is invertible. The output $W_0 \to U_0$ of K1 is an isomorphism over $U_0 \setminus V(I')$. So $Y_{U_0} \to U_0$ is an isomorphism over this set exactly when $h$ is an isomorphism over its preimage. So $Y_{U_0} \to U_0$ satisfies the conditions of Definition 12.7.10, part 1, exactly under the stated hypothesis, and part 1 applies. $\square$

So Step 1 adds no freedom. The join $\Gamma$ is fixed by the triple, and the condition of K1 depends on $I$ only through the set $V(I')$ and through the condition that $V$ dominates $\Gamma$.

**Lemma 12.26.2 (the part of $Z_\alpha$ fixed by the triple).** Let $O_\Gamma$ be the union of the open sets $O \subseteq U_1$ over which $p_1 \colon \Gamma \to V_1$ is an isomorphism, and put $Z_\Gamma = U_1 \setminus O_\Gamma$. Then $Z_\Gamma \subseteq Z_\alpha$ for every choice in Step 2.

Lean: none.

Status: proved here.

*Proof.* Let $\alpha$ be an isomorphism over an open set $O \subseteq U_1$, and write $\alpha = p_1 \circ \varpi$ with $\varpi \colon V_2 \to \Gamma$. Then $s = \varpi \circ (\alpha|_{\alpha^{-1}(O)})^{-1}$ is a section of $p_1$ over $O$. A section of a separated morphism is a closed immersion [Har, Chapter II, Exercise 4.8]. Its image is closed and contains the generic point of the integral scheme $p_1^{-1}(O)$, so it is all of $p_1^{-1}(O)$. A closed immersion onto a reduced scheme is an isomorphism, so $p_1$ is an isomorphism over $O$, and $O \subseteq O_\Gamma$. By Proposition 12.23.3, $Z_\alpha$ is the complement of the union of these $O$, so $Z_\Gamma \subseteq Z_\alpha$. $\square$

**Definition 12.26.3 (bad components).** Fix a choice in Step 2. The closed set $Z_\alpha$ of $U_1$ is Noetherian, so it has finitely many connected components, and each is open and closed in $Z_\alpha$. A connected component $Z^c$ of $Z_\alpha$ is *L-reaching* if its closure in $V_1$ meets $\alpha(L)$. It is *bad* if it is L-reaching and meets $\alpha(B)$. We put:

- $Z^{\rm L}$, $Z^{\rm bad}$ and $Z^{\rm good}$ for the union of the L-reaching components, of the bad components, and of the components that are not bad;
- $U_a = U_1 \setminus Z^{\rm good}$, $U_b = U_1 \setminus Z^{\rm bad}$, $A_a = \alpha^{-1}(U_a)$ and $A_b = \alpha^{-1}(U_b)$;
- $B^{\rm bad} = B \cap \alpha^{-1}(Z^{\rm bad})$ and $\mathrm{Reg}\, A_a = A_a \cap U_2$;
- $Z_\Gamma^{\rm L}$ for the union of the connected components of $Z_\Gamma$ whose closure in $V_1$ meets $\alpha(L)$.

The *configuration* of Theorem 12.23.6 is the condition $Z^{\rm bad} \ne \emptyset$.

Lean: none.

Status: definition.

**Lemma 12.26.4 (bookkeeping).** Fix a choice in Step 2.

1. $Z^{\rm L}$, $Z^{\rm bad}$, $Z^{\rm good}$ and $Z_\Gamma^{\rm L}$ are closed in $U_1$, and $Z^{\rm bad} \cap Z^{\rm good} = \emptyset$.
2. $U_a$ and $U_b$ are open, $U_a \cup U_b = U_1$, and $U_a \cap U_b = U_1 \setminus Z_\alpha$.
3. $B^{\rm bad}$ is closed in $A$, and it is open and closed in $B$. Also $B \cap A_a = B^{\rm bad}$, so $\mathrm{Reg}\, A_a = A_a \setminus B^{\rm bad}$.
4. $A^\circ \subseteq \mathrm{Reg}\, A_a$, and $A_a \setminus A^\circ = \alpha^{-1}(Z^{\rm bad})$.
5. $Z_\Gamma^{\rm L} \subseteq Z^{\rm L}$. So, if $Z^{\rm bad} = \emptyset$, then $V_2$ is regular at each point of $\alpha^{-1}(Z_\Gamma^{\rm L})$.

Lean: none.

Status: proved here.

*Proof.* (1) Each component of $Z_\alpha$ is closed in $U_1$, and a finite union of closed sets is closed. The same holds for $Z_\Gamma$, which is closed in $U_1$ because $O_\Gamma$ is open. Distinct components are disjoint. (2) This follows from part 1 and $Z_\alpha = Z^{\rm bad} \sqcup Z^{\rm good}$. (3) $B = A \setminus U_2$ is closed in $A$, and $\alpha^{-1}(Z^{\rm bad})$ is closed in $A$, so $B^{\rm bad}$ is closed in $A$. By Lemma 12.23.5, part 1, $B \subseteq \alpha^{-1}(Z_\alpha)$, so $B$ is the disjoint union of the closed sets $B^{\rm bad}$ and $B \cap \alpha^{-1}(Z^{\rm good})$. So $B^{\rm bad}$ is open and closed in $B$. Also $B \cap A_a = B \cap \alpha^{-1}(Z_\alpha \setminus Z^{\rm good}) = B^{\rm bad}$. (4) $\alpha(A^\circ) \subseteq U_1 \setminus Z_\alpha \subseteq U_a$, and $A^\circ \subseteq U_2$ by Lemma 12.23.5, part 1. The second claim holds because $U_a \setminus (U_1 \setminus Z_\alpha) = Z^{\rm bad}$. (5) A connected component $C$ of $Z_\Gamma$ is a connected subset of $Z_\alpha$ (Lemma 12.26.2), so it lies in one component $Z^c$ of $Z_\alpha$, and the closure of $C$ lies in the closure of $Z^c$. If $Z^{\rm bad} = \emptyset$, then no point of $B$ lies over $Z^{\rm L}$, and a point of $A$ outside $B$ is regular. $\square$

### Removal of the configuration by Step 2

**Definition 12.26.5 (three resolution inputs).** Fix a choice in Step 2.

- (RB): there is a normal projective model $Y$ with a projective birational morphism $h \colon Y \to V_2$ that is an isomorphism over the open set $\pi^{-1}(U_0) \cup (A \setminus B^{\rm bad})$, such that $Y$ is regular at every point of $h^{-1}(B^{\rm bad})$.
- (RB$_A$): there is a projective birational morphism $f_a \colon W_a \to A_a$ with $W_a$ regular that is an isomorphism over $\mathrm{Reg}\, A_a$.
- (RB$_A^{\rm w}$): there are an open set $O \subseteq V_2$ with $L \subseteq O$ and a projective birational morphism $f_a \colon W_a \to A_a$ with $W_a$ regular that is an isomorphism over $A^\circ \cup (A_a \cap O)$.

Lean: none.

Status: definition.

The set $\pi^{-1}(U_0) \cup (A \setminus B^{\rm bad})$ is open, because $A \setminus B^{\rm bad}$ is open in the open set $A$ (Lemma 12.26.4, part 3).

**Theorem 12.26.6 (removal by a local resolution).** Fix a choice in Step 2, and assume (RB) for it, with $h \colon Y \to V_2$. Then:

1. $Y$ is the model of a choice in Step 2 in the wide sense, with $\pi_Y = \pi \circ h$ and $\alpha_Y = \alpha \circ h$;
2. $Z_{\alpha_Y} = Z_\alpha$;
3. $\alpha_Y(B_Y) = \alpha(B \setminus B^{\rm bad})$ and $\alpha_Y(L_Y) = \alpha(L)$;
4. $Y$ has no bad component.

So every Construction pair with this $Y$ satisfies (A$^{\rm w}$), and if K1 holds, K2 in the wide sense holds for the triple.

Lean: none.

Status: proved here. The existence of Construction pairs with $Y$ is conditional on K1.

*Proof.* (1) $h$ is an isomorphism over $\pi^{-1}(U_0)$, so Lemma 12.26.1, part 2, applies.

(2) Let $\alpha$ be an isomorphism over an open set $O \subseteq U_1$. Then $\alpha^{-1}(O) \subseteq A^\circ \subseteq A \setminus B$ (Lemma 12.23.5, part 1), so $h$ is an isomorphism over $\alpha^{-1}(O)$, and $\alpha_Y$ is an isomorphism over $O$. Conversely, let $\alpha_Y$ be an isomorphism over $O$. Then $h \circ (\alpha_Y|_{\alpha_Y^{-1}(O)})^{-1}$ is a section of $\alpha$ over $O$, and the argument of Lemma 12.26.2 shows that $\alpha$ is an isomorphism over $O$. By Proposition 12.23.3, $Z_{\alpha_Y} = Z_\alpha$. So the two sets have the same connected components.

(3) $A_Y = \alpha_Y^{-1}(U_1) = h^{-1}(A)$. Over $A \setminus B^{\rm bad}$, $h$ is an isomorphism, so the singular points of $Y$ there are the preimages of the points of $B \setminus B^{\rm bad}$. Over $B^{\rm bad}$, $Y$ is regular. So $B_Y = h^{-1}(B \setminus B^{\rm bad})$ and $\alpha_Y(B_Y) = \alpha(B \setminus B^{\rm bad})$. By Lemma 12.23.5, part 4, $\alpha_Y(L_Y) = \alpha(L)$.

(4) Let $Z^c$ be a component of $Z_{\alpha_Y} = Z_\alpha$ that is L-reaching and meets $\alpha_Y(B_Y) = \alpha(B \setminus B^{\rm bad})$. Then $Z^c$ meets $\alpha(B)$, so it is a bad component for $V_2$, and $Z^c \subseteq Z^{\rm bad}$. But no point of $B \setminus B^{\rm bad}$ lies over $Z^{\rm bad}$. This is a contradiction.

By part 4, the hypothesis of Theorem 12.23.6 holds for $Y$. That theorem holds for choices in the wide sense (Definition 12.23.2), and it gives the last claims. $\square$

**Remark 12.26.7 (sufficient, not known to be necessary).** Theorem 12.26.6 shows that the removal of the configuration suffices for K2 under K1. The removal is not known to be necessary for K2: the criterion of Theorem 12.23.6 is sufficient and not necessary (Proposition 12.23.8, part 3), and Proposition 12.26.18 below gives K2 from the weaker input (RB$_A$). The statement "some choice in Step 2 has no bad component if and only if (RB) holds for some choice" is true, but it is a tautology: if $Z^{\rm bad} = \emptyset$, then $B^{\rm bad} = \emptyset$, and $h = \mathrm{id}$ satisfies (RB).

Lean: none.

Status: a remark.

**Corollary 12.26.8 (finitely many bad points).** Fix a choice in Step 2 with $B^{\rm bad} = \{q_1, \dots, q_r\}$ finite. Assume that for each $j$ there is a finite composite of blowups of $\operatorname{Spec} \hat{\mathcal{O}}_{V_2, q_j}$ with centers over the closed point that is regular at each point over the closed point. Then (RB) holds for this choice.

Lean: none.

Status: proved here.

*Proof.* Each $q_j$ is closed in $A$, which is open in the variety $V_2$, so $q_j$ is a closed point of $V_2$. Lemma 12.16.34, part 4, with $X = V_2$ and $T_j = \{q_j\}$, gives a coherent ideal $\mathcal{K}_b$ with $V(\mathcal{K}_b) \subseteq B^{\rm bad}$ such that $\mathrm{Bl}_{\mathcal{K}_b} V_2$ is regular at the points over the $q_j$ and the blowup is an isomorphism over $V_2 \setminus B^{\rm bad}$. By part 3 of that lemma it is a projective variety over $V_2$. Let $Y$ be its normalization. Normalization is finite, so $Y$ is projective over $V_2$. It is an isomorphism over the normal locus of the blowup, which contains the points over the $q_j$ and all of the preimage of $V_2 \setminus B^{\rm bad}$. This set contains $\pi^{-1}(U_0) \cup (A \setminus B^{\rm bad})$, by Lemma 12.23.5, part 3. $\square$

**Proposition 12.26.9 (the projective resolution statement removes $B$).** Assume $\mathrm{Res}_4^{\rm iso, pr}(k)$ (the conventions of Section 12.19). Then K1 holds over $k$, and for every triple some choice in Step 2 in the wide sense has $B = \emptyset$. So K2 in the wide sense holds for every triple.

Lean: none.

Status: proved here.

*Proof.* K1. We check the last claim of Corollary 12.16.3. Let $Y$ be a normal quasi-projective 4-fold, a locally closed subvariety of some $\mathbb{P}^M$. Let $\bar Y$ be its closure and $\bar Y^n$ the normalization of $\bar Y$. Then $Y$ is open in $\bar Y$ and normal, so it is an open subset of $\bar Y^n$. $\mathrm{Res}_4^{\rm iso, pr}(k)$ gives a regular $W \to \bar Y^n$, projective and birational, that is an isomorphism over $\mathrm{Reg}\, \bar Y^n$. Its restriction over $Y$ is projective, birational and regular, and it is an isomorphism over $\mathrm{Reg}\, Y$. So Corollary 12.16.3 gives K1.

$B = \emptyset$. By K1, Step 2 has an output $V_2$. $\mathrm{Res}_4^{\rm iso, pr}(k)$ gives a regular $Y \to V_2$, projective and birational, that is an isomorphism over $\mathrm{Reg}\, V_2 \supseteq \pi^{-1}(U_0)$. By Lemma 12.26.1, part 2, $Y$ is the model of a choice in Step 2 in the wide sense. It is regular, so $B_Y = \emptyset$, and Theorem 12.26.6 applies with $h = \mathrm{id}$. $\square$

Compare Theorem 12.19.4, part 4, where K1 and $\mathrm{Res}_4^{\rm iso, pr}(k)$ give the S-form, and Remark 12.20.120, part 3, where $\mathrm{R}^{\rm reg}$ is a special case of $\mathrm{Res}_4^{\rm iso, pr}$.

**Remark 12.26.10 (where no test triple exists).** In characteristic 0, $\mathrm{Res}_4^{\rm iso, pr}(k)$ holds [Hir64], so by Proposition 12.26.9 the configuration can always be removed. In dimension 3 the analogue of $\mathrm{Res}_4^{\rm iso, pr}$ holds in every characteristic [CP08, CP09] (Remark 12.23.26), so the analogous configuration can always be removed there. Toric triples are not test triples (Proposition 12.23.25). A triple in characteristic $p$ for which the configuration is present for every choice in Step 2 would disprove $\mathrm{Res}_4^{\rm iso, pr}(k)$. It would not disprove Target T8, whose conclusion is a resolution with no isomorphism clause.

Lean: none.

Status: a remark.

**Proposition 12.26.11 (the shape of a test triple).** Assume that for every choice in Step 2 in the wide sense the configuration is present. Then for every such choice:

1. $B^{\rm bad} \ne \emptyset$, and (RB) fails;
2. if $B^{\rm bad}$ is finite, some $q \in B^{\rm bad}$ is a closed point of $V_2$ that lies over $\mathrm{Sing}\, V_0$, whose image in $V_1$ is a regular point on an L-reaching component of $Z_\alpha$, and such that $\operatorname{Spec} \hat{\mathcal{O}}_{V_2, q}$ has no resolution by a finite composite of blowups over its closed point;
3. $\mathrm{Res}_4^{\rm iso, pr}(k)$ fails.

Lean: none.

Status: proved here.

*Proof.* (1) A bad component meets $\alpha(B)$, so $B^{\rm bad} \ne \emptyset$. If (RB) held, Theorem 12.26.6 would give a choice in the wide sense with no bad component. (2) Corollary 12.26.8 and part 1 give a point $q$ with no such resolution. It lies over $\mathrm{Sing}\, V_0$ by Lemma 12.23.5, part 3, and over $Z^{\rm bad} \subseteq Z^{\rm L}$ by definition. (3) Proposition 12.26.9. $\square$

The existence of such a point $q$ is the local problem of Remark (4) after Corollary 12.16.35. It is open, but it is a problem of resolution, not of patching.

**Remark 12.26.12 ($\mathrm{Fund}_4$ with one isomorphism clause).** Let $Y$ be a $\mathrm{Fund}_4$ model of $(V_0, V_1)$ for the largest set $N$. Each point $y$ of $Y$ over $U_0$ is the center of a valuation whose center on $V_0$ is regular, so $Y$ is regular at $y$. In the same way $Y$ is regular over $U_1$. Suppose that $Y \to V_0$ is an isomorphism over $U_0 \setminus V(I')$. Then $Y$ dominates $\Gamma$, and Lemma 12.26.1, part 1, shows that $Y$ is the model of a choice in Step 2 in the wide sense. It is regular over $U_1$, so $B_Y = \emptyset$. Then $W_1 = A_Y$ with $\tau = \mathrm{id}$ is a valid output of Step 3 with no use of K1 (Lemma 12.23.4), $\Phi \cap A_Y = \emptyset$ (Proposition 12.20.1, part 2), and (A$^{\rm w}$) holds (Theorem 12.20.3). So $\mathrm{Fund}_4$ with this one isomorphism clause gives K2 in the wide sense. A bare $\mathrm{Fund}_4$ model need not satisfy the clause (Proposition 12.23.18). We do not know whether $\mathrm{Fund}_4$ models can always be chosen with it.

Lean: none.

Status: a remark. The implication is proved in the remark.

### Extra K1 steps and preliminary blowups

K1 acts on regular 4-folds. By Corollary 12.16.3 it is equivalent to a resolution statement with an isomorphism clause over a regular base. The next proposition shows what this gives on $V_2$, and where it stops.

**Proposition 12.26.13 (the K1 surgery and its obstruction).** Assume K1. Fix a choice in Step 2, and let $Z \subseteq Z_\alpha$ be a union of connected components, with closure $\bar Z$ in $V_1$. Put $U = U_1 \setminus (Z_\alpha \setminus Z)$, an open set. Corollary 12.16.3, statement 2, applied to $\alpha^{-1}(U) \to U$ with $G = Z$, gives a regular $W \to \alpha^{-1}(U)$ that is an isomorphism over $\alpha^{-1}(U \setminus Z)$. Write $W = \mathrm{Bl}_H U$ with $V(H) \subseteq Z$ (Lemma 12.7.6), and let $H' = H^\sharp + I_{\bar Z}^n$ be the extension of Lemma 12.7.7, part 2. Let $V_2^Z$ be the normalization of $\mathrm{Bl}_{H' \mathcal{O}_{V_2}} V_2$. Then:

1. $V_2^Z \to V_2$ is an isomorphism over $V_2 \setminus \alpha^{-1}(\bar Z)$, and $V_2^Z$ is regular at every point over $U$;
2. if $\pi^{-1}(U_0) \cap \alpha^{-1}(\bar Z) = \emptyset$, then $V_2^Z$ is the model of a choice in Step 2 in the wide sense, and it has no singular point over $Z$;
3. if $Z$ contains an L-reaching component, then $L \cap \alpha^{-1}(\bar Z) \ne \emptyset$, so the hypothesis of part 2 fails. This happens whenever $Z$ contains a bad component.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* (1) $H' = \mathcal{O}$ off $\bar Z$, so the blowup is an isomorphism over $V_2 \setminus \alpha^{-1}(\bar Z)$, where $V_2$ is normal. Over $U$ we have $\alpha^{-1}(U) = \mathrm{Bl}_{\mathcal{K}} U$. The blowup of $H \mathcal{O}$ on $\mathrm{Bl}_{\mathcal{K}} U$ is $\mathrm{Bl}_{H \mathcal{K}} U$, and this is $\mathrm{Bl}_{\mathcal{K} \mathcal{O}_W} W = W$, because $\mathcal{K} \mathcal{O}_W$ is invertible ($W$ dominates $\alpha^{-1}(U)$). $W$ is regular, so the normalization does nothing there. (2) By part 1, $V_2^Z \to V_2$ is an isomorphism over $\pi^{-1}(U_0)$, so Lemma 12.26.1, part 2, applies. (3) Take an L-reaching component $Z^c \subseteq Z$ and a point $p \in \bar Z^c \cap \alpha(L)$. Then $p = \alpha(l)$ with $l \in L$, and $l \in \alpha^{-1}(\bar Z)$. $\square$

**Remark 12.26.14 (the converse of part 3 fails, and case (R)).** The hypothesis of Proposition 12.26.13, part 2, can fail when $Z$ contains no L-reaching component. Take $V_1 = \mathbb{P}^4$ and $V_0 = \mathrm{Bl}_x \mathbb{P}^4$ for a closed point $x$. Then $\Gamma = V_0$, the choice $J = \mathcal{O}$ gives $V_2 = V_0$, $Z_\alpha = \{x\}$, and $L = \emptyset$, because $V_1$ is regular. But $\alpha^{-1}(x)$ is the exceptional divisor, which lies in $\pi^{-1}(U_0) = V_2$. So part 3 holds whenever $Z$ contains an L-reaching component, and not only then. Section 12.22 proves K1 in the strong form for the ideals of case (R) for every $p \ge 7$ (Theorem 12.22.36), and Theorem 12.25.18 extends this. These are instances of K1. They can supply the model $W$ of Proposition 12.26.13 when the ideal of Step 3 has this local form, but they do not change part 3, which is about the extension $H'$. The points of $B^{\rm bad}$ are singular points of a 4-fold, and (RB) asks to resolve them with an isomorphism clause. So case (R) gives no input to (RB).

Lean: none.

Status: a remark. The example is checked in the remark.

*Preliminary blowups.* Let $\rho_0 \colon V_0' \to V_0$ (resp. $\rho_1 \colon V_1' \to V_1$) be a composite of blowups along regular centers that are closed in the current model and lie over $U_0$ (resp. $U_1$). Then $\rho_i$ is an isomorphism over a neighbourhood of $\mathrm{Sing}\, V_i$, and $V_i'$ is regular over $U_i$. By Lemma 12.26.39 below, $\mathrm{Fund}_4$ for the new triple gives $\mathrm{Fund}_4$ for the old one. If $\rho_1$ is applied, then $\alpha(L)$ for the new triple is $\rho_1^{-1}(\alpha(L))$, which $\rho_1$ maps bijectively onto $\alpha(L)$. The next two lemmas say what such blowups can do to the configuration.

**Lemma 12.26.15 (blowups of $V_0$ do not shrink $Z_\Gamma$).** In the setting above, $Z_\Gamma(V_0', V_1) \supseteq Z_\Gamma(V_0, V_1)$.

Lean: none.

Status: proved here.

*Proof.* Let the projection $\Gamma' \to V_1$ of the join of $V_0'$ and $V_1$ be an isomorphism over an open set $O \subseteq U_1$. Then $V_1 \dashrightarrow V_0'$ is a morphism on $O$, so $V_1 \dashrightarrow V_0$ is a morphism on $O$, the composite with $\rho_0$. So the join of $O$ and $V_0$ is the graph of this morphism, and its projection to $O$ is an isomorphism (Lemma 12.2.20). So $O \subseteq O_\Gamma$. $\square$

**Example 12.26.16 (blowups of $V_1$ can split $Z_\Gamma$).** This is a local model on $\mathbb{A}^4$, not a triple. Let $x, y, z, w$ be coordinates, $C_a = V(y, z, w)$, $C_b = V(x, z, w)$ and $\mathfrak{a} = (y, z, w)(x, z, w)$. For a normal source, a rational map to a blowup is defined at a point if and only if the pullback of the ideal is invertible there. So $\mathbb{A}^4 \dashrightarrow \mathrm{Bl}_{\mathfrak{a}} \mathbb{A}^4$ is undefined exactly on $V(\mathfrak{a}) = C_a \cup C_b$, which is connected through the origin. Let $\rho \colon V' \to \mathbb{A}^4$ be the blowup of the origin, with exceptional divisor $E$. In the chart $x = e$, $y = e y'$, $z = e z'$, $w = e w'$, we get $\mathfrak{a} \mathcal{O} = e^2 (y', z', w')(1, z', w') = e^2 (y', z', w')$. In the chart for $y$ we get $e^2 (x', z', w')$, by symmetry. In the charts for $z$ and for $w$ we get $e^2$. So $\mathfrak{a} \mathcal{O}_{V'} = \mathcal{O}(-2E) \cdot I_{C_a'} \cdot I_{C_b'}$, and $V' \dashrightarrow \mathrm{Bl}_{\mathfrak{a}} \mathbb{A}^4$ is undefined exactly on $C_a' \sqcup C_b'$. The strict transforms meet $E$ at the distinct points $[1:0:0:0]$ and $[0:1:0:0]$, so they are disjoint. So a preliminary point blowup can split a connected component of $Z_\Gamma$ at a point where two branches cross.

Lean: none.

Status: proved here.

**Lemma 12.26.17 (irreducible L-reaching pieces survive).** Let $\rho_1$ be as above, and let $D \subseteq Z_\Gamma$ be irreducible and closed in $U_1$, with closure $\bar D$ in $V_1$ meeting $\alpha(L)$. Then no center of $\rho_1$ contains $D$. The strict transform $D'$ of $D$, the closure in $\rho_1^{-1}(U_1)$ of the preimage of $D$ minus the images of the centers, is irreducible, lies in $Z_\Gamma(V_0, V_1')$, satisfies $\rho_1(D') = D$, and has a closure in $V_1'$ that meets $\alpha(L)$ for the new triple.

Lean: none.

Status: proved here.

*Proof.* The image in $V_1$ of each center is closed in $V_1$ and lies in $U_1$, so it does not contain $D$, whose closure meets $\mathrm{Sing}\, V_1$. So $D$ minus these images is dense and open in $D$, and its preimage is isomorphic to it and irreducible. Over $V_1$ minus these images the new join agrees with $\Gamma$, so this preimage lies in the new $Z_\Gamma$, which is closed in $\rho_1^{-1}(U_1)$. So $D'$ lies in it. $\rho_1$ is proper, so $\rho_1(D')$ is closed in $U_1$, contains a dense subset of $D$, and lies in $D$. So $\rho_1(D') = D$. The closure of $D'$ in $V_1'$ maps onto $\bar D$, and $\rho_1$ is an isomorphism near $\mathrm{Sing}\, V_1$. $\square$

So preliminary blowups of $V_1$ along regular centers in $U_1$ can cut a bad component only between its irreducible pieces. They cannot cut one irreducible piece that runs from $\alpha(B)$ to $\alpha(L)$. Lemma 12.26.41 below says the same thing in terms of $Z_\alpha$.

### Proposition R1

**Proposition 12.26.18 (R1: (RB$_A$) gives K2 under K1).** Assume K1. Fix a choice in Step 2, and assume (RB$_A$) for it, with $f_a \colon W_a \to A_a$. Then there is an output $W_1$ of Step 3 such that the Construction pair $(V_2, V_3)$ satisfies (A$^{\rm w}$). So K2 holds for the triple, in the wide sense if the choice is in the wide sense, and Theorem 12.7.13 gives the conclusion of $\mathrm{Fund}_4$ for it.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* Step 1 (the good part). We apply Corollary 12.16.3, statement 2, to $\tau_b = \alpha|_{A_b} \colon A_b \to U_b$ with $G = Z^{\rm good}$. The set $U_b$ is open in $U_1$, so it is a regular quasi-projective 4-fold. $G$ is closed in $U_b$, and it has codimension at least 2, because $Z^{\rm good} \subseteq Z_\alpha = V(\mathcal{K}')$ and $V(\mathcal{K}')$ has codimension at least 2 (Lemma 12.7.9). $A_b$ is a normal variety, as a nonempty open subset of $V_2$. $\tau_b$ is projective and birational, as the restriction of $\alpha$ over an open set. It is an isomorphism over $U_b \setminus Z^{\rm good} = U_1 \setminus Z_\alpha$ (Proposition 12.23.3). So there is a regular $W_b$ with a projective birational morphism $f_b \colon W_b \to A_b$ that is an isomorphism over $\tau_b^{-1}(U_1 \setminus Z_\alpha) = A^\circ$. If $Z^{\rm good} = \emptyset$, then $A_b = A^\circ$, and $W_b = A^\circ$ works.

Step 2 (both pieces are blowups). $W_a$ is regular, so reduced. $f_a$ is birational, so $W_a$ has a dense open subset isomorphic to an open subset of the integral $A_a$, and $W_a$ is irreducible. So $W_a$ is a variety. The composite $W_a \to A_a \to U_a$ is projective [Har, Chapter II, Exercise 4.9]. It is an isomorphism over $U_a \setminus Z^{\rm bad} = U_1 \setminus Z_\alpha$, because $\alpha$ is an isomorphism there and $f_a$ is an isomorphism over $A^\circ \subseteq \mathrm{Reg}\, A_a$ (Lemma 12.26.4, part 4). By Lemma 12.7.6, $W_a \cong \mathrm{Bl}_{J_a} U_a$ with $V(J_a) \subseteq Z^{\rm bad}$. In the same way $W_b \cong \mathrm{Bl}_{J_b} U_b$ with $V(J_b) \subseteq Z^{\rm good}$.

Step 3 (gluing). Lemma 12.16.34, part 1, with $X = U_1$, $T_1 = Z^{\rm bad}$ and $T_2 = Z^{\rm good}$, and one blowup on each side, gives a coherent ideal $J$ on $U_1$ with $V(J) \subseteq Z_\alpha$ such that $W_1 = \mathrm{Bl}_J U_1$ restricts to $W_a$ over $U_a$ and to $W_b$ over $U_b$. $W_1$ is regular, because $W_a$ and $W_b$ cover it, and $W_1 \to U_1$ is projective and birational by part 3 of that lemma. Over $U_a$ take $f_a$, and over $U_b$ take $f_b$. On the overlap over $U_1 \setminus Z_\alpha$ both are the inverse of the isomorphism $A^\circ \to U_1 \setminus Z_\alpha$, composed with the isomorphism to $U_1 \setminus Z_\alpha$. So they agree, and they glue to a morphism $\tau \colon W_1 \to A$ over $U_1$ that is an isomorphism over $A^\circ$. By Lemma 12.23.4, $W_1$ is a valid output of Step 3. Over $U_a$ we have $\tau = f_a$: both are morphisms $W_a \to A$ over $U_1$ that agree on a dense open set, $W_a$ is reduced, and $A$ is separated.

Step 4 (where $\Phi \cap A$ lies). By Step 3 of Construction 12.7.11, $W = \beta^{-1}(U_1) \cong W_1$ and $\gamma_A = \tau$. Over the open set $A_a \setminus B^{\rm bad} = \mathrm{Reg}\, A_a$ of $A$ the morphism $\tau = f_a$ is an isomorphism. By Proposition 12.20.1, part 2, no point of $A_a \setminus B^{\rm bad}$ lies in $\Phi$. By Lemma 12.23.5, part 2, $\Phi \cap A \subseteq \alpha^{-1}(Z_\alpha)$. Put $\Phi_{\rm bad} = \Phi \cap \alpha^{-1}(Z^{\rm bad})$ and $\Phi_{\rm good} = \Phi \cap \alpha^{-1}(Z^{\rm good})$. Then $\Phi \cap A = \Phi_{\rm bad} \sqcup \Phi_{\rm good}$, both sets are closed in $\Phi \cap A$, and $\Phi_{\rm bad} \subseteq B^{\rm bad}$, because $\alpha^{-1}(Z^{\rm bad}) \subseteq A_a$. So each connected component $C$ of $\Phi \cap A$ lies in $\Phi_{\rm bad}$ or in $\Phi_{\rm good}$.

Step 5 (the chain criterion). A Construction pair is admissible (Theorem 12.7.13 and Definition 12.23.2), so Theorem 12.20.3 applies: (A$^{\rm w}$) holds if no connected component $C$ of $\Phi \cap A$ has both $C \cap B \ne \emptyset$ and $\bar C \cap L \ne \emptyset$, with the closure in $V_2$. If $C \subseteq \Phi_{\rm bad}$, then $\bar C \subseteq \overline{B}$, and $\overline{B} \cap L = \emptyset$ (Proposition 12.20.2, part 3). If $C \subseteq \Phi_{\rm good}$, then $\alpha(C)$ is connected and lies in $Z^{\rm good}$, so it lies in one component $Z^c$ of $Z_\alpha$ that is not bad. If $C$ met $B$ and $\bar C$ met $L$, then $Z^c$ would meet $\alpha(B)$, and $\alpha(\bar C) \subseteq \overline{Z^c}$ would meet $\alpha(L)$. Then $Z^c$ would be bad. So (A$^{\rm w}$) holds. K1 gives the pair, so K2 holds for the triple, and Theorem 12.7.13, part 1, gives the conclusion of $\mathrm{Fund}_4$. $\square$

**Corollary 12.26.19 (consequences of R1).** Assume K1, and fix a choice in Step 2.

1. (RB) implies (RB$_A$).
2. $\mathrm{R}^{\rm reg}(k)$ (Definition 12.20.118) implies (RB$_A$).
3. If $B^{\rm bad}$ is finite and each $q \in B^{\rm bad}$ has a finite composite of blowups of $\operatorname{Spec} \hat{\mathcal{O}}_{V_2, q}$, or of $\operatorname{Spec} \mathcal{O}_{V_2, q}$, with centers over the closed point that is regular at the points over the closed point, then (RB$_A$) holds.
4. (RB$_A$) implies (RB$_A^{\rm w}$), with $O = V_2 \setminus \overline{B^{\rm bad}}$. If (RB$_A^{\rm w}$) holds, then the conclusion of Proposition 12.26.18 holds.

In each case K2 holds for the triple.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* (1) $h^{-1}(A_a) \to A_a$ is projective and birational and an isomorphism over $A_a \setminus B^{\rm bad}$. Its source is regular over $B^{\rm bad}$ by (RB), and regular over $A_a \setminus B^{\rm bad}$ because it is isomorphic to it there (Lemma 12.26.4, part 3).

(2) $A_a$ is a normal 4-fold with the projective birational morphism $A_a \to U_a$ onto a regular quasi-projective 4-fold. $\mathrm{R}^{\rm reg}(k)$ gives a regular projective modification that is an isomorphism over $\mathrm{Reg}\, A_a$.

(3) The points of $B^{\rm bad}$ are closed points of the variety $A_a$. Lemma 12.16.34, part 4, with $X = A_a$, gives $\mathrm{Bl}_{\mathcal{K}_b} A_a$, regular at the points over $B^{\rm bad}$ and an isomorphism over $A_a \setminus B^{\rm bad} = \mathrm{Reg}\, A_a$. So it is regular, and it is projective over $A_a$ by part 3 of that lemma.

(4) $O = V_2 \setminus \overline{B^{\rm bad}}$ is open, and it contains $L$ by Proposition 12.20.2, part 3. Also $A^\circ \cup (A_a \cap O) \subseteq A_a \setminus B^{\rm bad} = \mathrm{Reg}\, A_a$. So (RB$_A$) gives (RB$_A^{\rm w}$). Now assume (RB$_A^{\rm w}$). Steps 1 to 3 of the proof of Proposition 12.26.18 use only that $f_a$ is an isomorphism over $A^\circ$. In Step 4, the set $A^\circ \cup (A_a \cap O)$ is open in $A$, and $f_a$ is an isomorphism over it, so $\Phi \cap A_a \subseteq A_a \setminus O$ and $\Phi_{\rm bad} \subseteq A_a \setminus O$. In Step 5, if $C \subseteq \Phi_{\rm bad}$, then $\bar C \subseteq V_2 \setminus O$, which is closed and misses $L$. The case $C \subseteq \Phi_{\rm good}$ is unchanged. $\square$

### The sharper criterion and the case $Q_a = \emptyset$

For a projective birational $f_a \colon W_a \to A_a$, let $N_f \subseteq A_a$ be the set of points over which $f_a$ is not a local isomorphism. It is closed in $A_a$. Put
$$Q_a = \overline{\alpha^{-1}(Z^{\rm bad})} \cap L,$$
with the closure in $V_2$.

**Lemma 12.26.20 (an exact form of (RB$_A^{\rm w}$)).** (RB$_A^{\rm w}$) holds if and only if there is a projective birational $f_a \colon W_a \to A_a$ with $W_a$ regular, $N_f \subseteq \alpha^{-1}(Z^{\rm bad})$ and $\overline{N_f} \cap Q_a = \emptyset$. In particular, if $Q_a = \emptyset$, then (RB$_A^{\rm w}$) asks only for a regular projective modification of $A_a$ that is an isomorphism over $A^\circ$.

Lean: none.

Status: proved here.

*Proof.* If $f_a$ is as in (RB$_A^{\rm w}$), then $N_f$ misses $A^\circ$, so $N_f \subseteq A_a \setminus A^\circ = \alpha^{-1}(Z^{\rm bad})$ (Lemma 12.26.4, part 4). Also $N_f$ misses $O$, so $\overline{N_f} \subseteq V_2 \setminus O$ misses $L \supseteq Q_a$. Conversely, put $O = V_2 \setminus \overline{N_f}$. Since $\overline{N_f} \subseteq \overline{\alpha^{-1}(Z^{\rm bad})}$, we get $\overline{N_f} \cap L \subseteq Q_a$, and this set misses $\overline{N_f}$, so $\overline{N_f} \cap L = \emptyset$ and $L \subseteq O$. The morphism $f_a$ is an isomorphism over $A_a \setminus N_f$, which contains $A^\circ$ and $A_a \cap O$. $\square$

Every regular $W_a$ has $B^{\rm bad} \subseteq N_f$. So (RB$_A^{\rm w}$) asks for a resolution of the points of $B^{\rm bad}$ whose non-isomorphism locus does not come near $Q_a$.

**Lemma 12.26.21 ($V_2$-L-reaching components).** Call a connected component $Z^c$ of $Z_\alpha$ *$V_2$-L-reaching* if $\overline{\alpha^{-1}(Z^c)} \cap L \ne \emptyset$, with the closure in $V_2$.

1. A $V_2$-L-reaching component is L-reaching.
2. $Z^c$ is $V_2$-L-reaching if and only if $\alpha^{-1}(Z^c) \cap \pi^{-1}(U_0)$ is not closed in $\pi^{-1}(U_0)$.

Lean: none.

Status: proved here.

*Proof.* (1) $\alpha(\overline{\alpha^{-1}(Z^c)}) \subseteq \overline{Z^c}$, by continuity. (2) Put $X = \alpha^{-1}(Z^c)$ and $O_0 = \pi^{-1}(U_0)$. $X$ is closed in $A$, so $\bar X \setminus X \subseteq V_2 \setminus A = \alpha^{-1}(\mathrm{Sing}\, V_1)$. Write $X = (X \cap O_0) \cup (X \cap \pi^{-1}(\mathrm{Sing}\, V_0))$. The closure of the second part lies in the closed set $\pi^{-1}(\mathrm{Sing}\, V_0)$, which misses $L \subseteq O_0$. So $\bar X \cap L = \overline{X \cap O_0} \cap L$. The points of $\overline{X \cap O_0} \cap O_0$ that are not in $X$ lie in $\alpha^{-1}(\mathrm{Sing}\, V_1) \cap O_0 = L$, and the points of $L$ are not in $X$. So $\bar X \cap L \ne \emptyset$ if and only if the closure of $X \cap O_0$ in $O_0$ is larger than $X \cap O_0$. $\square$

**Proposition 12.26.22 (the sharper criterion).** Call a connected component of $Z_\alpha$ *sharply bad* if it is $V_2$-L-reaching and meets $\alpha(B)$, and let $Z^{\rm sbad}$ be the union of the sharply bad components.

1. If no component of $Z_\alpha$ is sharply bad, then every Construction pair with this $V_2$ satisfies (A$^{\rm w}$).
2. Proposition 12.26.18 and Corollary 12.26.19, part 4, hold with $Z^{\rm bad}$ replaced by $Z^{\rm sbad}$ in Definition 12.26.3.

Every sharply bad component is bad (Lemma 12.26.21, part 1). So part 1 has a weaker hypothesis than Theorem 12.23.6, and part 2 asks for (RB$_A$) over fewer components.

Lean: none.

Status: proved here, as an implication. The existence of Construction pairs is conditional on K1.

*Proof.* (1) Let $C$ be a connected component of $\Phi \cap A$ with $C \cap B \ne \emptyset$ and $\bar C \cap L \ne \emptyset$. As in the proof of Theorem 12.23.6, $C \subseteq \alpha^{-1}(Z^c)$ for one component $Z^c$ (Lemma 12.23.5, part 2). Then $Z^c$ meets $\alpha(B)$, and $\overline{\alpha^{-1}(Z^c)} \supseteq \bar C$ meets $L$. So $Z^c$ is sharply bad. Theorem 12.20.3 gives (A$^{\rm w}$). (2) In Step 5 of the proof of Proposition 12.26.18 the case $C \subseteq \Phi_{\rm good}$ uses only the argument of part 1. Every other step uses only that $Z^{\rm sbad}$ and its complement in $Z_\alpha$ are unions of components. $\square$

We know no triple in which the two criteria differ.

**Corollary 12.26.23 (the case $Q_a = \emptyset$).** Assume K1, and fix a choice in Step 2. If no bad component is $V_2$-L-reaching, then (RB$_A^{\rm w}$) holds, and K2 holds for the triple.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* Then $Q_a = \emptyset$. Corollary 12.16.3, statement 2, applied to $A_a \to U_a$ with $G = Z^{\rm bad}$, gives a regular projective $W_a \to A_a$ that is an isomorphism over $\alpha^{-1}(U_a \setminus Z^{\rm bad}) = A^\circ$. Lemma 12.26.20 gives (RB$_A^{\rm w}$), and Corollary 12.26.19, part 4, gives K2. K2 also follows directly from Proposition 12.26.22, part 1. $\square$

So (RB$_A^{\rm w}$) has content only when some bad component is $V_2$-L-reaching.

### Three obstructions

**Proposition 12.26.24 (a reduction to K1 through a regular model).** Assume K1. Suppose that there are a regular quasi-projective 4-fold $U'$, a projective birational morphism $\rho \colon A_a \to U'$ and a closed set $G' \subseteq U'$ of codimension at least 2 such that $\rho$ is an isomorphism over $U' \setminus G'$, $\rho^{-1}(G') \subseteq \alpha^{-1}(Z^{\rm bad})$, and $\overline{\rho^{-1}(G')} \cap L = \emptyset$. Then (RB$_A^{\rm w}$) holds.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* Corollary 12.16.3, statement 2, applies to $\rho$, and gives a regular $W_a$ with a projective birational $f_a \colon W_a \to A_a$ that is an isomorphism over $A_a \setminus \rho^{-1}(G')$. This set contains $A_a \setminus \alpha^{-1}(Z^{\rm bad}) = A^\circ$. The set $O = V_2 \setminus \overline{\rho^{-1}(G')}$ is open and contains $L$, and $A_a \cap O \subseteq A_a \setminus \rho^{-1}(G')$. $\square$

The case $U' = U_a$, $\rho = \alpha|_{A_a}$ and $G' = Z^{\rm bad}$ is Corollary 12.26.23.

**Lemma 12.26.25 (purity).** In the setting of Proposition 12.26.24, every point of $B^{\rm bad}$ lies on a prime divisor $D$ of $A_a$ with $D \subseteq \alpha^{-1}(Z^{\rm bad})$ and $\bar D \cap L = \emptyset$.

Lean: none.

Status: proved here, given [EGA4, Corollaire 21.12.12].

*Proof.* Let $\mathrm{Exc}(\rho)$ be the set of points of $A_a$ at which $\rho$ is not a local isomorphism. A point of $B^{\rm bad}$ is singular and $U'$ is regular, so $B^{\rm bad} \subseteq \mathrm{Exc}(\rho)$. By hypothesis $\mathrm{Exc}(\rho) \subseteq \rho^{-1}(G')$. By the purity theorem of van der Waerden, a birational morphism of finite type from an integral scheme to a locally factorial integral scheme has an exceptional set of pure codimension 1 [EGA4, Corollaire 21.12.12]. So $\mathrm{Exc}(\rho)$ is a union of prime divisors of $A_a$. Each lies in $\rho^{-1}(G') \subseteq \alpha^{-1}(Z^{\rm bad})$, and its closure misses $L$. $\square$

**Proposition 12.26.26 (every output of Step 3 can be spoiled).** Fix a choice in Step 2. Assume that there is an irreducible curve $\Delta \subseteq \alpha^{-1}(Z^{\rm bad})$, closed in $A$, with $\Delta \cap B^{\rm bad} \ne \emptyset$ and $\bar\Delta \cap L \ne \emptyset$. Then for each valid output $W_1$ of Step 3 there is a valid output $W_1'$ of Step 3 with a morphism $W_1' \to W_1$ over $A$, such that (A$^{\rm w}$) fails for the pair of $W_1'$.

Lean: none.

Status: proved here.

*Proof.* Let $\tau \colon W_1 \to A$ be the morphism of Step 3. It is proper and birational, so surjective. Let $\eta$ be the generic point of $\Delta$, choose a closed point of the fibre $\tau^{-1}(\eta)$, and let $D_0$ be its closure in $W_1$. Its residue field is finite over $k(\eta)$, so $D_0$ is an irreducible curve, and $\tau(D_0) = \Delta$. Blow up the singular points of $D_0$, then those of its strict transform, and so on. By [Har, Chapter II, Corollary 7.15] each strict transform is the blowup of the previous curve at its singular points. At a singular point the blowup of the maximal ideal of a one-dimensional local domain that is not regular is a finite birational extension that is strictly larger, and all these rings lie in the normalization, which is finite. So the process stops, and the strict transform $D$ of $D_0$ is regular. Then blow up $D$, and call the result $W_1'$. It is regular, projective and birational over $U_1$, and it factors through $A$. All centers lie over $\Delta \subseteq \alpha^{-1}(Z^{\rm bad})$, which misses $A^\circ$. So $W_1' \to A$ is an isomorphism over $A^\circ$, and $W_1'$ is a valid output of Step 3 by Lemma 12.23.4.

The curve $D$ maps onto $\Delta$. Over each point $x$ of $\Delta$ take $d \in D$ over $x$. The fibre of $\mathrm{Bl}_D$ over $d$ is a projective plane, so the fibre of $W_1' \to A$ over $x$ has positive dimension, and $W_1' \to A$ is not a local isomorphism at $x$. By Proposition 12.20.1, part 3, $\Delta \subseteq \Phi' \cap A$. $\Delta$ is connected, so it lies in one component $C$ of $\Phi' \cap A$. $C$ meets $B^{\rm bad} \subseteq B$, and $\bar C \supseteq \bar\Delta$ meets $L$. By Theorem 12.20.3, (A$^{\rm w}$) fails. $\square$

**Remark 12.26.27 (meaning).** K1, $\mathrm{Princ}_4^{\rm w}$ and $\mathrm{Princ}_4^{\rm bl}$ are existence statements, and the class of their outputs is closed under the blowups of Proposition 12.26.26. So an argument that starts from an arbitrary output of K1, and does not choose it, cannot prove (A$^{\rm w}$) when such a curve $\Delta$ exists, and so it cannot prove (RB$_A^{\rm w}$). Some principle of choice must enter, and (RB$_A^{\rm w}$) is one. This is the analogue for Step 3 of Proposition 12.23.18, which shows that $\mathrm{Fund}_4$ models are not rigid. This remark is a heuristic.

Lean: none.

Status: a remark.

**Proposition 12.26.28 (strong K1 on $U_a$ does not give the clause).** Take the triple of Example 12.8.14 with the choice $J = \mathcal{O}$ in Step 2, so that $V_2 = V_0$. Let $W_a \to U_a$ be a composite of blowups along regular centers that factors through $A_a$. Then $W_a \to A_a$ is not an isomorphism over $A_a \cap O$ for any open set $O \supseteq L$. So no output of $\mathrm{Princ}_4$ or $\mathrm{Princ}_4^{\rm bl}$ on $U_a$ gives (RB$_A^{\rm w}$) by itself. But (RB$_A$), and so (RB$_A^{\rm w}$), holds for this pair.

Lean: none.

Status: proved here.

*Proof.* By Proposition 12.23.8, part 2, the component $Z^c$ of $Z_\alpha$ that contains $V(\tau_1) \setminus \{p_1\}$ is bad. Let $\eta_2$ be the generic point of the curve $C_0 = V(\sigma_0)$, with local ring $S_0$, and with $\alpha(\eta_2) = \eta_1 \in Z^c$. So $\eta_2 \in \alpha^{-1}(Z^{\rm bad}) \subseteq A_a$, and its closure contains $p_2 \in L$ (Example 12.8.14). An open set $O \supseteq L$ contains $p_2$, so it contains its generization $\eta_2$. If $W_a \to A_a$ were an isomorphism over a neighbourhood of $\eta_2$, then $S_0$ would be the local ring of $W_a$ at a point over $\eta_1$. The base change to $\operatorname{Spec} R$, with $R = \mathcal{O}_{U_1, \eta_1}$, is flat and keeps the centers regular, so $S_0$ would be an iterated monoidal transform of $R$, as in the proof of Theorem 12.8.15, part 1. This contradicts Theorem 12.8.12. For the last claim, the toric $W_1$ of Example 12.8.14 is an isomorphism over $A \cap U_2$ (Remark 12.20.120, part 6), so its restriction over $U_a$ gives (RB$_A$). $\square$

### Toric triples and tame quotients

**Proposition 12.26.29 (quotients by finite subgroups of the torus).** Let $X_0$ and $X_1$ be projective toric varieties for a torus $\mathbb{T}$ with lattice $\Lambda$, and let $G \subseteq \mathbb{T}(k)$ be a finite subgroup. Put $V_i = X_i / G$. Then $(V_0, V_1, N)$ is a toric triple for the torus $\mathbb{T}/G$, and K2 holds for it in the wide sense, with no use of K1.

Lean: none.

Status: proved here, given [CLS, Theorem 11.1.9] through Proposition 12.23.25.

*Proof.* The group $\mathbb{T}(k)$ has no element of order $p$, because $x^p = 1$ forces $x = 1$ in $k^\times$. So the order of $G$ is prime to $p$. $G$ acts by translations, so it commutes with $\mathbb{T}$, and each affine chart $U_\sigma = \operatorname{Spec} k[\sigma^\vee \cap M]$ is $G$-stable. Its quotient is $\operatorname{Spec} k[\sigma^\vee \cap M']$, where $M' \subseteq M$ is the group of the characters that are trivial on $G$. $M'$ has finite index in $M$, so its dual $\Lambda' \supseteq \Lambda$ is a lattice with the same real vector space, and $X_i / G$ is the toric variety of the same fan in $\Lambda'$, for the torus $\mathbb{T}/G$. These quotients are normal and projective, so $(V_0, V_1, N)$ is a toric triple. Proposition 12.23.25, part 3, gives the claim. $\square$

**Conjecture 12.26.30 (tame quotients of toric triples).** Let $X_0$ and $X_1$ be projective toric varieties for a torus $\mathbb{T}$, with fans $\Sigma_0$ and $\Sigma_1$. Let $G$ be a finite group of order prime to $p$ that acts on $X_0$ and $X_1$ compatibly through the normalizer of $\mathbb{T}$, by translations and by automorphisms of $\Lambda$ that preserve both fans. Assume that $G$ acts freely in codimension 1 on $X_0$ and on $X_1$. Assume also that there is a $G$-invariant regular refinement $\Sigma'$ of the common refinement $\Sigma_\Gamma$ by star subdivisions that keeps every regular cone of $\Sigma_\Gamma$. Put $V_i = X_i / G$, $X_2 = X(\Sigma')$ and $V_2 = X_2 / G$. Then $V_2$ is the model of a choice in Step 2 in the wide sense, and the destackification of [BR19] and [Ber17] gives a regular projective $Y \to V_2$ that is an isomorphism over $\pi^{-1}(U_0)$. So K2 holds in the wide sense for $(V_0, V_1, N)$.

Lean: none.

Status: open. We sketch the expected argument and name the points that we did not check.

The expected argument has these steps.

- The image of the join of $X_0$ and $X_1$ in $V_0 \times V_1$ is closed and contains the graph, so it is $\Gamma$, and $X_2/G$ dominates $\Gamma$.
- $G$ acts freely in codimension 1 on $X_0$, so $X_0 \to V_0$ is étale in codimension 1. By the purity of the branch locus of Zariski and Nagata, it is étale over $U_0$, because $V_0$ is regular there and $X_0$ is normal. So $X_0$ is regular over $U_0$, and the stabilizers of the points over $U_0$ are trivial. The points of $X_2$ over $U_0$ then have trivial stabilizers, and $V_2$ is étale locally $X_2$ there, so $V_2$ is regular over $U_0$.
- The preimage in $X_0$ of the domain of $V_0 \dashrightarrow V_1$ lies in the domain of $X_0 \dashrightarrow X_1$. This follows from Zariski's Main Theorem, because $X_0$ is normal and $X_1 \to V_1$ is finite, so the join of $X_0$ and $X_1$ has finite connected fibres there. Then the fact that $\Sigma'$ keeps the regular cones gives that $V_2 \to V_0$ is an isomorphism over $U_0 \setminus V(I')$, and Lemma 12.26.1, part 1, applies.
- $\mathrm{Sing}\, V_2$ is contained in the image of the locus of $X_2$ where $G$ does not act freely, which lies over $\mathrm{Sing}\, V_0$. It need not be equal to this image: an element of $G$ can fix an exceptional divisor pointwise, and the image of a point whose stabilizer is generated by pseudo-reflections is regular.
- [BR19] gives a functorial sequence of blowups in smooth centers that makes the stabilizers of a smooth tame stack with finite inertia abelian, and [Ber17, Theorem 1.2] then destackifies by root stacks and blowups in smooth centers, with a smooth coarse space at the end. If the result is regular, projective over $V_2$, and an isomorphism over the free locus, then Lemma 12.26.1, part 2, gives a choice in the wide sense with $B = \emptyset$.

The three unchecked points are: the existence of the $G$-invariant refinement $\Sigma'$; the projectivity of the induced map of coarse spaces; and that the destackification is an isomorphism over the free locus. So tame quotients of toric triples are not expected to be test triples.

### A test triple

Work in $\mathbb{P}^5$ with coordinates $(x_0 : a : b : c : d : e)$, over $k$ of any characteristic, also $p = 2$. Put
$$F = a d - b c + e^2, \qquad g = x_0 (b + c) + c^2,$$
$V_1 = \{F = 0\}$, $P = [1:0:0:0:0:0]$, $S = V_1 \cap \{e = 0\} \cap \{g = 0\}$, $q = [0:1:0:0:0:0]$ and $q' = [0:0:0:0:1:0]$. Let $V_1' = \mathrm{Bl}_P V_1$, with exceptional divisor $E$, let $S'$ be the strict transform of $S$, and put $V_0 = \mathrm{Bl}_{S'} V_1'$, with the morphism $V_0 \to V_1$. Let $N$ be the largest set of Definition 12.6.1. Inside the hyperplane $\{e = 0\} \cong \mathbb{P}^4$, $S$ is the intersection of the two quadrics $a d - b c$ and $g$.

**Lemma 12.26.31 (the triple).**

1. $\mathrm{Sing}\, V_1 = \{P\}$, and $V_1'$ is regular.
2. $S$ is a normal irreducible surface with $\mathrm{Sing}\, S = \{P, q, q'\}$. At $q$ and at $q'$ it is an $A_1$ point inside the regular 3-fold $V_1 \cap \{e = 0\} \setminus \{P\}$.
3. $S'$ is regular along $E$, and $S' \cap E$ is a smooth conic.
4. $V_0$ is a normal projective 4-fold with $\mathrm{Sing}\, V_0 = \{z, z'\}$, where $z$ lies over $q$ and $z'$ over $q'$. Near $z$ there are coordinates in which $V_0$ is the hypersurface $x_0 y + c^2 - e T = 0$ in $\mathbb{A}^5$, with $z$ at the origin, and the same holds at $z'$.
5. $V_0$ is locally factorial.

Lean: none.

Status: proved here, given [SGA2, Exposé XI, Corollaire 3.14] for part 5.

*Proof.* (1) The partial derivatives of $F$ with respect to $(a, b, c, d, e)$ are $(d, -c, -b, a, 2e)$, and $x_0$ does not occur. If $p \ne 2$ they vanish only at $P$. If $p = 2$ they give $a = b = c = d = 0$, and then $F = 0$ gives $e = 0$. So $\mathrm{Sing}\, V_1 = \{P\}$ in every characteristic. $V_1$ is the projective cone over the quadric 3-fold $Q = \{a d - b c + e^2 = 0\} \subseteq \mathbb{P}^4$, which is smooth also for $p = 2$, because it is a non-degenerate quadric in five variables. So $V_1'$ is a $\mathbb{P}^1$-bundle over $Q$, and it is regular.

(2) In the chart $a = 1$ we have $d = b c - e^2$, and on $\{e = 0\}$ the coordinates $(x_0, b, c)$ of $\mathbb{A}^3$, with $S = \{g = 0\}$. The gradient of $g$ is $(b + c, x_0, x_0 + 2c)$. On $S$ it vanishes only where $x_0 = 0$, $b = -c$ and $c^2 = 0$, that is, at $q$. At $q$ put $y = b + c$. Then $g = x_0 y + c^2$, an $A_1$ point in every characteristic. The chart $d = 1$ is the same with $a$ and $d$ exchanged, and gives $q'$. The points of $S$ with $a = d = 0$ have $b c = 0$. With $x_0 \ne 0$ they are $P$ and $[1:0:0:-1:0:0]$. With $x_0 = 0$ we get $c = 0$ and the point $[0:0:1:0:0:0]$. At $[1:0:0:-1:0:0]$ use the chart $c = -1$. The equation $a d - b c = 0$ gives $b = -a d$, and $\partial g / \partial x_0 = b + c = b - 1 = -1 \ne 0$ at the point. At $[0:0:1:0:0:0]$ use the chart $b = 1$, where $c = a d$ and $\partial g / \partial x_0 = 1 + c = 1 \ne 0$. So these points are regular. $S$ is a complete intersection of two quadrics in $\mathbb{P}^4$, so it is connected [Har, Chapter III, Exercise 5.5] and Cohen-Macaulay. Its singular points are isolated, so it is normal by Serre's criterion [Mat, Theorem 23.8], and a connected normal Noetherian scheme is irreducible.

(3) Near $P$ put $x_0 = 1$. On $S$ we have $e = 0$ and $b = -c - c^2$, so $S \cong \{a d + c^2 + c^3 = 0\}$ in the regular 3-fold with coordinates $(a, c, d)$. In the chart $a$ of the point blowup, $c = a c'$, $d = a d'$, the strict transform is $d' + c'^2 + a c'^3 = 0$, which is linear in $d'$. The chart $d$ is the same. In the chart $c$, $a = c a'$, $d = c d'$, it is $a' d' + 1 + c = 0$, which is regular. So $S' = \mathrm{Bl}_P S$ is regular along $E$, and $S' \cap E$ is the conic $a d + c^2 = 0$, which is smooth also for $p = 2$.

(4) $V_1'$ is regular, and $S'$ is locally cut out by two equations (near $q$, by $e = 0$ and $g = 0$). So $V_0$ is locally a hypersurface in a $\mathbb{P}^1$-bundle over $V_1'$, and it is Cohen-Macaulay. Over the regular points of $S'$ it is regular. Over $q$, in the chart $e = g T'$, it is the graph of $e$, so it is regular. In the chart $g = e T$ it is $\{x_0 (b + c) + c^2 = e T\}$ in the coordinates $(x_0, b, c, e, T)$, and with $y = b + c$ it is $x_0 y + c^2 - e T = 0$. The gradient $(y, x_0, 2c, -T, -e)$ of this equation vanishes on the hypersurface only at the origin $z$, in every characteristic. So $\mathrm{Sing}\, V_0 = \{z, z'\}$. $V_0$ is Cohen-Macaulay and regular in codimension 1, so it is normal [Mat, Theorem 23.8]. It is projective as a blowup of a projective variety.

(5) The regular local rings are factorial [Mat, Theorem 20.3]. Let $R = \mathcal{O}_{V_0, z}$. It is a complete intersection of dimension 4 that is regular at every prime of height at most 3, because $z$ is an isolated singular point. Its completion $\hat R = k[[x_0, y, c, e, T]] / (x_0 y + c^2 - e T)$ is also a complete intersection that is regular in codimension at most 3, because the singular locus of a quasi-excellent ring commutes with completion [EGA4, Proposition 7.8.3] and $R$ is excellent. By Grothendieck's theorem [SGA2, Exposé XI, Corollaire 3.14], $R$ and $\hat R$ are factorial. The same holds at $z'$. $\square$

**Proposition 12.26.32 (the construction on the test triple).** Run Construction 12.7.11 on $(V_0, V_1, N)$.

1. $\Gamma = V_0$, and $I$ is invertible. Every output of K1 in Step 2 has $W_0 = U_0$ and $J$ invertible, and $V_2 = V_0$ with $\pi = \mathrm{id}$ for every choice in Step 2 in the standard sense.
2. $U_1 = V_1 \setminus \{P\}$, $A = \mathrm{Bl}_{S \cap U_1} U_1$, and $B = \{z, z'\}$.
3. $Z_\alpha = S^\circ := S \setminus \{P\}$, which is irreducible.
4. $L = \alpha^{-1}(P)$, and $\alpha(L) = \{P\}$.
5. $Z_\alpha$ is one bad component. So $Z^{\rm bad} = S^\circ$, $Z^{\rm good} = \emptyset$, $A_a = A$ and $B^{\rm bad} = \{z, z'\}$.
6. $S^\circ$ is $V_2$-L-reaching, so the configuration is present also in the sense of Proposition 12.26.22, and $Q_a \ne \emptyset$.
7. None of the cases (a) to (e) of Corollary 12.23.7 applies.

Lean: none.

Status: proved here.

*Proof.* (1) $V_0$ dominates $V_1$, so $\Gamma = V_0$, and we may take $I = \mathcal{O}$ (as in the proof of Proposition 12.23.8, part 1). Then $I' = \mathcal{O}$, so an output of K1 for $I|_{U_0}$ is an isomorphism over all of $U_0$ (Definition 12.7.10, part 1), and $W_0 = U_0$. By Lemma 12.7.6 (or [Har, Chapter II, Theorem 7.17]) $W_0 = \mathrm{Bl}_J U_0$, and $J \mathcal{O}_{W_0} = J$ is invertible. So $J = \mathcal{O}_{U_0}(-D_0)$ for an effective divisor $D_0$ on $U_0$. Let $\bar D_0$ be its closure in $V_0$. The standard extension $J^\sharp$ is the preimage of $j_* J$ (Lemma 12.7.7, part 1). A section of $\mathcal{O}_{V_0}$ near $z$ lies in $j_* J$ if and only if its divisor on $U_0$ is at least $D_0$. The points $z$ and $z'$ have codimension 4, so by the normality of $V_0$ a rational function that is regular off $\{z, z'\}$ is regular, and $J^\sharp = \mathcal{O}_{V_0}(-\bar D_0)$. $V_0$ is locally factorial (Lemma 12.26.31, part 5), so this ideal is invertible [Har, Chapter II, Proposition 6.11]. So $X_1 = \mathrm{Bl}_{J^\sharp} V_0 = V_0$, and $V_2 = V_0$.

(2) $V_1' \to V_1$ is an isomorphism over $U_1$, and $S'$ agrees with $S$ over $U_1$. $B = \mathrm{Sing}\, V_0 \cap A$, and $\alpha(z) = q$, $\alpha(z') = q'$ lie in $U_1$.

(3) Over $U_1 \setminus S$, $\alpha$ is an isomorphism. Over each point of $S^\circ$ the fibre of the blowup is a projective line, so $\alpha$ is not an isomorphism over any neighbourhood of it. By Proposition 12.23.3, $Z_\alpha = S^\circ$. It is irreducible because $S$ is irreducible.

(4) $\pi = \mathrm{id}$, and $z$, $z'$ do not lie over $P$. So $L = \alpha^{-1}(P) \cap U_0 = \alpha^{-1}(P)$. It contains the strict transform of $E$, which is not empty, so $\alpha(L) = \{P\}$.

(5) $S^\circ$ meets $\alpha(B) = \{q, q'\}$, and its closure $S$ contains $P$.

(6) $\alpha^{-1}(S^\circ)$ is the part over $U_1$ of the exceptional divisor $E_S$ of $\mathrm{Bl}_{S'}$. $E_S$ is a $\mathbb{P}^1$-bundle over the irreducible $S'$ away from two points, so it is irreducible, and its closure contains the fibres over the conic $S' \cap E$. These fibres lie over $P$, so in $L$.

(7) (a) $V_0$ is not regular. (b) $V_1$ is not regular. (c) $Z_\alpha$ is not finite. (d) The closure of $Z_\alpha$ contains $P \in \alpha(L)$. (e) $\alpha(B)$ meets $S^\circ$, whose closure meets $\mathrm{Sing}\, V_1$. $\square$

**Proposition 12.26.33 (the bad points are not toric, even formally).** The complete local ring $\hat{\mathcal{O}}_{V_0, z}$ is not isomorphic to the complete local ring of any normal toric variety at any point. The same holds at $z'$.

Lean: none.

Status: proved here, given [SGA2, Exposé XI, Corollaire 3.14] and the facts of [CLS] and [Mat] cited in the proof.

*Proof.* By Lemma 12.26.31, part 5, $\hat R = \hat{\mathcal{O}}_{V_0, z}$ is factorial, and it is not regular, because $x_0 y + c^2 - e T$ lies in the square of the maximal ideal. Suppose that $\hat R \cong \hat{\mathcal{O}}_{X, x}$ for a normal toric variety $X$ with torus $\mathbb{T}$ and a point $x$. Let $U_\sigma$ be an affine chart that contains $x$, and let $\tau$ be the face of $\sigma$ with $x$ in the orbit $O(\tau)$. Then $x \in U_\tau$, and $U_\tau \cong U_{\tau'} \times \mathbb{T}''$, where $\tau'$ is $\tau$ viewed in the lattice $\Lambda_\tau$ spanned by $\tau \cap \Lambda$ and $\mathbb{T}''$ is a torus [CLS, Proposition 3.3.9]. After a translation by $\mathbb{T}$ the point $x$ corresponds to $(x_{\tau'}, 1)$, where $x_{\tau'}$ is the fixed point of $U_{\tau'}$. Put $O' = \mathcal{O}_{U_{\tau'}, x_{\tau'}}$ and $A' = \hat O'$. Then $\hat R \cong A'[[t_1, \dots, t_m]] =: B'$.

The maps $O' \to A' \to B'$ are flat local homomorphisms, so $O' \to B'$ is faithfully flat. We show that $O'$ is factorial. $O'$ is a normal Noetherian domain. Let $\mathfrak{p}$ be a prime of height one. It is a reflexive ideal, that is, $\mathfrak{p} = \mathrm{Hom}(\mathrm{Hom}(\mathfrak{p}, O'), O')$. Hom of finitely presented modules commutes with flat base change [Mat, Theorem 7.11], so $\mathfrak{p} B' \cong \mathfrak{p} \otimes B'$ is a reflexive ideal of $B'$. In the factorial domain $B'$ a nonzero reflexive ideal $\mathfrak{a}$ is principal. Indeed, let $d$ be a greatest common divisor of a finite set of generators and write $\mathfrak{a} = d \mathfrak{a}'$. Then $\mathfrak{a}'$ lies in no height one prime, because these are principal. For the normal domain $B'$, the reflexive hull of an ideal is the intersection of its localizations at the height one primes, so $\mathfrak{a}' = \mathfrak{a}'^{**} = B'$. So $\mathfrak{p} \otimes B'$ is free of rank one. Then $\mathfrak{p}$ is flat over $O'$, by faithfully flat descent, so it is free [Mat, Theorem 7.10], and of rank one, so principal. A Noetherian domain in which every height one prime is principal is factorial [Mat, Theorem 20.1]. For the context of class groups under such extensions, see [Fos73].

So for each ray $\rho$ of $\tau'$ the invariant prime divisor $D_\rho$ is Cartier at $x_{\tau'}$. The locus where $D_\rho$ is Cartier is open and $\mathbb{T}$-invariant. Each orbit closure in $U_{\tau'}$ contains the fixed orbit $\{x_{\tau'}\}$ [CLS, Theorem 3.2.6], so an invariant open set that contains $x_{\tau'}$ meets every orbit, and it is all of $U_{\tau'}$. So $D_\rho$ is Cartier on $U_{\tau'}$, and on an affine toric variety an invariant Cartier divisor is the divisor of a character [CLS, Proposition 4.2.2]: $D_\rho = \mathrm{div}(\chi^{m_\rho})$, with $\langle m_\rho, u_{\rho'} \rangle = \delta_{\rho \rho'}$ for the minimal generators $u_{\rho'}$ of the rays of $\tau'$ [CLS, Proposition 4.1.2]. So the $u_\rho$ are linearly independent. The cone $\tau'$ spans $\Lambda_\tau \otimes \mathbb{R}$, so their number is the rank of $\Lambda_\tau$. Each $u \in \Lambda_\tau$ satisfies $u = \sum_\rho \langle m_\rho, u \rangle u_\rho$, because both sides pair in the same way with the $m_\rho$, which span the dual space. So the $u_\rho$ form a basis of $\Lambda_\tau$, $\tau'$ is smooth, and $U_{\tau'}$ is an affine space [CLS, Theorem 1.3.12]. Then $\hat R$ is a power series ring, which is regular. This is a contradiction. $\square$

**Proposition 12.26.34 (point blowups resolve the bad points).** Let $Y = \mathrm{Bl}_{\{z, z'\}} V_0$.

1. $Y$ is regular, in every characteristic.
2. $h \colon Y \to V_2 = V_0$ is an isomorphism over $\pi^{-1}(U_0) \cup (A \setminus B^{\rm bad})$. So (RB) holds, and (RB$_A$) and (RB$_A^{\rm w}$) hold with $W_a = \mathrm{Bl}_{\{z, z'\}} A$.
3. $W_1 = \mathrm{Bl}_{\{z, z'\}} A$ is a valid output of Step 3, with no use of K1, $\Phi \cap A = \{z, z'\}$, and the pair satisfies (A$^{\rm w}$). So K2 holds for this triple with no use of K1, for the standard choice in Step 2.
4. Proposition 12.23.20 applies with $X_1 = Y$.

Lean: none.

Status: proved here.

*Proof.* (1) The local equation at $z$ is $Q = x_0 y + c^2 - e T$, homogeneous of degree 2 in five variables. In the chart of the point blowup where a coordinate $u$ becomes 1 after division, the strict transform is $\{Q' = 0\}$, with $Q'$ obtained from $Q$ by putting $u = 1$ in the other coordinates and keeping $u$ as a free coordinate. For $u = x_0$ it is $y' + c'^2 - e' T' = 0$, which is linear in $y'$. The charts $u = y$, $u = e$ and $u = T$ are linear in $x_0'$, in $T'$ and in $e'$. For $u = c$ it is $x_0' y' + 1 - e' T' = 0$. Its gradient $(y', x_0', -T', -e')$ vanishes only where $x_0' = y' = e' = T' = 0$, and there the equation has the value 1. So the blowup is regular in every characteristic. The same holds at $z'$.

(2) $z$ and $z'$ lie over $q, q' \in U_1$, so they are not in $\pi^{-1}(U_0)$, and $B^{\rm bad} = \{z, z'\}$. A blowup at closed points is an isomorphism off them.

(3) $W_1$ is regular by part 1, projective and birational over $U_1$, it factors through $A$, and it is an isomorphism over $A^\circ$ because $z, z' \notin A^\circ$. By Lemma 12.23.4 it is a valid output of Step 3. Its morphism to $A$ is the blowup, so $\Phi \cap A = \{z, z'\}$ (Proposition 12.20.1, part 3). Each component is a closed point of $V_2$ that is not in $L$. By Theorem 12.20.3, (A$^{\rm w}$) holds. Step 2 used no K1 (Proposition 12.26.32, part 1).

(4) $\Gamma = V_0$, and $Y \to \Gamma$ is an isomorphism over $\mathrm{Reg}\, \Gamma$. $\square$

**Proposition 12.26.35 (a bad choice in Step 3).** Let $\ell = \{b = c = d = e = 0\} \subseteq \mathbb{P}^5$, the line through $P$ and $q$. Then $\ell \subseteq S$. In the chart $g = e T$ with coordinates $(x_0, b, c, e, T)$, let $\sigma^\circ = \{b = c = e = T = 0\}$. Then $\sigma^\circ$ is a regular curve, closed in $A$, through $z$ and not through $z'$. Let $Y_1 = \mathrm{Bl}_{\{z, z'\}} A$, let $\sigma'$ be the strict transform of $\sigma^\circ$, and put $W_1^{\rm bad} = \mathrm{Bl}_{\sigma'} Y_1$. Then $W_1^{\rm bad}$ is a valid output of Step 3, and (A$^{\rm w}$) fails for its pair.

Lean: none.

Status: proved here.

*Proof.* On $\ell$ we have $e = 0$, $F = 0$ and $g = 0$, so $\ell \subseteq S$. Over $\ell \setminus \{P\}$ (the chart $a = 1$) the points $(x_0, 0, 0, 0, 0)$ satisfy $x_0 (b + c) + c^2 = e T$, so $\sigma^\circ$ lies on $A$ and maps isomorphically onto $\ell \setminus \{P\}$. It is the image of the section $x \mapsto (x, [1:0])$ of the separated morphism $\alpha^{-1}(\ell \setminus \{P\}) \to \ell \setminus \{P\}$, so it is closed in $\alpha^{-1}(\ell \setminus \{P\})$ [Har, Chapter II, Exercise 4.8], which is closed in $A$. It passes through $z$ ($x_0 = 0$), and it does not pass through $z'$, because $q' \notin \ell$. The strict transform of the regular curve $\sigma^\circ$ under the point blowup at $z$ is isomorphic to $\sigma^\circ$, and $Y_1$ is regular (Proposition 12.26.34). So $W_1^{\rm bad}$ is regular, projective and birational over $U_1$, and it factors through $A$. All centers lie over $S^\circ = Z_\alpha$, so it is an isomorphism over $A^\circ$, and it is valid by Lemma 12.23.4. Its morphism to $A$ has a fibre of positive dimension over each point of $\sigma^\circ$ (a projective plane over the points of $\sigma'$ off the exceptional divisor of $z$, and a larger fibre over $z$) and over $z'$, and it is an isomorphism elsewhere. So $\Phi \cap A = \sigma^\circ \cup \{z'\}$, and $\sigma^\circ$ is a connected component. It contains $z \in B$. Its closure in the projective $V_2$ maps onto $\ell$, so it contains a point over $P$, which lies in $L$ (Proposition 12.26.32, part 4). By Theorem 12.20.3, (A$^{\rm w}$) fails. $\square$

This is Proposition 12.26.26 with $\Delta = \sigma^\circ$, made explicit. So in this triple the result of Step 3 depends on the choice, as in Example 12.8.14 (Remark 12.23.9, part 2). Here the triple is not toric at its bad points, and the good choice is one point blowup at each of them.

**Proposition 12.26.36 (the routes through K1 fail here).** For the test triple with the standard choice in Step 2, $Q_a \ne \emptyset$, so Corollary 12.26.23 does not apply, and no $\rho \colon A \to U'$ as in Proposition 12.26.24 exists. Still (RB$_A^{\rm w}$) holds (Proposition 12.26.34).

Lean: none.

Status: proved here, given [EGA4, Corollaire 21.12.12] through Lemma 12.26.25.

*Proof.* $Q_a \ne \emptyset$ is Proposition 12.26.32, part 6. By Lemma 12.26.25 a $\rho$ as in Proposition 12.26.24 needs a prime divisor $D$ of $A$ through $z$ with $D \subseteq \alpha^{-1}(S^\circ)$ and $\bar D \cap L = \emptyset$. The set $\alpha^{-1}(S^\circ) = E_S \cap A$ is a Cartier divisor, so it has pure dimension 3. It is a $\mathbb{P}^1$-bundle over the irreducible $S^\circ \setminus \{q, q'\}$ together with two fibres of dimension 1, which are not components. So it is irreducible, $D = E_S \cap A$, and its closure meets $L$ (Proposition 12.26.32, part 6). $\square$

So the test triple separates "(RB$_A^{\rm w}$) holds" from "(RB$_A^{\rm w}$) follows from K1 by the routes above". It does not separate (RB$_A^{\rm w}$) from (RB) or from $\mathrm{R}^{\rm reg}$: all of them hold for it.

### Double points and surfaces

The shape of the test triple gives a recipe. Let $q \in U_1$ be a point where $U_1$ has regular parameters $(r, s, t, e)$, and let $Z = \{e = 0, g = 0\}$ be a surface with $g = g(r, s, t)$. The blowup of $U_1$ along $Z$ has over $q$ the chart $e = g T'$, which is a graph, and the chart $g = e T$, which is the hypersurface $X_g = \{e T = g\}$. The next lemma compares $X_g$ with the surface $\{g = 0\}$.

**Lemma 12.26.37 (double points).** Let $R$ be a regular Noetherian ring and $g \in R$. Put $X_g = \operatorname{Spec} R[e, T] / (e T - g)$ and $S_g = \operatorname{Spec} R / (g)$, which is the closed subscheme $V(e, T)$ of $X_g$.

1. A point $y$ of $X_g$ is singular if and only if $y \in S_g$ and $S_g$ is singular at $y$. So $\mathrm{Sing}\, X_g = \mathrm{Sing}\, S_g$.
2. Let $R$ be local of dimension 3, with maximal ideal $\mathfrak{n}$ and regular parameters $r, s, t$, and let $g$ have order 2, that is, $g \in \mathfrak{n}^2 \setminus \mathfrak{n}^3$. Let $x$ be the closed point $(\mathfrak{n}, e, T)$ of $X_g$. Then $\mathrm{Bl}_x X_g$ is covered by two regular open sets (the charts $e$ and $T$) and by the sets $X_{g_u}$ over $R_u = R[\mathfrak{n}/u]$ for $u \in \{r, s, t\}$, where $g = u^2 g_u$ in $R_u$. The subscheme $V(g_u) \subseteq \operatorname{Spec} R_u$ is the chart $u$ of $\mathrm{Bl}_{\mathfrak{n}} S_g$. So $\mathrm{Sing}\, \mathrm{Bl}_x X_g = \mathrm{Sing}\, \mathrm{Bl}_{\mathfrak{n}} S_g$, and at each singular point $y$ over $x$, with image $\bar y$ in $\operatorname{Spec} R_u$, the local ring of the blowup is the local ring of $X_{g_u}$ over the regular local ring $(R_u)_{\bar y}$, and $g_u$ has order exactly 2 there.
3. So a round of blowups of the singular points over $x$ of $X_g$ corresponds to a round of blowups of the singular points of $S_g$, as long as these are finitely many closed points. $X_g$ is resolved after $n$ such rounds if and only if $S_g$ is. If after some round the singular locus over $x$ has positive dimension on one side, then it has positive dimension on the other side.

Lean: none.

Status: proved here.

*Proof.* (1) If $T$ is a unit at $y$, then $e = g / T$, and $X_g$ is locally $\operatorname{Spec} R[T, T^{-1}]$, which is regular. The same holds if $e$ is a unit. Let $e$ and $T$ vanish at $y$, with image $\bar y \in \operatorname{Spec} R$, so that $g$ vanishes at $\bar y$. Put $C = R_{\bar y}$, a regular local ring, and $P = C[e, T]_{(\mathfrak{m}_C, e, T)}$, a regular local ring. Then $\mathcal{O}_{X_g, y} = P / (e T - g)$ and $\mathcal{O}_{S_g, \bar y} = C / (g)$. A quotient of a regular local ring by one element $f$ of its maximal ideal is regular if and only if $f$ is not in the square of the maximal ideal [Mat, Theorem 14.2]. Since $e T \in \mathfrak{m}_P^2$, the element $e T - g$ lies in $\mathfrak{m}_P^2$ if and only if $g$ does, and $\mathfrak{m}_P^2 \cap C = \mathfrak{m}_C^2$, because the associated graded ring of $P$ is the polynomial ring over that of $C$. So both local rings are regular, or both are not.

(2) $e T - g$ has order 2 at $x$, so $\mathrm{Bl}_x X_g$ is the strict transform of $X_g$ in the blowup of $\operatorname{Spec} R[e, T]$ at $x$ [Har, Chapter II, Corollary 7.15]. In the chart $e$, the ring is $R[e][\mathfrak{n}/e][T']$ with $T = e T'$, and $g = e^2 g_e$ with $g_e$ in $R[e][\mathfrak{n}/e]$, because $g \in \mathfrak{n}^2$. The strict transform is $T' = g_e$, a graph over the chart $e$ of the blowup of the regular scheme $\operatorname{Spec} R[e]$ at a closed point, which is regular. The chart $T$ is the same. In the chart $u = r$ we have $e = r e'$, $T = r T'$, and $g = r^2 g_r$ in $R_r = R[\mathfrak{n}/r]$. The element $g_r$ is the strict transform of $g$: its restriction to the exceptional divisor $\operatorname{Spec} R_r / (r)$ is the initial form of $g$ with $r$ put equal to 1, which is not zero. So $r$ is a prime of $R_r[e', T']$ that does not divide $e' T' - g_r$, and the strict transform of $X_g$ is $X_{g_r}$ over $R_r$. Its subscheme $V(e', T')$ is $\operatorname{Spec} R_r / (g_r)$, the chart $r$ of $\mathrm{Bl}_{\mathfrak{n}} S_g$. By part 1 applied to the regular ring $R_r$, the singular points of this chart are the singular points of $V(g_r)$. At a singular point $\bar y$ the order of $g_r$ is at least 2. It is at most 2: the restriction of $g_r$ to the exceptional divisor is a nonzero polynomial of degree at most 2, and after a base change to an algebraic closure its order at each point is at most 2. The charts $s$ and $t$ are the same.

(3) Blowups at finitely many closed points commute with localization at these points. By part 2, after each round the singular points over $x$ on the two sides correspond, and each has again the form of part 2. Induction on the number of rounds gives the claim. $\square$

With Lemma 12.16.34, part 4, Lemma 12.26.37 gives (RB) at a bad point of the form $X_g$ whenever the surface double point $\{g = 0\}$ is resolved by rounds of point blowups. This needs no K1.

**Remark 12.26.38 (Lipman).** Lipman proves that the blowup of the maximal ideal of a rational surface singularity is normal with rational singularities, and that the process stops [Lip69]. So rational double points are resolved by rounds of point blowups, in every characteristic, and Lemma 12.26.37 then resolves the corresponding points $X_g$. We did not recheck the numbers of the statements in [Lip69], and no result of this section uses this remark.

Lean: none.

Status: a remark.

### Choices, the agreement lemma and bad points of surface type

This subsection asks whether the choices, with K1 and preliminary modifications, can make $Q_a$ empty, or can give a resolution of $B^{\rm bad}$ whose non-isomorphism locus avoids $Q_a$. We test four ideas: (a) separate $\alpha(B)$ from $\alpha(L)$ by blowups of $V_1$; (b) choose the output so that $B^{\rm bad}$ is empty or resolvable; (c) use the sharper criterion; (d) make the points of $B^{\rm bad}$ of the form $e T = g$ by a good choice, and then use the resolution of surfaces.

**Lemma 12.26.39 (preliminary modifications).** Let $V_i^+ \to V_i$, for $i = 0, 1$, be projective birational morphisms of normal projective models of $K$. Assume that each valuation of $K/k$ with a regular center on $V_i$ has a regular center on $V_i^+$. Then the conclusion of $\mathrm{Fund}_4$ for $(V_0^+, V_1^+)$ with its largest set gives the conclusion of $\mathrm{Fund}_4$ for $(V_0, V_1)$ with its largest set. The assumption holds in these cases:

1. $V_i^+ \to V_i$ is an isomorphism over $U_i$, for example a normalized blowup along an ideal with cosupport in $\mathrm{Sing}\, V_i$;
2. $V_i^+ = \mathrm{Bl}_C V_i$ with $C$ a regular closed subscheme of $V_i$ with $C \subseteq U_i$ and $C \ne V_i$.

Lean: none.

Status: proved here, given [Liu, Theorem 8.1.19] for case 2.

*Proof.* Let $N$ and $N^+$ be the largest sets. By the assumption $N \subseteq N^+$. A model $W$ for the new pair dominates $V_i^+$, so it dominates $V_i$, and each $\nu \in N \subseteq N^+$ has a regular center on $W$. Case 1: a regular center $v$ of $\nu$ on $V_i$ lies in $U_i$. $V_i^+$ is proper, so $\nu$ has a center on $V_i^+$, which lies over $v$, where the map is an isomorphism. So this center is regular. A normalized blowup of the normal $V_i$ along an ideal with cosupport in $\mathrm{Sing}\, V_i$ is an isomorphism over $U_i$. Case 2: $\mathrm{Bl}_C V_i$ is projective and birational, regular over $U_i$, because the blowup of a regular scheme along a regular closed subscheme is regular [Liu, Theorem 8.1.19], and an isomorphism over $V_i \setminus C \supseteq \mathrm{Sing}\, V_i$. So it is normal, and the argument of case 1 applies. $\square$

So, for the route to Target T8, K2 after a preliminary modification is enough: K1 and K2 for the new triple give $\mathrm{Fund}_4$ for the new triple (Theorem 12.7.13), and so for the old triple.

Let $\Gamma_0 = \Gamma \times_{V_0} U_0$, with the projection $\mathrm{pr}_2 \colon \Gamma_0 \to V_1$. Then $\pi^{-1}(U_0) \cong W_0$, and $f \colon W_0 \to \Gamma_0$ is proper and surjective.

**Lemma 12.26.40 (the sharper criterion is decided on $\Gamma_0$).** Let $Z^c \subseteq U_1$ be closed. Then $\overline{\alpha^{-1}(Z^c)} \cap L \ne \emptyset$, with the closure in $V_2$, if and only if the closure of $\mathrm{pr}_2^{-1}(Z^c)$ in $\Gamma_0$ meets $\mathrm{pr}_2^{-1}(\mathrm{Sing}\, V_1)$. In particular, this condition does not depend on the output $W_0$ of K1 or on the extension $J'$. Also $\alpha(L) = \mathrm{pr}_2(\Gamma_0) \cap \mathrm{Sing}\, V_1$, so $\alpha(L)$ depends only on $\Gamma$.

Lean: none.

Status: proved here.

*Proof.* By the proof of Lemma 12.26.21, part 2, the left side holds if and only if the closure in $W_0$ of $X = \alpha^{-1}(Z^c) \cap W_0$ meets $L = W_0 \cap \alpha^{-1}(\mathrm{Sing}\, V_1)$. Put $Y = \mathrm{pr}_2^{-1}(Z^c)$. $\alpha$ factors as $W_0 \to \Gamma_0 \to V_1$, so $X = f^{-1}(Y)$ and $L = f^{-1}(\mathrm{pr}_2^{-1}(\mathrm{Sing}\, V_1))$. $f$ is proper, because $W_0 \to U_0$ is projective and $\Gamma_0 \to U_0$ is separated, and it is surjective, because it is proper and birational. So $f(\bar X)$ is closed, contains $f(X) = Y$, and lies in $\bar Y$. So $f(\bar X) = \bar Y$, and a point of $\bar X$ lies in $L$ if and only if its image lies over $\mathrm{Sing}\, V_1$. For the last claim, $\alpha(L) = \mathrm{pr}_2(f(L)) = \mathrm{pr}_2(\Gamma_0) \cap \mathrm{Sing}\, V_1$, because $f$ is surjective. $\square$

So idea (c) can change $Q_a$ only through a change of the components of $Z_\alpha$ or of the set $B$.

**Lemma 12.26.41 (regular centers in $U_1$).** Let $Z^c$ be an irreducible bad component of $Z_\alpha$ whose generic point lies in $Z_\Gamma$. Let $C \subseteq U_1$ be a regular closed subscheme of $V_1$ with $Z^c \not\subseteq C$, and put $V_1^+ = \mathrm{Bl}_C V_1$, with $U_1^+ = \mathrm{Reg}\, V_1^+$. Let $\tilde Z$ be the strict transform of $Z^c$. Then for every choice in Step 2 for the triple $(V_0, V_1^+, N^+)$:

1. $\tilde Z \cap U_1^+ \subseteq Z_\alpha^+$, and $\tilde Z \cap U_1^+$ lies in one connected component of $Z_\alpha^+$;
2. the closure of $\tilde Z$ in $V_1^+$ contains the whole preimage of $\overline{Z^c} \cap \mathrm{Sing}\, V_1$;
3. this component of $Z_\alpha^+$ is L-reaching for the new triple.

Lean: none.

Status: proved here.

*Proof.* (1) Over $V_1 \setminus C$ the models $V_1^+$ and $V_1$ agree, and the new join agrees with $\Gamma$, because both are the closure of the graph in $V_0 \times (V_1 \setminus C)$. A new $V_2^+$ dominates the new join. Suppose that $\alpha^+$ is an isomorphism over an open set $O^+ \subseteq U_1^+$ that meets $\tilde Z$. Then $O^+$ contains the generic point of $\tilde Z$, which maps to the generic point of $Z^c$, outside $C$. Remove the preimage of $C$ from $O^+$. The rest is isomorphic to an open set $O \subseteq U_1 \setminus C$ that contains the generic point of $Z^c$, and $p_1$ has a section over $O$, as in Lemma 12.26.2. So $p_1$ is an isomorphism over $O$, and the generic point of $Z^c$ is not in $Z_\Gamma$. This contradicts the hypothesis. So $\tilde Z \cap U_1^+$ misses every such $O^+$, and $\tilde Z \cap U_1^+ \subseteq Z_\alpha^+$ by Proposition 12.23.3. The set $\tilde Z \cap U_1^+$ is irreducible, so connected.

(2) $V_1^+ \to V_1$ is proper and surjective. So the image of the closure of $\tilde Z$ is closed and contains $Z^c \setminus C$, which is dense in $Z^c$. So it contains $\overline{Z^c}$. The map is an isomorphism over $V_1 \setminus C$, which contains $\mathrm{Sing}\, V_1$, because $C \subseteq U_1$ is closed in $V_1$.

(3) $\mathrm{Sing}\, V_1^+$ is the preimage of $\mathrm{Sing}\, V_1$ (case 2 of Lemma 12.26.39). The new $\Gamma_0^+$ agrees with $\Gamma_0$ over $V_1 \setminus C$, so by Lemma 12.26.40, $\alpha^+(L^+)$ is the preimage of $\alpha(L)$. $Z^c$ is bad, so its closure meets $\alpha(L)$, and part 2 gives the claim. $\square$

So a blowup along a regular center in $U_1$ keeps an irreducible bad piece L-reaching. The lemma does not show that the new component is bad, or sharply bad in the sense of Proposition 12.26.22: by Lemma 12.26.40 that is a closure statement in $\Gamma_0^+$, which differs from $\Gamma_0$ over $C$. The next proposition checks the configuration directly in the test triple.

**Proposition 12.26.42 (the test triple after $\mathrm{Bl}_q V_1$).** In the test triple put $V_1^+ = \mathrm{Bl}_q V_1$, with exceptional divisor $E_q \cong \mathbb{P}^3$. Then:

1. the join of $V_0$ and $V_1^+$ is $\Gamma^+ = \mathrm{Bl}_{I^+} V_0$ with $I^+ = \mathfrak{m}_q \mathcal{O}_{V_0}$, and near $z$ we have $I^+ = (x_0, y, c, e)$;
2. near the fibre over $z$, $\Gamma^+$ is covered by four hypersurface charts:
   - chart $x_0$: $x_0 (y + c^2) = e T$, singular along $\{x_0 = e = T = 0, y = -c^2\}$;
   - chart $y$: $y (x_0 + c^2) = e T$, singular along $\{y = e = T = 0, x_0 = -c^2\}$;
   - chart $c$: $c (x_0 y + 1) = e T$, singular along $\{c = e = T = 0, x_0 y = -1\}$;
   - chart $e$: $T = e (c^2 + x_0 y)$, regular;
3. $\Gamma^+$ is normal, and its singular set over $z$ is a curve, of codimension 3. This curve maps onto the conic $\{e = 0, x_0 y + c^2 = 0\}$ in $E_q$, which is $E_q \cap \tilde S$, with $\tilde S$ the strict transform of $S$;
4. $J' = I^+$ is a valid choice in Step 2 in the wide sense, and for it $V_2^+ = \Gamma^+$;
5. for this choice the configuration is present, and $B^{\rm bad}$ contains a curve over $z$. So it is no longer finite.

Lean: none.

Status: proved here. The charts were also checked by computer in characteristics 0, 2, 3, 5 and 7.

*Proof.* (1) $V_0$ dominates $V_1$. The ideal $\mathfrak{m}_q \mathcal{O}_{V_0}$ becomes invertible on $\mathrm{Bl}_{I^+} V_0$, so this blowup maps to $V_1^+$ over $V_1$ by the universal property of the blowup. The induced morphism to $V_0 \times V_1^+$ is a closed immersion, because $\operatorname{Proj} \bigoplus_n (\mathfrak{m}_q \mathcal{O}_{V_0})^n$ is a closed subscheme of $V_0 \times_{V_1} V_1^+ = \operatorname{Proj}(\bigoplus_n \mathfrak{m}_q^n \otimes \mathcal{O}_{V_0})$. Its image is integral and contains the graph, so it is the join. Near $z$, $V_1' = V_1$, and $\mathfrak{m}_q$ is generated by $x_0, b, c, e$, so $I^+ = (x_0, y, c, e)$.

(2) In the chart $x_0$ put $y = x_0 y_1$, $c = x_0 c_1$, $e = x_0 e_1$. Then $x_0 y + c^2 - e T = x_0^2 y_1 + x_0^2 c_1^2 - x_0 e_1 T$, and the strict transform is $x_0 (y_1 + c_1^2) = e_1 T$. We drop the indices. Its gradient is $(y + c^2, x_0, 2 x_0 c, -T, -e)$ in the coordinates $(x_0, y, c, e, T)$, which vanishes on the hypersurface exactly on the stated set. The charts $y$ and $c$ are the same computation. In the chart $c$ the gradient of $c (x_0 y + 1) - e T$ is $(c y, c x_0, x_0 y + 1, -T, -e)$, which vanishes exactly where $c = e = T = 0$ and $x_0 y = -1$. In the chart $e$, $x_0 y + c^2 = e T$ becomes $e^2 (x_0 y + c^2) = e T$, with strict transform $T = e (c^2 + x_0 y)$, a graph.

(3) Each chart is a hypersurface, so Cohen-Macaulay, and singular in codimension 3, so normal by Serre's criterion. Away from the fibre over $z$, $\Gamma^+$ is regular, as part 4 shows. All singular points have $x_0 = y = c = e = T = 0$ in the old coordinates, so they lie over $z$. In the chart $x_0$ the singular point with $c = c_1$ is the point $[1 : -c_1^2 : c_1 : 0]$ of $E_q$, which lies on the conic $\{E = 0, X_0 Y + C^2 = 0\}$, in homogeneous coordinates $(X_0 : Y : C : E)$. The charts $y$ and $c$ cover the rest of the conic. The conic is $E_q \cap \tilde S$, because $S = \{e = 0, x_0 y + c^2 = 0\}$ near $q$.

(4) The new $U_0$ is still $V_0 \setminus \{z, z'\}$. The fibre of $V_0$ over $q$ is a projective line (with coordinate $T$), and $z$ is its only singular point. At its other points $I^+ = (x_0, y, c)$: in the chart $g = e T$ with $T$ a unit we have $e = (x_0 y + c^2)/T$, and in the chart $e = g T'$ we have $e = T' (x_0 y + c^2)$. There $(x_0, y, c)$ is the ideal of a regular curve, the fibre minus $z$. Away from the fibre over $q$, $I^+ = \mathcal{O}$. So $\mathrm{Bl}_{I^+ |_{U_0}} U_0$ is regular [Liu, Theorem 8.1.19], it is an isomorphism off $V(I^+|_{U_0})$, which has codimension 3, and $I^+$ becomes invertible on it. By Lemma 12.7.9 the non-invertible locus of $I^+|_{U_0}$ is this curve, so this blowup is an output of K1 for $I^+|_{U_0}$, and $J' = I^+$ extends $J = I^+|_{U_0}$. Then $V_2^+$ is the normalization of $\mathrm{Bl}_{(I^+)^2} V_0 = \mathrm{Bl}_{I^+} V_0 = \Gamma^+$, which is normal by part 3.

(5) The curve of part 3 lies in $B^+$, because its image lies in $E_q \subseteq U_1^+$, which is regular there. By Lemma 12.26.41, applied with $C = \{q\}$ and $Z^c = S^\circ$ (here $\Gamma = V_0$ and $Z_\Gamma = Z_\alpha = S^\circ$), $\tilde S \cap U_1^+$ lies in one connected component of $Z_\alpha^+$, whose closure contains a point over $P$, and $\alpha^+(L^+) = \{P\}$. This component meets $\alpha^+(B^+)$ in the conic, so it is bad, and the curve lies in $B^{\rm bad}$. $\square$

So idea (a) with a regular center in $U_1$ fails in the test triple. With a center in $\mathrm{Sing}\, V_1$ it works there: $\mathrm{Bl}_P V_1 = V_1'$ is regular, Lemma 12.26.39, case 1, allows it, and Corollary 12.23.7 (b) gives K2 for the new triple. In general we want $V_1^+ \to V_1$, an isomorphism over $U_1$, such that the closure of each bad component misses $\mathrm{Sing}\, V_1^+$. This asks for a uniformization of $V_1$, with an isomorphism over $U_1$, of the valuations whose centers lie in $\overline{Z^{\rm bad}} \cap \mathrm{Sing}\, V_1$. We do not know how to do this. For idea (b), a choice in Step 2 in the wide sense with $B^{\rm bad} = \emptyset$ is a resolution of $A_a$ of a special form: a normalized blowup of $V_0$ along $J' I$ that is an isomorphism over $\pi^{-1}(U_0) \cap A$ (Remark 12.23.19 (d)). In the test triple, $J' = \mathfrak{m}_z \mathfrak{m}_{z'}$ gives $V_2 = \mathrm{Bl}_{\{z, z'\}} V_0$, which is regular (Proposition 12.26.34). In general idea (b) is a resolution statement.

**Lemma 12.26.43 (the agreement lemma).** Assume K1, and fix a choice in Step 2. Let $F \subseteq Z^{\rm bad}$ be closed in $U_a$, with $\alpha(B^{\rm bad}) \subseteq F$ and $\overline{\alpha^{-1}(F)} \cap L = \emptyset$, with the closure in $V_2$. Suppose that there is a regular quasi-projective variety $Y'$ with a projective birational morphism $Y' \to U_a$ that is isomorphic to $A_a \to U_a$ over $U_a \setminus F$. Then (RB$_A^{\rm w}$) holds, and K2 holds for the triple.

Lean: none.

Status: proved here, as an implication. It uses K1.

*Proof.* Write $A_a = \mathrm{Bl}_{\mathcal{K}} U_a$, with $\mathcal{K}$ the restriction of an ideal of Step 3. Over $U_a \setminus F$ the ideal $\mathcal{K} \mathcal{O}_{Y'}$ is invertible, because $Y'$ is isomorphic to $A_a$ there. Write $\mathcal{K} \mathcal{O}_{Y'} = \mathcal{O}(-D) \mathfrak{b}'$ as in Lemma 12.7.9. Then $V(\mathfrak{b}')$ lies over $F$. K1 (Definition 12.7.10, part 1) gives a regular $W$ with a projective birational morphism $W \to Y'$ that is an isomorphism over $Y' \setminus V(\mathfrak{b}')$, such that $\mathcal{K} \mathcal{O}_W$ is invertible. By the universal property of the blowup there is a morphism $f \colon W \to A_a$ over $U_a$. It is projective, because $W \to U_a$ is projective and $A_a \to U_a$ is separated, and it is birational. Over $U_a \setminus F$, $f$ is a morphism between two copies of $A_a$ over $U_a$ that is the identity on a dense open set. $A_a$ is separated and $W$ is reduced, so $f$ is an isomorphism there. So $N_f \subseteq \alpha^{-1}(F) \subseteq \alpha^{-1}(Z^{\rm bad})$, and $\overline{N_f} \subseteq \overline{\alpha^{-1}(F)}$ misses $L \supseteq Q_a$. Lemma 12.26.20 gives (RB$_A^{\rm w}$), and Corollary 12.26.19, part 4, gives K2. $\square$

If $F$ is closed in $V_1$, for example finite, then the closure condition holds: $\alpha^{-1}(F)$ is closed in $V_2$, and it misses $L$, because $\alpha(L) \subseteq \mathrm{Sing}\, V_1$. A finite set that is closed in $U_a$ consists of closed points of $V_1$. The hypothesis $\alpha(B^{\rm bad}) \subseteq F$ is redundant: a regular $Y'$ that is isomorphic to $A_a$ over $U_a \setminus F$ forces $A_a$ to be regular there, and $B \cap A_a = B^{\rm bad}$. The lemma does not ask that $Y'$ dominates $A_a$, and it allows any change over $F$, also at the regular points of $\alpha^{-1}(F)$. So at the points of $B^{\rm bad}$ it asks less than (RB).

**Definition 12.26.44 (surface type).** Fix a choice in Step 2, and let $F \subseteq U_a$ be closed. The morphism $A_a \to U_a$ is *of surface type along $F$* if there is a coherent ideal $\mathcal{K}$ on $U_a$ with $A_a = \mathrm{Bl}_{\mathcal{K}} U_a$ such that each $q \in F$ has an open neighbourhood $U_q \subseteq U_a$ with
$$\mathcal{K}|_{U_q} = \mathcal{O}(-D_q) \cdot I_{Z_q},$$
where $D_q$ is an effective divisor and $Z_q$ is a reduced closed subscheme of $U_q$ of dimension at most 2 with $\mathrm{Sing}\, Z_q \subseteq F$.

Lean: none.

Status: definition.

This is a property of the morphism $A_a \to U_a$ near $F$. It is not a property of the analytic type of the points of $B^{\rm bad}$.

**Theorem 12.26.45 (bad points of surface type).** Assume K1, and fix a choice in Step 2. Let $F \subseteq Z^{\rm bad}$ be closed in $U_a$, with $\alpha(B^{\rm bad}) \subseteq F$ and $\overline{\alpha^{-1}(F)} \cap L = \emptyset$. If $A_a \to U_a$ is of surface type along $F$, then (RB$_A^{\rm w}$) holds, and K2 holds for the triple.

Lean: none.

Status: proved here, as an implication. It uses K1 and [CJS20, Theorem 0.2].

*Proof.* Write $\mathcal{K} = \mathcal{O}(-D) \mathcal{K}'$ on $U_a$ as in Lemma 12.7.9. This decomposition is unique: if $\mathcal{K} = \mathcal{O}(-D_1) \mathcal{K}_1$ with $V(\mathcal{K}_1)$ of codimension at least 2, then local generators of $\mathcal{K}_1$ have no common prime factor, so a local equation of $D_1$ is a greatest common divisor of local generators of $\mathcal{K}$, as in the proof of Lemma 12.7.9. On $U_q$ the subscheme $Z_q$ has codimension at least 2, so $\mathcal{K}'|_{U_q} = I_{Z_q}$. Put $U_F = \bigcup_{q \in F} U_q$ and $Z = V(\mathcal{K}') \cap U_F$, with the ideal $\mathcal{K}'|_{U_F}$. This is one reduced closed subscheme of $U_F$ of dimension at most 2, with $\mathrm{Sing}\, Z \subseteq F$.

$U_F$ is a regular excellent scheme. [CJS20, Theorem 0.2], with its "In fact" paragraph, gives a sequence $M_{i+1} = \mathrm{Bl}_{D_i} M_i$, $i = 0, \dots, n - 1$, with $M_0 = U_F$, where $D_i$ is regular and contained in the singular locus of the strict transform $Z_i$ of $Z$ in $M_i$, such that $Z_n$ is regular and the composite is an isomorphism over $U_F \setminus \mathrm{Sing}\, Z$. By induction each $D_i$ lies over $\mathrm{Sing}\, Z \subseteq F$. The preimage of $F$ in $M_i$ is closed, so it stays closed when we glue $M_i$ with $U_a \setminus F$ along the identity over $U_F \setminus F$, and $D_i$ is closed in it. So we get a sequence of blowups $Y_{i+1} = \mathrm{Bl}_{D_i} Y_i$ of $U_a$ with centers over $F$. By Lemma 12.16.34, parts 1 and 3, with $r = 1$ and $T_1 = F$, the composite $Y_n \to U_a$ is projective and birational, and an isomorphism over $U_a \setminus F$.

Define a coherent ideal $\mathcal{J}$ on $Y_n$: over the preimage of $U_F$ it is $I_{Z_n}$, and over $U_a \setminus F$ it is $\mathcal{K}' \mathcal{O}$. Over $U_F \setminus F$ both are $\mathcal{K}'$, so they glue. Put $Y' = \mathrm{Bl}_{\mathcal{J}} Y_n$, which is projective over $U_a$. Over $U_a \setminus F$ it is $\mathrm{Bl}_{\mathcal{K}'} U_a = \mathrm{Bl}_{\mathcal{K}} U_a = A_a$, because $\mathcal{O}(-D)$ is invertible, and this part is regular, because $B \cap A_a = B^{\rm bad}$ lies over $F$. Over $U_F$ it is $\mathrm{Bl}_{Z_n} M_n$, the blowup of a regular scheme along a regular closed subscheme, so it is regular [Liu, Theorem 8.1.19]. Lemma 12.26.43 applies. $\square$

The hypothesis $\mathrm{Sing}\, Z \subseteq F$ is what keeps the centers over $F$. We use [CJS20, Theorem 0.2] with its "In fact" paragraph, and not the "More precisely" paragraph of [CJS20, Theorem 0.3], which is written with complete transforms and cannot hold literally (Remark (2) after Theorem 12.16.40).

**Corollary 12.26.46 (bad points of the form $e T = g$).** Assume K1, and fix a choice in Step 2 with $\alpha(B^{\rm bad}) = \{q_1, \dots, q_m\}$ finite. Assume that each $q_j$ has an open neighbourhood $U_j \subseteq U_a$ with regular parameters $(e, r, s, t)$ at $q_j$ defined on $U_j$ and a function $g$ on $U_j$, such that the ideal of Step 3 satisfies $\mathcal{K}|_{U_j} = (e, g)$ and the surface $Z_j = V(e, g)$ has an isolated singular point at $q_j$. Then (RB$_A^{\rm w}$) holds, and K2 holds for the triple. Near $q_j$, $A_a = \mathrm{Bl}_{(e, g)} U_j$, and in its chart $g = e T$ it is $\{e T = g\}$.

Lean: none.

Status: proved here, as an implication. It uses K1 and [CJS20, Theorem 0.2].

*Proof.* Shrink $U_j$ so that $Z_j$ is regular off $q_j$ and $g \notin (e)$. $Z_j$ is a hypersurface in the regular 3-fold $V(e) \cap U_j$, so it is Cohen-Macaulay of dimension 2, and its singular set is finite, so it is normal by Serre's criterion [Mat, Theorem 23.8], and in particular reduced. (Equivalently, $g$ restricted to $V(e)$ is squarefree, since a square factor $h^2$ would give a singular curve $V(h)$.) So $(e, g) = I_{Z_j}$, and $\mathcal{K}|_{U_j} = \mathcal{O}(-0) \cdot I_{Z_j}$ with $\mathrm{Sing}\, Z_j \subseteq \{q_j\}$. The set $F = \{q_1, \dots, q_m\}$ is finite, closed in $V_1$, and contained in $Z^{\rm bad}$, so the closure condition holds (the paragraph after Lemma 12.26.43), and $A_a \to U_a$ is of surface type along $F$. Theorem 12.26.45 applies. For the last claim: $e$, $g$ is a regular sequence at $q_j$, so $e$, $e T - g$ is a regular sequence in the local rings of $\mathcal{O}_{U_j}[T]$ at the points of $V(e, eT - g)$. Regular sequences in a local ring can be permuted [Mat, Theorem 16.3]. So $e$ is a nonzerodivisor on $\mathcal{O}_{U_j}[T]/(e T - g)$ near these points, and this ring embeds in its localization at $e$, which is $\mathcal{O}_{U_j}[e^{-1}]$. Its image is $\mathcal{O}_{U_j}[g/e]$, the chart $g = e T$ of the blowup. $\square$

This covers more singular points than Lemma 12.26.37: the surface $\{g = 0\}$ may have any isolated singular point. But Corollary 12.26.46 uses K1 and gives only (RB$_A^{\rm w}$), while Lemma 12.26.37 with Lemma 12.16.34, part 4, gives (RB) at the point with no K1, for double points resolved by point blowups. The hypothesis is about the ideal $\mathcal{K}$ near $q_j$. It does not follow from the fact that a point of $B^{\rm bad}$ is analytically isomorphic to a point $e T = g$: the rest of the fibre over $q_j$ and the ideal near $q_j$ also matter.

**Example 12.26.47 (a simple elliptic surface point).** Let $p \ne 2$ and $g = r^2 + s^4 + t^4$. (For $p = 2$, $g = (r + s^2 + t^2)^2$ is not reduced.) The gradient $(2r, 4s^3, 4t^3)$ vanishes only at the origin, so the surface $\{g = 0\}$ in $\mathbb{A}^3$ has an isolated singular point.

1. One point blowup of $X_g = \{e T = g\} \subseteq \mathbb{A}^5$ does not resolve it, and no sequence of point blowups does. In the chart $s$ ($r = s r_1$, $t = s t_1$, $e = s e_1$, $T = s T_1$) the strict transform is $e_1 T_1 = r_1^2 + s^2 (1 + t_1^4)$. By Lemma 12.26.37, part 1, it is singular along the singular set of $h = r_1^2 + s^2 (1 + t_1^4)$ in the coordinates $(s, r_1, t_1)$, with $e_1 = T_1 = 0$. The gradient of $h$ is $(2 s (1 + t_1^4), 2 r_1, 4 s^2 t_1^3)$, and it vanishes on $\{h = 0\}$ exactly on the line $s = r_1 = 0$. So the singular set on the exceptional divisor is a curve. The chart $t$ is the same with $s$ and $t$ exchanged. In the chart $r$ the strict transform of the surface is $1 + r^2 (s_1^4 + t_1^4) = 0$, which misses the exceptional divisor, and the charts $e$ and $T$ are regular (Lemma 12.26.37, part 2). A point blowup is an isomorphism off its center, so a curve of singular points is never removed by point blowups.
2. The surface $Z = \{e = 0, g = 0\} \subseteq \mathbb{A}^4$, in the coordinates $(r, s, t, e)$, is resolved by two blowups over the origin with regular centers in the singular loci. After the blowup of the origin, its strict transform is $\{e_1 = 0, h = 0\}$ in the chart $s$, singular exactly along the line $C = \{s = r_1 = e_1 = 0\}$, and the same in the chart $t$. These two lines form the line $\{R = E = 0\}$ in the exceptional $\mathbb{P}^3$, a regular closed curve over the origin. In the chart $r$ the strict transform misses the exceptional divisor, and in the chart $e$ the strict transform of $\{e = 0\}$ is empty. Blow up $C$. In the chart $s$ ($r_1 = s r_2$, $e_1 = s e_2$) the strict transform is $r_2^2 + 1 + t_1^4 = 0$, whose gradient $(2 r_2, 4 t_1^3)$ vanishes only where the equation has the value 1. In the chart $r_1$ ($s = r_1 s_2$, $e_1 = r_1 e_2$) it is $1 + s_2^2 (1 + t_1^4) = 0$, which is regular in the same way. In the chart $e_1$ it is empty. So the strict transform of $Z$ is regular.

So for a bad point that is the chart $g = e T$ of $\mathrm{Bl}_{(e, g)} U_a$ near $q$, as in Corollary 12.26.46, K1 gives (RB$_A^{\rm w}$) and K2, although Lemma 12.26.37 does not apply.

Lean: none.

Status: proved here. The computations were also checked by computer for $p = 3, 5, 7$.

**Example 12.26.48 (bad points that are not hypersurface points).** In the test triple replace $V_0$ by the normalization $V_0^{\rm w}$ of $\mathrm{Bl}_{\mathfrak{a}} V_1'$, where $\mathfrak{a}$ is the ideal generated by $e^3$ and $g^2$ (two forms of degree 6). Over $U_1$ we have $V_1' = V_1$ and $V(\mathfrak{a}) \cap U_1 = S^\circ$. $V_0^{\rm w}$ is a normal projective model that dominates $V_1$. Take $J = \mathcal{O}$ in Step 2, so $V_2 = V_0^{\rm w}$.

1. Near a point $x$ of $S^\circ \setminus \{q, q'\}$, $e$ and $g$ are part of a regular system of parameters, so $\varphi = (e, g)$ is a smooth morphism from a neighbourhood of $x$ to $\mathbb{A}^2$, and $\mathfrak{a} = \varphi^{-1}(u^3, v^2) \mathcal{O}$. Blowups commute with flat base change, and normalization commutes with smooth base change. So $V_0^{\rm w}$ is smooth over the toric surface $X_t$, the normalization of $\mathrm{Bl}_{(u^3, v^2)} \mathbb{A}^2$, near the fibre over $x$. It is a product $\mathbb{A}^2 \times X_t$ étale locally, or formally, but not Zariski locally in general.
2. $X_t$ is the toric surface of the normal fan of the Newton polygon of $(u^3, v^2)$, with rays $(1, 0)$, $(2, 3)$ and $(0, 1)$. The cone $\sigma_1 = \mathrm{cone}((1, 0), (2, 3))$ has index 3. The dual cone $\{m_1 \ge 0, 2 m_1 + 3 m_2 \ge 0\}$ has the Hilbert basis $(0, 1)$, $(1, 0)$, $(2, -1)$, $(3, -2)$, so the point has embedding dimension 4. No $m$ has $\langle m, (1, 0) \rangle = \langle m, (2, 3) \rangle = 1$, because that needs $3 m_2 = -1$. So the point is not Gorenstein, and it is the cyclic quotient singularity $\frac{1}{3}(1, 1)$. The cone $\sigma_2 = \mathrm{cone}((2, 3), (0, 1))$ has index 2, and $m = (-1, 1)$ has $\langle m, (2, 3) \rangle = \langle m, (0, 1) \rangle = 1$, so it is Gorenstein: an $A_1$ point.
3. So $Z_\alpha = S^\circ$ is again one bad component, and $B^{\rm bad}$ contains two surfaces over $S^\circ \setminus \{q, q'\}$: one of points of type $\frac{1}{3}(1, 1) \times \mathbb{A}^2$ and one of points of type $A_1 \times \mathbb{A}^2$. The points of the first surface have embedding dimension 6 and are not Gorenstein. So they are not hypersurface points, and they are not of the form $e T = g$.

Lean: none.

Status: proved here, given the standard facts on the normalized blowups of monomial ideals and on normalization under smooth base change. The toric data were also checked by computer.

For part 3, the morphism $V_0^{\rm w} \to V_1'$ is an isomorphism over the generic point of $E$, where $\mathfrak{a}$ is invertible, so $\alpha(L) = \{P\}$ as in Proposition 12.26.32. The fibres over $S^\circ$ have positive dimension, and $V_0^{\rm w} \to V_1$ is an isomorphism over $U_1 \setminus S$, so $Z_\alpha = S^\circ$ (Proposition 12.23.3). The description in part 2 holds in every characteristic, because the singularities are given by the cones.

**Proposition 12.26.49 (no choice makes Example 12.26.48 of surface type).** In Example 12.26.48, for every choice in Step 2 in the wide sense and every $q \in S^\circ$, there is no open neighbourhood $U_q \subseteq U_a$ of $q$ with $\mathcal{K}|_{U_q} = \mathcal{O}(-D_q) I_{Z_q}$, $Z_q$ reduced of dimension at most 2, for an ideal $\mathcal{K}$ with $A_a = \mathrm{Bl}_{\mathcal{K}} U_a$. So Theorem 12.26.45 cannot be reached by choices in Step 2 for this triple.

Lean: none.

Status: proved here.

*Proof.* Let $v$ be the valuation of the exceptional ray $(2, 3)$, that is, the monomial valuation with $v(e) = 2$ and $v(g) = 3$ at the generic point $\xi$ of $S$. It is the valuation of the one exceptional prime divisor of $V_0^{\rm w}$ over $S$. Every choice $V_2$ dominates the normal $V_0^{\rm w}$, and a proper birational morphism onto a normal variety is an isomorphism over the points of codimension 1: the local ring there is a discrete valuation ring, the valuative criterion lifts its spectrum to $V_2$, and the local ring of $V_2$ at the image of the closed point lies between the two rings, so it is equal to them. So $v$ is the valuation of a prime divisor of $V_2$ over $\xi \in U_a$. Suppose that $\mathcal{K}|_{U_q} = \mathcal{O}(-D_q) I_{Z_q}$ as in the statement. Then $V(\mathcal{K}') \cap U_q = Z_q$, so $Z_q = Z_\alpha \cap U_q = S \cap U_q$ as sets (Proposition 12.23.3), and $I_{Z_q} = I_S$ because $Z_q$ is reduced. Near $\xi$, $I_S = (e, g)$, and $\mathrm{Bl}_S$ is regular there with one prime divisor over $\xi$, the exceptional divisor, whose valuation has value 1 on $e$. Since $v(e) = 2$, this is a contradiction. $\square$

**Remark 12.26.50 (a choice for Example 12.26.48, and Target T8).** For the fixed choice $J = \mathcal{O}$, a toric resolution along the two singular surfaces cannot be part of the model $Y'$ of Lemma 12.26.43. Indeed $A_a$ is singular along these surfaces, so $F$ would contain $S^\circ$, and then $\overline{\alpha^{-1}(F)}$ meets $L$. But the resolution can be made by a choice in Step 2. Let $\Sigma$ be the reduced singular locus of $V_0^{\rm w}$ and take $J' = I_\Sigma$. It restricts to $\mathcal{O} = J$ on $U_0$, so it is a choice in the wide sense (Definition 12.23.2). Over $S^\circ \setminus \{q, q'\}$, $\Sigma$ is the preimage of the two fixed points of $X_t$, and the blowup of their maximal ideals is regular: in terms of fans it adds the rays $(1, 1)$ and $(1, 2)$, and the cones $\mathrm{cone}((1, 0), (1, 1))$, $\mathrm{cone}((1, 1), (2, 3))$, $\mathrm{cone}((2, 3), (1, 2))$ and $\mathrm{cone}((1, 2), (0, 1))$ have determinant 1. Blowups commute with flat base change, and normalization with smooth base change, so the new $V_2$ is regular over $S^\circ \setminus \{q, q'\}$. For the new choice $\alpha(B^{\rm bad}) \subseteq \{q, q'\}$, which is finite and closed in $V_1$, so the closure hypothesis of Lemma 12.26.43 holds. What remains is its agreement hypothesis at the points over $q$ and $q'$. These points are not toric: at $q$ the pair $(U_1, S)$ is not toric for any regular system of parameters, even formally, because a torus invariant subvariety of a smooth toric variety is smooth, and $S$ has a cone point at $q$. So the model $Y'$ over $q$ and $q'$ stays open here. Section 12.39 constructs it by a method that is not toric (Theorem 12.39.24). For Target T8 the example is handled anyway. The triple keeps $V_1$, with $\mathrm{Sing}\, V_1 = \{P\}$. Lemma 12.26.39, case 1, allows $V_1^+ = \mathrm{Bl}_P V_1 = V_1'$, which is regular (Lemma 12.26.31, part 1), and Corollary 12.23.7 (b) gives K2 for $(V_0^{\rm w}, V_1')$. So K1 gives $\mathrm{Fund}_4$ for $(V_0^{\rm w}, V_1')$, and so for $(V_0^{\rm w}, V_1)$.

Lean: none.

Status: a remark. Its claims are proved in the remark, except the open model $Y'$.

We say that a closed point $y$ of a variety is *of the form $e T = g$* if $\hat{\mathcal{O}}_y \cong k[[r, s, t, e, T]] / (e T - g)$ for some nonzero $g \in (r, s, t)^2 \subseteq k[[r, s, t]]$. Idea (d) for a triple is the statement: *some choice in Step 2 has every point of $B^{\rm bad}$ closed and of the form $e T = g$*.

$\mathrm{H}_{\rm iso}(k)$ is the statement: let $X$ be a normal quasi-projective 4-fold over $k$, let $x$ be a closed point with $X \setminus \{x\}$ regular, and let $X \to U$ be a projective birational morphism onto a regular quasi-projective 4-fold that is an isomorphism over $U \setminus \{w\}$, where $w$ is the image of $x$. Put $R = \hat{\mathcal{O}}_{X, x}$. Then there is an ideal $\mathfrak{b} \subseteq R$ that is invertible on $\operatorname{Spec} R \setminus \{\mathfrak{m}_R\}$ such that each singular point over $\mathfrak{m}_R$ of the normalization of $\mathrm{Bl}_{\mathfrak{b}} \operatorname{Spec} R$ is a closed point of the form $e T = g$.

**Proposition 12.26.51 (idea (d) implies $\mathrm{H}_{\rm iso}$).** If idea (d) holds for every triple over $k$, then $\mathrm{H}_{\rm iso}(k)$ holds.

Lean: none.

Status: proved here, as an implication, given [Mat, Theorem 23.9] and the excellence of varieties.

*Proof.* Let $(X, x)$, $U$ and $w$ be as in $\mathrm{H}_{\rm iso}(k)$. By Lemma 12.7.6, $X \cong \mathrm{Bl}_{\mathfrak{b}_U} U$ for a coherent ideal $\mathfrak{b}_U$ with $V(\mathfrak{b}_U) \subseteq \{w\}$. Near $w$ it is $\mathfrak{m}_w$-primary, so it contains $\mathfrak{m}_w^N$ for some $N$.

Transplant. In the test triple choose a closed point $q_2 \in S^\circ \setminus \{q, q'\}$ and a closed point $w'$ of $V_0$ over $q_2$. It is a regular point. Since $k$ is algebraically closed, there is an isomorphism $\phi \colon \hat{\mathcal{O}}_{U, w} \to \hat{\mathcal{O}}_{V_0, w'}$ of power series rings in four variables. The ideal $\phi(\mathfrak{b}_U \hat{\mathcal{O}})$ contains the $N$-th power of the maximal ideal, so it is the completion of a unique $\mathfrak{m}_{w'}$-primary ideal of $\mathcal{O}_{V_0, w'}$, and this extends to a coherent ideal $\mathfrak{b}'$ on $V_0$ with cosupport $\{w'\}$. Put $V_0^\flat = \mathrm{Bl}_{\mathfrak{b}'} V_0$. Blowups commute with the flat base change to the completions, so $V_0^\flat \times_{V_0} \operatorname{Spec} \hat{\mathcal{O}}_{V_0, w'} \cong X \times_U \operatorname{Spec} \hat{\mathcal{O}}_{U, w}$ over $\phi$. The morphisms from the completions are regular, because varieties are excellent. Normality and regularity ascend and descend along them [Mat, Theorem 23.9]. So $V_0^\flat$ is normal, its singular locus near the fibre over $w'$ is one closed point $x'$ that corresponds to $x$, and $\hat{\mathcal{O}}_{V_0^\flat, x'} \cong R$. Away from $w'$, $V_0^\flat = V_0$. So $V_0^\flat$ is a normal projective model that dominates $V_1$, with $\mathrm{Sing}\, V_0^\flat = \{z, z', x'\}$, and $(V_0^\flat, V_1, N^\flat)$, with the largest set $N^\flat$, is a triple as in $\mathrm{Fund}_4$.

The choices. $\Gamma = V_0^\flat$, so $I = \mathcal{O}$, every output of K1 in Step 2 has $W_0 = U_0^\flat$, and $J$ is invertible on $U_0^\flat$. It need not be $\mathcal{O}$. Let $J'$ be any coherent extension. Near $x'$ the ideal $J'$ is invertible off $x'$, so $V_2$ near the fibre over $x'$ is the normalization of $\mathrm{Bl}_{J'} V_0^\flat$, and it is an isomorphism off $x'$. Every singular point of $V_2$ over $x'$ lies in $A$, over $q_2 \in S^\circ$. As in Proposition 12.26.32, $Z_\alpha = S^\circ$ for every choice, and its closure contains $P \in \alpha(L)$, because the change is far from $P$ and $\alpha(L)$ depends only on the triple near $P$ (Lemma 12.26.40). So if $V_2$ has a singular point over $S^\circ$, then $S^\circ$ is bad and this point lies in $B^{\rm bad}$. Now take a choice as in idea (d). Then every singular point of $V_2$ over $x'$ is a closed point of the form $e T = g$.

Back to $R$. Base change along $\operatorname{Spec} R \to \operatorname{Spec} \mathcal{O}_{V_0^\flat, x'}$: the ideal $\mathfrak{b} = J' R$ is invertible on the punctured spectrum, because a non-maximal prime of $R$ contracts to a non-maximal prime. Blowups commute with this flat base change, and the base change of the normal $V_2$ is normal [Mat, Theorem 23.9], so it is the normalization of $\mathrm{Bl}_{\mathfrak{b}} \operatorname{Spec} R$. Its fibre over $\mathfrak{m}_R$ is the fibre of $V_2$ over $x'$, regularity corresponds at the points of this fibre, and the complete local rings at the closed points agree. So $\mathfrak{b}$ has the property of $\mathrm{H}_{\rm iso}(k)$. $\square$

$\mathrm{H}_{\rm iso}$ is a partial resolution statement for isolated 4-fold singular points that come from point modifications of regular 4-folds. In characteristic 0 it follows from resolution of singularities. We know no proof in characteristic $p$. The class contains points that are not hypersurface points, for example toric points from monomial ideals. Toric points can be resolved, so they do not refute $\mathrm{H}_{\rm iso}$. So idea (d) cannot be proved with the resolution of surfaces alone. Theorem 12.26.45 also allows bad points of surface type. We do not state the analogue of $\mathrm{H}_{\rm iso}$ for them, because surface type is a property of $A_a \to U_a$, not of the germ.

### What stays open

**Problem 12.26.52 (what is open).**

1. Does K1 imply (RB$_A^{\rm w}$) for every choice in Step 2? By Lemma 12.26.20 this asks, when $Q_a \ne \emptyset$, for a resolution of $A_a$ that is an isomorphism over $A^\circ$ and whose non-isomorphism locus has a closure that misses $Q_a$.
2. The local resolution of isolated 4-dimensional singular points by blowups over the point (Remark (4) after Corollary 12.16.35). With Corollaries 12.26.8 and 12.26.19, part 3, it would give (RB) and (RB$_A$) whenever $B^{\rm bad}$ is finite.
3. A global triple of the shape of the test triple whose surface $S$ has a $D_4$, $E_6$ or $E_8$ point, or a point that is not rational, at a point of $\alpha(B)$. The local repair at the $D_4$, $E_6$ and $E_8$ germs is given in Section 12.43 (Corollary 12.43.11), and the global triple is still open.
4. A triple in which the criteria of Theorem 12.23.6 and Proposition 12.26.22 differ.
5. Conjecture 12.26.30, with its three unchecked points.
6. Whether a sequence of preliminary modifications (Lemma 12.26.39) and a choice in Step 2 always removes the configuration. By Proposition 12.26.9, a triple where no such sequence works would disprove $\mathrm{Res}_4^{\rm iso, pr}(k)$.
7. Whether $\mathrm{Fund}_4$ models can be chosen to be isomorphisms over $U_0 \setminus V(I')$ (Remark 12.26.12).
8. $\mathrm{H}_{\rm iso}(k)$ in characteristic $p$, and the weaker agreement hypothesis of Lemma 12.26.43 at isolated bad points: a regular model of $U_a$ near $q$ that agrees with $A_a$ off $q$.
9. The model $Y'$ of Lemma 12.26.43 at the points over $q$ and $q'$ in Example 12.26.48, for the choice of Remark 12.26.50.

Lean: none.

Status: open, except item 9, which is settled in Section 12.39 (Corollary 12.39.25).

To sum up, the freedom in Step 2 removes the configuration of Theorem 12.23.6 whenever the bad points $B^{\rm bad}$ have a resolution with the isomorphism clause of (RB), and under K1 the weaker inputs (RB$_A$) and (RB$_A^{\rm w}$) on $A_a$ suffice for K2. These inputs are resolution statements, not principalization statements, and K1 used as a black box does not give them (Propositions 12.26.26 and 12.26.28). In the explicit non-toric test triple one point blowup at each bad point gives all of them. Under K1, bad points of surface type are handled by the resolution of surfaces (Theorem 12.26.45). The general case reduces to resolution statements at the bad points, and in one form to $\mathrm{H}_{\rm iso}$, which is open in characteristic $p$.

### Exercises

1. Show that $B^{\rm bad}$ is open and closed in $B$, and give an example where $B^{\rm bad} \ne B$. Hint: Lemma 12.23.5, part 1, and the disjoint closed sets $\alpha^{-1}(Z^{\rm bad})$ and $\alpha^{-1}(Z^{\rm good})$. For the example, take a component of $Z_\alpha$ that meets $\alpha(B)$ and is closed in $V_1$.
2. In Remark 12.26.14, check that $Z_\alpha = \{x\}$ and that $\alpha^{-1}(x)$ lies in $\pi^{-1}(U_0)$. Hint: $V_0 = \mathrm{Bl}_x \mathbb{P}^4$ is regular, so $U_0 = V_0$.
3. In Example 12.26.16, compute $\mathfrak{a} \mathcal{O}$ in the chart $z = e$, $x = e x'$, $y = e y'$, $w = e w'$ of the point blowup, and show that it is $e^2 \mathcal{O}$. Hint: both factors of $\mathfrak{a}$ contain $z = e$, so each becomes $e$ times the unit ideal.
4. Show that if $Z^{\rm bad} = \emptyset$, then (RB$_A$) holds trivially, and that Proposition 12.26.18 then reduces to Theorem 12.23.6. Hint: $U_a = U_1 \setminus Z_\alpha$ and $A_a = A^\circ$, which is regular.
5. In Lemma 12.26.31, part 2, check directly that the point $[1:0:0:-1:0:0]$ lies on $S$ and that $S$ is regular there. Hint: in the chart $c = -1$ the equation $a d - b c = 0$ gives $b = -a d$, and $\partial g / \partial x_0 = b - 1$.
6. Let $g = r s + t^4$ (an $A_3$ point). Show that one point blowup of the surface $\{g = 0\}$ leaves one singular point, of type $A_1$, and that a second point blowup resolves it. Deduce with Lemma 12.26.37 that $X_g$ is resolved by two rounds of point blowups. Hint: in the chart $t$, $r = t r'$, $s = t s'$, the strict transform is $r' s' + t^2$.
7. Let $p \ne 2$ and $g = r^2 + s^4 + t^4$. Show directly that the strict transform of $\{g = 0\}$ in the chart $s$ of the point blowup is singular along a curve. Hint: Example 12.26.47, part 1.
8. Let $V$ be a regular 4-fold and $S \subseteq V$ a surface that is a local complete intersection and regular at a point $x$. Show that the exceptional divisor of $\mathrm{Bl}_S V$ is a $\mathbb{P}^1$-bundle over a neighbourhood of $x$ in $S$. Hint: the normal bundle of $S$ has rank 2, and the exceptional divisor is its projectivization.
9. Let $f \colon X \to Y$ be a separated morphism and $s \colon Y \to X$ a section. Show that $s$ is a closed immersion. Hint: $s$ is the base change of the diagonal $X \to X \times_Y X$ along $(s \circ f, \mathrm{id}) \colon X \to X \times_Y X$, or see [Har, Chapter II, Exercise 4.8].
10. Let $R$ be a regular local ring and $e, g$ a regular sequence in $R$. Show that the chart $g = e T$ of $\mathrm{Bl}_{(e, g)} \operatorname{Spec} R$ is $\operatorname{Spec} R[T] / (e T - g)$. Hint: the proof of Corollary 12.26.46.

### What this section does not prove

- It does not prove that the freedom in Step 2 always removes the configuration of Theorem 12.23.6 (Problem 12.23.28, part 2), and it gives no triple where it cannot.
- It does not prove that the inputs (RB), (RB$_A$) or (RB$_A^{\rm w}$) are necessary for K2 (Remark 12.26.7).
- It does not prove the converse of Corollary 12.26.8: that (RB) with a finite $B^{\rm bad}$ gives local resolutions by blowups over the points of $B^{\rm bad}$.
- It does not prove K1 $\Rightarrow$ (RB$_A^{\rm w}$) (Problem 12.26.52, part 1).
- It does not prove Conjecture 12.26.30.
- It does not prove $\mathrm{H}_{\rm iso}$, and it does not construct the model $Y'$ of Lemma 12.26.43 at the points over $q$ and $q'$ in Example 12.26.48.
- It does not use the claim of the research note that the transforms in a third step of Example 12.26.47 become monomial. That claim was not refereed.
- It does not prove the cited results: [Hir64], [CP08], [CP09], [CJS20, Theorem 0.2], [BR19], [Ber17], [Lip69], [SGA2, Exposé XI, Corollaire 3.14], [EGA4, Corollaire 21.12.12 and Proposition 7.8.3], [Liu, Theorem 8.1.19], the facts of [CLS] and [Mat] that it cites, and the facts of [Har] that it uses. It uses the standard facts that normalization commutes with smooth base change and that the normalized blowup of a monomial ideal is the toric variety of the normal fan of its Newton polyhedron, without a reference number.
- No item of this section is in Lean.

### Status

- Lemmas 12.26.1, 12.26.2, 12.26.4, 12.26.15, 12.26.17, 12.26.20, 12.26.21, 12.26.31, 12.26.37, 12.26.39, 12.26.40 and 12.26.41, Propositions 12.26.9, 12.26.11, 12.26.26, 12.26.28, 12.26.29, 12.26.32 to 12.26.36, 12.26.42 and 12.26.49, Corollary 12.26.8, and Examples 12.26.16, 12.26.47 and 12.26.48 are proved here. Lemma 12.26.25 and Proposition 12.26.36 use [EGA4, Corollaire 21.12.12]. Lemma 12.26.31, part 5, and Proposition 12.26.33 use [SGA2, Exposé XI, Corollaire 3.14].
- Theorem 12.26.6, Propositions 12.26.13, 12.26.18, 12.26.22, 12.26.24 and 12.26.51, Corollaries 12.26.19, 12.26.23 and 12.26.46, Lemma 12.26.43 and Theorem 12.26.45 are proved here, as implications. The parts that assert the existence of Construction pairs, or that use K1, are conditional on K1. Theorem 12.26.45 and Corollary 12.26.46 also use [CJS20, Theorem 0.2].
- Definitions 12.26.3, 12.26.5 and 12.26.44 are definitions. Remarks 12.26.7, 12.26.10, 12.26.12, 12.26.14, 12.26.27, 12.26.38 and 12.26.50 are remarks. Remark 12.26.27 is a heuristic.
- Conjecture 12.26.30 and Problem 12.26.52 are open.
- The section comes from three research notes of this project, on the freedom in Step 2, on (RB$_A$) and (RB$_A^{\rm w}$) with an explicit test triple, and on the choices and $Q_a$, and from their three referee reports. One referee has checked the proofs. No outside expert has read them yet. The section uses only the items that the reports mark as safe, with the fixes that they ask for.
- We made these corrections to the notes, after their referee reports. (1) The removal of the configuration suffices for K2, and the section does not say that it is necessary; the equivalence with (RB) for some choice is stated as a tautology (Remark 12.26.7). (2) In Proposition 12.26.13, part 3, the hypothesis of part 2 fails whenever $Z$ contains an L-reaching component, and not only then (Remark 12.26.14). (3) The note's remark that case (R) supplies input to (RB) is replaced by Remark 12.26.14: case (R) holds for every $p \ge 7$ (Theorem 12.22.36), and it gives no input to (RB). (4) The note's statement $\mathrm{R}^{\rm reg}_{\rm proj}$ is the statement $\mathrm{Res}_4^{\rm iso, pr}(k)$ of Section 12.19 (Proposition 12.26.9). (5) The tame quotient statement stays a conjecture (Conjecture 12.26.30), with purity of the branch locus, with $\mathrm{Sing}\, V_2$ only contained in the image of the non-free locus, with Lemma 12.26.1 in place of (RB), with the step through Zariski's Main Theorem, and with a third unchecked point. (6) The note's "meaning" of Proposition 12.26.26 is a remark (Remark 12.26.27). (7) A sign in the proof of Lemma 12.26.31, part 2, is corrected: in the chart $c = -1$, $b = -a d$ and $\partial g / \partial x_0 = -1$. (8) Proposition 12.26.32, part 1, states that $V_2 = V_0$ for every standard choice, because $V_0$ is locally factorial (Lemma 12.26.31, part 5). (9) Proposition 12.26.33 makes the faithful flatness of $O' \to A' \to A'[[t]]$ explicit and proves the descent of factoriality. (10) Lemma 12.26.37 is stated over regular rings and with no isolatedness hypothesis. (11) The note's table of surface singularities is dropped. Its counts were not verified, and Remark 12.26.38 and Exercise 6 replace it. (12) Lemma 12.26.41 states $\tilde Z \cap U_1^+ \subseteq Z_\alpha^+$ and concludes only that the component is L-reaching. (13) In Proposition 12.26.42 the singular set has codimension 3, the choice $J' = I^+$ is justified, and a vague clause is dropped. (14) Theorem 12.26.45 uses one global $Z$ from the uniqueness in Lemma 12.7.9, cites [CJS20, Theorem 0.2] with its "In fact" paragraph, defines surface type (Definition 12.26.44), restricts the case $e T = g$ to Corollary 12.26.46, and qualifies the comparison with Lemma 12.26.37. (15) Example 12.26.48 lists both singular surfaces and says that the product structure holds étale locally. (16) Proposition 12.26.51 transplants $X$ through an isomorphism of completions and uses only that $J$ is invertible. (17) The referee's observation on Example 12.26.48 is Remark 12.26.50. (18) The wording of idea (b) follows Remark 12.23.19 (d). (19) The redundant hypothesis of Lemma 12.26.43 is pointed out after it.
- In the note on the freedom in Step 2, Lemma 2.1 is Lemma 12.26.1, part 1, Lemma 2.2 is Lemma 12.26.2 with Proposition 12.23.3, Definition 2.3 is Definition 12.26.3, Lemma 2.4 is Lemma 12.26.4, part 5, Theorem 3.1 is Theorem 12.26.6, Corollary 3.3 is Corollary 12.26.8, Proposition 3.4 is covered by Proposition 12.23.25 and Remark 12.26.12, Proposition 3.5 is Remark 12.26.7, Proposition 4.1 is Proposition 12.26.9, Proposition 4.2 is Proposition 12.26.11, Proposition 4.3 is Proposition 12.26.29 and Conjecture 12.26.30, Proposition 5.1 is Proposition 12.26.13, Remark 5.2 is part of Remark 12.26.14, Lemma 5.3 is Lemma 12.26.1, part 2, Lemma 5.4 is Lemma 12.26.15, Example 5.5 is Example 12.26.16, Lemma 5.6 is Lemma 12.26.17, and Remark 5.7 is Remark 12.26.12. In the note on (RB$_A$), Section 2 is Proposition 12.26.18 and Corollary 12.26.19, Lemma 3.1 is Lemma 12.26.20, Lemma 3.2a is Lemma 12.26.21, Proposition 3.2 is Proposition 12.26.22, Corollary 3.3 is Corollary 12.26.23, Proposition 3.4 is Proposition 12.26.24, Lemma 3.5 is Lemma 12.26.25, Proposition 3.6 is Proposition 12.26.26 and Remark 12.26.27, Proposition 3.7 is Proposition 12.26.28, Lemma 4.1 is Lemma 12.26.31, Propositions 4.2 to 4.6 are Propositions 12.26.32 to 12.26.36, and Lemma 4.8 is Lemma 12.26.37. In the note on the choices and $Q_a$, Lemma 1.1 is Lemma 12.26.39, Lemma 2.1 is Lemma 12.26.40, Lemma 2.2 is Lemma 12.26.41, Proposition 2.3 is Proposition 12.26.42, Lemma 3.1 is Lemma 12.26.43, Theorem 3.2 is Definition 12.26.44, Theorem 12.26.45 and Corollary 12.26.46, Example 3.3, items 1 and 2, is Example 12.26.47, Example 3.4 is Example 12.26.48, Proposition 3.5 is Proposition 12.26.49, and Proposition 3.6 is Proposition 12.26.51.

### Notes and references

- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Theorem 7.17 (through Corollary 12.32.14 in Lemma 12.26.1) and Proposition 7.14, in Lemma 12.26.1 and Proposition 12.26.32; Exercise 4.9, in Lemma 12.26.1 and Proposition 12.26.18; Exercise 4.8 (a section of a separated morphism is a closed immersion), in Lemma 12.26.2 and Proposition 12.26.35; Corollary 7.15 (strict transforms), in Proposition 12.26.26 and Lemma 12.26.37; Proposition 6.11 (Weil and Cartier divisors on locally factorial schemes), in Proposition 12.26.32; Chapter III, Exercise 5.5 (complete intersections are connected), in Lemma 12.26.31.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Theorem 8.1.19, the blowup of a regular scheme along a regular closed subscheme is regular, in Lemma 12.26.39, Proposition 12.26.42 and Theorem 12.26.45. The number is taken from Section 12.23, and we did not recheck it.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorems 7.10 and 7.11 (flat modules and Hom under flat base change), Theorem 20.1 (height one primes and factoriality), in Proposition 12.26.33; Theorem 20.3 (regular local rings are factorial), in Lemma 12.26.31; Theorem 23.8 (Serre's criterion), in Lemma 12.26.31 and Corollary 12.26.46; Theorem 23.9 (normality and regularity under flat local maps with regular fibres), in Proposition 12.26.51; Theorem 14.2, in Lemma 12.26.37; Theorem 16.3 (permutation of regular sequences), in Corollary 12.26.46. The numbers were recalled, and not all were rechecked.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties (2011). Used: Theorem 1.3.12, Proposition 3.3.9, Theorem 3.2.6, Propositions 4.1.2 and 4.2.2, in Proposition 12.26.33; Theorem 11.1.9, through Proposition 12.23.25, in Proposition 12.26.29. The numbers were recalled, and not all were rechecked.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: Corollaire 21.12.12 (the purity theorem of van der Waerden), in Lemma 12.26.25; Proposition 7.8.3 (excellent rings), in Lemma 12.26.31. We did not recheck the numbers.
- [SGA2] A. Grothendieck, Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2), Exposé XI, Corollaire 3.14 (a complete intersection that is factorial in codimension at most 3, in particular regular in codimension at most 3, is factorial). Used in Lemma 12.26.31 and Proposition 12.26.33.
- [Fos73] R. M. Fossum, The Divisor Class Group of a Krull Domain, Springer (1973). Used: as context for class groups under faithfully flat extensions, in Proposition 12.26.33.
- [Lip69] J. Lipman, Rational singularities, with applications to algebraic surfaces and unique factorization, Publ. Math. IHÉS 36 (1969), 195-279. Used: in Remark 12.26.38 only.
- [BR19] D. Bergh and D. Rydh, Functorial destackification and weak factorization of orbifolds, arXiv:1905.00872. Used: the abstract, in Conjecture 12.26.30.
- [Ber17] D. Bergh, Functorial destackification of tame stacks with abelian stabilisers, Compositio Math. 153 (2017), arXiv:1409.5713. Used: Theorem 1.2, in Conjecture 12.26.30.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Used: in Remark 12.26.10.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: in Remark 12.26.10, as in Remark 12.23.26.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Used: with [CP08], in Remark 12.26.10.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270 (2020), arXiv:0905.2191. Used: Theorem 0.2 with its "In fact" paragraph (canonical embedded resolution of reduced excellent schemes of dimension at most 2, by blowups along regular centers in the singular loci of the strict transforms, with an isomorphism over the regular locus), in Theorem 12.26.45 and Corollary 12.26.46.
