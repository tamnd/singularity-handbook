---
title: The statement and the plan
nodes: [SG0000001J, SG0000001H, SG000000BQ, SG000000BS, SG000000BV, SG000000C6, SG000000C9]
sources: [Zar44, Cut09, CP19, Tem13, NS14, CM17, Har, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement and the plan

This section states Target T8 and puts it into the map of the open problem. It defines the two layers of the problem over a field, it compares the forms of local uniformization, and it proves two reductions. The first reduction says that Target T8 is as hard as resolution once local uniformization is known (Proposition 12.1.6). The second reduction says that the fundamental theorem of Zariski in dimension 4, $\mathrm{Fund}_4$, gives Target T8 over an algebraically closed field (Proposition 12.1.7). Then the section names the open steps as three kernels K1, K2 and K4, and it gives the map of the proof.

### Setting

In this chapter $p$ is a prime and $k$ is a field. In each statement we say if $k$ has characteristic $p$, if $k$ is perfect, or if $k$ is algebraically closed. A function field $F/k$ is a finitely generated field extension. A valuation of $F/k$ is a valuation ring $\mathcal{O}_\nu$ of $F$ with $k \subseteq \mathcal{O}_\nu$. We write $\mathfrak{m}_\nu$ for its maximal ideal. A local ring $R \subseteq F$ is *dominated* by $\mathcal{O}_\nu$ if $R \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_\nu \cap R = \mathfrak{m}_R$.

A *model* of $F/k$ is an integral separated scheme of finite type over $k$ together with an identification of its function field with $F$ over $k$. An *affine model* is a finitely generated $k$-subalgebra $A \subseteq F$ with fraction field $F$. A morphism of models is *birational* if it maps the generic point to the generic point and induces the identity of $F$. The *center* of $\nu$ on a model $X$ is a point $x$ such that $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$. We write $\operatorname{ZR}_X$ for the set of the valuations of $F/k$ with a center on $X$, and $\operatorname{Reg}(X)$ for the set of the regular points of $X$. Section 12.2 proves the facts on centers that this section uses: a center is unique (Proposition 12.2.5), it exists on a proper model, and a birational morphism maps centers to centers (Proposition 12.2.8). Section 2.9 uses the same conventions.

### The statement

**Conjecture 12.1.1 (Target T8).** Let $p$ be a prime, let $k$ be a field of characteristic $p$, and let $X$ be an integral variety of dimension 4 over $k$. Assume that each valuation of $k(X)/k$ with a center on $X$ has local uniformization (Definition 12.1.3, part 1). Then there is a proper birational morphism $X' \to X$ with $X'$ regular.

Node: SG0000001J · Lean: `Singularity.T8Statements.PatchFour`, with the Zariski models of Definition 12.2.14 in place of varieties. It is stated and open.

The Lean statement is in the file `Singularity/Valuation/T8Statements.lean`. The global form, Conjecture 2.7.13, is `Singularity.resolution_of_localUniformization_four`, which is stated and not proved.

Status: open for each prime $p$. This is Conjecture 2.9.7, $\mathrm{Patch}_4$ in Form 1.

The hypothesis is local: it is a condition on each valuation, one at a time. The conclusion is global: it asks for one model on which all valuations of $\operatorname{ZR}_X$ have a regular center at the same time. The passage from the local condition to the global conclusion is called *patching*. Zariski did it in dimension at most 3 in characteristic 0 [Zar44], and Cutkosky did it for threefolds over an algebraically closed field of each characteristic [Cut09, Theorem 15.1 and Corollary 15.2] (Theorem 2.9.4). In dimension 4 no proof by patching is known, in any characteristic. Temkin writes that "it is unknown if one can reduce global desingularization to local uniformization in higher dimensions" [Tem13, Section 1.2(ii)].

### The two layers

**Definition 12.1.2 (the two layers over a field).** Let $k$ be a field and let $n \ge 1$.

1. $\mathrm{LU}_n(k)$ is the statement: for each function field $F/k$ of transcendence degree $n$, each valuation of $F/k$ has local uniformization (Definition 12.1.3, part 1).
2. $\mathrm{Res}_n(k)$ is the statement: each integral variety $X$ of dimension $n$ over $k$ has a proper birational morphism $X' \to X$ with $X'$ regular.
3. $\mathrm{Patch}_n(k)$ is the statement: if $\mathrm{LU}_n(k)$ holds, then $\mathrm{Res}_n(k)$ holds.

Layer I is $\mathrm{LU}_4(k)$, and Layer II is $\mathrm{Patch}_4(k)$. This is Definition 2.7.1 over an arbitrary field. Section 2.7 takes $k$ perfect.

Target T8 is a form of Layer II for one variety at a time. It asks local uniformization only for the valuations with a center on $X$, and not for all function fields of transcendence degree 4. So Target T8 for all integral varieties of dimension 4 over $k$ implies $\mathrm{Patch}_4(k)$ (Proposition 12.1.6, part 2). We do not know if the converse holds.

### The forms of local uniformization

A patching theorem takes a form of local uniformization as its input. The forms differ in what the regular center must satisfy. We name the forms that this chapter uses. Definition 2.9.1 lists two more forms, the forms of Temkin in parts 4 and 5, and this chapter does not use them.

**Definition 12.1.3 (the forms of local uniformization).** Let $\nu$ be a valuation of $F/k$.

1. *Plain form.* For each model $X$ on which $\nu$ has a center, there is a proper birational morphism $X' \to X$ such that the center of $\nu$ on $X'$ is a regular point. We then say that $\nu$ *has local uniformization*. This is Volume 3, Definition 4.1.1.
2. *Affine form.* For each finite set $S \subseteq \mathcal{O}_\nu$ there is an affine model $A$ with $S \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{m}_\nu \cap A}$ is regular.
3. *Existence form.* There is a model of $F/k$ on which $\nu$ has a regular center.
4. *Weak form* $\mathrm{LU}^-$. There is a regular local ring $R \subseteq F$, essentially of finite type over $k$, with fraction field $F$, that is dominated by $\mathcal{O}_\nu$. This is the form of Definition 3.24.1.
5. *Embedded form.* For each model $X$ on which $\nu$ has a center $x$, and for each finite family $f_1, \dots, f_q$ of nonzero elements of $\mathcal{O}_{X,x}$ with $\nu(f_1) \le \dots \le \nu(f_q)$, there are a proper birational morphism $X' \to X$ and a regular system of parameters $u_1, \dots, u_d$ of $\mathcal{O}_{X',x'}$, where $x'$ is the center of $\nu$ on $X'$, such that each $f_i$ is a unit times a monomial in $u_1, \dots, u_d$, and $f_1 \mid f_2 \mid \dots \mid f_q$ in $\mathcal{O}_{X',x'}$. The *weak embedded form* asks the same without the divisibility.

The embedded form is part 3 of Definition 2.9.1. It is the form of Novacoski and Spivakovsky [NS14, Definition 2.22] for the local rings of models. The existence form is the form of Cutkosky and Mourtada [CM17, Definition 1.1].

**Lemma 12.1.4 (comparison of the forms).** Let $\nu$ be a valuation of a function field $F/k$.

1. The embedded form implies the plain form, and the plain form implies the existence form.
2. The existence form and the weak form are equivalent.
3. The plain form and the affine form are equivalent.
4. If $F$ has transcendence degree $n$ over $k$ and $\mathrm{Res}_n(k)$ holds, then $\nu$ has the plain form.

Lean: the affine form of one valuation (Definition 12.1.3, part 2) is `Singularity.HasLocalUniformization`. By part 3 it is equivalent to the plain form. The first claim of part 1, for the affine forms, is `Singularity.T8Statements.hasLocalUniformization_of_hasEmbeddedLocalUniformization`, and it is proved. The other claims are not in Lean.

*Proof.* Part 1. Take $q = 1$ and $f_1 = 1$ in the embedded form. Then the conclusion says that the center of $\nu$ on $X'$ is regular, which is the plain form. For the second claim we need one model on which $\nu$ has a center. Let $t_1, \dots, t_n$ generate $F$ over $k$. Replace $t_i$ by $t_i^{-1}$ if $t_i \notin \mathcal{O}_\nu$. Then $B = k[t_1, \dots, t_n]$ is an affine model with $B \subseteq \mathcal{O}_\nu$, so $\nu$ has a center on $\operatorname{Spec} B$ (Lemma 12.2.3). The plain form gives $X' \to \operatorname{Spec} B$ such that the center of $\nu$ on $X'$ is regular.

Part 2. Let $x$ be a regular center of $\nu$ on a model $X$. Then $R = \mathcal{O}_{X,x}$ is a regular local ring, it is essentially of finite type over $k$, its fraction field is $F$, and $\mathcal{O}_\nu$ dominates it. Conversely, let $R$ be as in the weak form. Write $R = B_{\mathfrak{q}}$, with $B$ a finitely generated $k$-algebra and $\mathfrak{q}$ a prime of $B$. Replace $B$ by its image in $R$. Then $B$ is a domain with $B \subseteq R \subseteq F$, and $B$ has fraction field $F$, so $B$ is an affine model. We have $B \subseteq R \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_\nu \cap B = \mathfrak{m}_R \cap B = \mathfrak{q}$, because $\mathcal{O}_\nu$ dominates $R$. So the center of $\nu$ on $\operatorname{Spec} B$ is $\mathfrak{q}$ (Lemma 12.2.3), and its local ring is $R$, which is regular.

Part 3. This is Volume 3, Proposition 4.1.6.

Part 4. Let $X$ be a model on which $\nu$ has a center. It is an integral variety of dimension $n$, so $\mathrm{Res}_n(k)$ gives a proper birational $X' \to X$ with $X'$ regular. By Proposition 12.2.8 the valuation $\nu$ has a center on $X'$, and this center is a regular point. $\square$

The converse of part 1 is not known in general. Novacoski and Spivakovsky report that the embedded form and the weak embedded form are equivalent [NS14, survey arXiv 1509.06350]. We do not use this.

**Example 12.1.5 (a divisorial valuation on the quadric cone).** Let $k$ be a field, let $B = k[x, y, z]/(z^2 - xy)$, and let $X = \operatorname{Spec} B$. Then $X$ is a surface with function field $F = k(x, z)$, because $y = z^2/x$. The origin $O = (x, y, z)$ is a singular point: the ideal $\mathfrak{m}_O$ needs three generators, and $\dim \mathcal{O}_{X,O} = 2$. Put $u = z/x$. Then $y/x = u^2$, and the ring $A = B[y/x, z/x]$ is $k[x, u]$, a polynomial ring. It is the coordinate ring of the chart $x \ne 0$ of the blowup $\operatorname{Bl}_O X$. Let $\nu$ be the valuation of $F/k$ with ring $k[x, u]_{(x)}$. Then $x \in \mathfrak{m}_\nu$, $y = xu^2 \in \mathfrak{m}_\nu$ and $z = xu \in \mathfrak{m}_\nu$. So the center of $\nu$ on $X$ is $O$, a singular point. The center of $\nu$ on $\operatorname{Spec} A$ is the prime $(x)$, and its local ring is a discrete valuation ring, so it is regular. The morphism $\operatorname{Bl}_O X \to X$ is proper and birational, and $\operatorname{Spec} A$ is an open subset of $\operatorname{Bl}_O X$. So the center of $\nu$ on $\operatorname{Bl}_O X$ is a regular point, and $\nu$ satisfies the plain form for the model $X$.

### Target T8 and resolution

**Proposition 12.1.6 (Target T8 and $\mathrm{Res}_4$).** Let $k$ be a field of characteristic $p$.

1. If $\mathrm{Res}_4(k)$ holds, then the conclusion of Target T8 holds for each integral variety of dimension 4 over $k$, and $\mathrm{LU}_4(k)$ holds.
2. If Target T8 holds for each integral variety of dimension 4 over $k$, then $\mathrm{Patch}_4(k)$ holds.
3. Assume $\mathrm{LU}_4(k)$. Then these three statements are equivalent: Target T8 for each integral variety of dimension 4 over $k$; $\mathrm{Res}_4(k)$; and Conjecture 2.9.9 for $k$.

Lean: part 3 is proved for the models of Zariski and for all fields of characteristic $p$ at once (box C4 of tamnd/singularity-lean#686). Resolution of models in dimension 4 is the definition `Singularity.T8Bookkeeping.ModelResolutionFour`. The equivalence with Conjecture 2.9.9 is `Singularity.T8Bookkeeping.modelResolutionFour_iff_twoModelsFour`, and the equivalence with Target T8 is `Singularity.T8Bookkeeping.patchFour_of_modelResolutionFour` with `Singularity.T8Bookkeeping.modelResolutionFour_of_patchFour`. Parts 1 and 2 are not in Lean.

Status: a result of this project. The statement is elementary, and we do not claim that it is new. It is bookkeeping, and it does not make the problem smaller.

*Proof.* Part 1. The conclusion of Target T8 is the conclusion of $\mathrm{Res}_4(k)$ for $X$. $\mathrm{LU}_4(k)$ follows from Lemma 12.1.4, part 4.

Part 2. Assume $\mathrm{LU}_4(k)$, and let $X$ be an integral variety of dimension 4 over $k$. Then each valuation of $k(X)/k$ has local uniformization, so $X$ satisfies the hypothesis of Target T8. Target T8 gives a resolution of $X$. So $\mathrm{Res}_4(k)$ holds.

Part 3. Part 1 gives the direction from $\mathrm{Res}_4(k)$ to Target T8. Part 2 and $\mathrm{LU}_4(k)$ give the converse. Proposition 2.9.11 gives the equivalence of $\mathrm{Res}_4(k)$ and Conjecture 2.9.9 for $k$ under $\mathrm{LU}_4(k)$. Theorem 12.4.4 writes out each step of this proof. $\square$

So a proof of Target T8 over $k$, for all varieties, together with $\mathrm{LU}_4(k)$, is a proof of resolution in dimension 4 over $k$. Target T8 is not a small step. It is the whole global half of the open problem. Corollary 12.4.5 proves the same statements in each dimension $n$, with the problem on two models $\mathrm{E}_n$ of Definition 12.4.1.

### The route through the fundamental theorem

Over an algebraically closed field, the fundamental theorem of Zariski in dimension 4 is the standard global statement. We recall it from Section 3.24.

$\mathrm{Fund}_4$ (Conjecture 3.24.3). Let $k$ be algebraically closed of characteristic $p > 0$. Let $K$ be a function field of transcendence degree 4 over $k$, let $V_0$ and $V_1$ be normal projective models of $K$, and let $N$ be the set of the valuations of $K/k$ whose center on $V_0$ or on $V_1$ is a regular point. Then there is a normal projective model $W$ of $K$, with birational morphisms $W \to V_0$ and $W \to V_1$, such that each $\nu \in N$ has a regular center on $W$.

The Lean form is `Singularity.FundamentalTheoremFour`, with complete models in place of projective models (node SG000000BQ). It is open.

**Proposition 12.1.7 ($\mathrm{Fund}_4$ gives Target T8 over an algebraically closed field).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and assume $\mathrm{Fund}_4$ over $k$. Then Target T8 holds for each integral variety of dimension 4 over $k$.

Lean: `Singularity.T8Reductions.patchFourAlgClosed_of_fundamentalTheoremInDim` (box E8 of tamnd/singularity-lean#686), for the models of Zariski, with complete normal models in $\mathrm{Fund}_4$ in place of projective ones. Its conclusion is `Singularity.T8Reductions.PatchFourAlgClosed`. It is proved with two named Props as hypotheses: `Singularity.T8Reductions.CompleteNormalCompletion` (the theorem of Nagata on compactification, with the finiteness of the normalization) and `Singularity.T8Reductions.ModelRestriction` (the domain of definition of a rational map is open, as in Lemma 12.2.23). Both are known theorems, and box E9 asks for their Lean proofs. The Lean proof does its own compactness step and does not use box C1. Box E9 (pull request #761) removes the two hypotheses. It proves `ModelRestriction` with no hypothesis (`Singularity.T8Completion.modelRestriction`), and it proves the parts of `CompleteNormalCompletion` that the proof uses. So `Singularity.T8Completion.patchFourAlgClosed_of_fundamentalTheoremInDim'` proves Proposition 12.1.7 for the models of Zariski with $\mathrm{Fund}_4$ as its only hypothesis.

Status: a result of this project. The proof is the argument of Theorem 3.24.4, Steps 2 to 4, which is the argument of Cutkosky [Cut09, Theorems 16.1 and 16.2], applied to the valuations with a center on $X$ only. The proof uses Theorem 12.3.9, which is proved in Section 12.3. It is not yet in a journal. The statement is elementary given $\mathrm{Fund}_4$, and we do not claim that it is new.

*Proof.* Let $X$ be an integral variety of dimension 4 over $k$, with function field $F$, such that each $\nu \in \operatorname{ZR}_X$ has local uniformization.

Step 1 (a quasi-projective model). By Chow's lemma [Stacks, Tag 0200] there is a proper surjective morphism $\tilde X \to X$ with $\tilde X$ quasi-projective over $k$, which is an isomorphism over a dense open set $U$ of $X$. Replace $\tilde X$ by the closure of the preimage of $U$, with the reduced structure. It is integral and quasi-projective, and $\tilde X \to X$ is proper and birational. By Proposition 12.2.8, $\operatorname{ZR}_{\tilde X} = \operatorname{ZR}_X$. A proper birational morphism $X' \to \tilde X$ with $X'$ regular gives the proper birational morphism $X' \to \tilde X \to X$. So we may replace $X$ by $\tilde X$, and we assume that $X$ is quasi-projective. Let $\bar X$ be its closure in a projective space $\mathbb{P}^m_k$, with the reduced structure. Then $X$ is a dense open subset of the projective variety $\bar X$.

Step 2 (finitely many normal projective models). Theorem 12.3.9, part 1, gives models $X_1, \dots, X_r$, projective birational morphisms $X_i \to X$, and open sets $U_i \subseteq \operatorname{Reg}(X_i)$ such that each $\nu \in \operatorname{ZR}_X$ has its center on some $X_i$ in $U_i$. The morphism $X_i \to X$ is projective, so $X_i$ is a closed subscheme of $\mathbb{P}^{n_i}_X$, which is an open subscheme of $\mathbb{P}^{n_i}_{\bar X}$. Let $\bar X_i$ be the closure of $X_i$ in $\mathbb{P}^{n_i}_{\bar X}$, with the reduced structure. Then $X_i = \bar X_i \cap \mathbb{P}^{n_i}_X$ is open in $\bar X_i$. The scheme $\bar X_i$ is projective over $\bar X$, and $\bar X$ is projective over $k$, so $\bar X_i$ is projective over $k$ [Har, Chapter II, Exercise 4.9]. Let $V_i \to \bar X_i$ be the normalization. It is finite (Volume 1, Theorem 2.4.7), and it is an isomorphism over the open set of the normal points of $\bar X_i$ (Volume 1, Corollary 2.5.3 and Proposition 2.5.4). A regular local ring is factorial [Mat, Theorem 20.3], so it is normal. So $V_i \to \bar X_i$ is an isomorphism over $U_i$. The variety $V_i$ is normal and projective: the pullback of an ample sheaf by a finite surjective morphism of proper schemes is ample [Har, Chapter III, Exercise 5.7(d)], and a scheme of finite type over $k$ with an ample sheaf, proper over $k$, is projective over $k$ [Har, Chapter II, Theorem 7.6]. Let $\nu \in \operatorname{ZR}_X$, and choose $i$ such that its center $x_i$ on $X_i$ lies in $U_i$. The point $x_i$ is also the center of $\nu$ on $\bar X_i$, because $X_i$ is open in $\bar X_i$. The morphism $V_i \to \bar X_i$ is finite, so it is proper, and by Proposition 12.2.8 the center $v_i$ of $\nu$ on $V_i$ exists and maps to $x_i$. The morphism is an isomorphism over $U_i$, so $\mathcal{O}_{V_i, v_i} \cong \mathcal{O}_{X_i, x_i}$, and $v_i$ is a regular point. So each $\nu \in \operatorname{ZR}_X$ has a regular center on some $V_i$.

Step 3 (one normal projective model). Apply $\mathrm{Fund}_4$ to $(V_1, V_2)$. It gives a normal projective model $W_2$ with birational morphisms to $V_1$ and $V_2$, on which each valuation with a regular center on $V_1$ or on $V_2$ has a regular center. Apply $\mathrm{Fund}_4$ to $(W_2, V_3)$, and continue. After $r - 1$ steps we get a normal projective model $W$ on which each $\nu \in \operatorname{ZR}_X$ has a regular center. If $r = 1$, put $W = V_1$.

Step 4 (a model over $X$). Let $V_0$ be the normalization of $\bar X$. As in Step 2 it is a normal projective model, and $V_0 \to \bar X$ is finite. Apply $\mathrm{Fund}_4$ to $(V_0, W)$. Each $\nu \in \operatorname{ZR}_X$ has a regular center on $W$, so it lies in the set $N$ of $\mathrm{Fund}_4$. We get a normal projective model $W'$ with a birational morphism $W' \to V_0$, on which each $\nu \in \operatorname{ZR}_X$ has a regular center.

Step 5 (the resolution). Let $\gamma \colon W' \to V_0 \to \bar X$ be the composite. It is projective. Indeed, $W'$ is a closed subscheme of some $\mathbb{P}^N_k$, the graph of $\gamma$ is a closed subscheme of $W' \times_k \bar X$ because $\bar X$ is separated, and $W' \times_k \bar X$ is a closed subscheme of $\mathbb{P}^N_k \times_k \bar X = \mathbb{P}^N_{\bar X}$. So $\gamma$ is a closed immersion into $\mathbb{P}^N_{\bar X}$ followed by the projection. Let $X' = \gamma^{-1}(X)$. Then $X' \to X$ is projective, because it is a base change of $\gamma$, and it is birational. Let $x' \in X'$. By Volume 3, Theorem 1.3.2, there is a valuation ring of $F$ that dominates $\mathcal{O}_{X', x'}$. It contains $k$, so it is a valuation $\nu$ of $F/k$ with center $x'$ on $X'$, and on $W'$. By Proposition 12.2.13, part 2, its center on $\bar X$ is $\gamma(x') \in X$, so $\nu \in \operatorname{ZR}_X$. By Step 4 the center of $\nu$ on $W'$ is regular, and this center is $x'$ by Proposition 12.2.5. So $X'$ is regular. $\square$

The proof uses $\mathrm{Fund}_4$ only for pairs of normal projective models of the one function field $k(X)$. It does not use local uniformization for valuations without a center on $X$. In Step 3 a valuation of $\operatorname{ZR}_X$ can have a center on $W$ that does not lie over $X$; this does not matter, because Step 5 takes only the points over $X$.

*Over any field.* Let $k$ be a field, and write $\mathrm{Fund}_4(k)$ for the statement $\mathrm{Fund}_4$ over $k$, read with "algebraically closed" deleted. Then the proof above gives Target T8 for each integral variety of dimension 4 over $k$ from $\mathrm{Fund}_4(k)$. No step uses that $k$ is algebraically closed, or that $p > 0$. Chow's lemma [Stacks, Tag 0200] holds over each Noetherian base. Theorem 12.3.9 is proved over each field in Section 12.3, and Sections 12.2 and 12.3 work over each field. The normalization of a domain of finite type over a field is finite (Volume 1, Theorem 2.4.7). The results of [Har] and [Mat] in Steps 2 and 5 hold over each field. Step 5 uses only that a valuation ring of $F$ dominates each local ring of a model (Volume 3, Theorem 1.3.2). Steps 3 and 4 apply $\mathrm{Fund}_4(k)$ to normal projective models over $k$. So $\mathrm{Fund}_4(k)$ gives Target T8 over $k$, for each field $k$. In Lean the proof is `Singularity.T8Completion.patchFour_conclusion_of_fundamentalPair'`. It is stated over each field, for one function field, with complete normal models in place of projective ones, and its only hypothesis is the conclusion of $\mathrm{Fund}_4$ for that function field (`Singularity.T8Reductions.FundamentalPair`). Only the outer statement `Singularity.T8Completion.patchFourAlgClosed_of_fundamentalTheoremInDim'` asks that $k$ is algebraically closed. Theorem 12.7.13 gives $\mathrm{Fund}_4(k)$ from K1 and K2 over $k$, also for each field $k$ (Section 12.7, the paragraph after Construction 12.7.11).

### The global form and its split

The Lean work states Layer II in a global form, Conjecture 2.7.13: for each prime $p$, if local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, then each variety of dimension at most 4 over each field of characteristic $p$ has a resolution in the sense of Section 2.3. The Lean work calls this hypothesis `hpatch`. Two statements split it.

- $\mathrm{Patch}_4^{\rm ac}$: for each prime $p$, under the same premise, each variety of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution. Lean: `Singularity.PatchingAlgClosedFour`.
- K4: for each prime $p$, under the same premise, and if each variety of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution, then each variety of dimension at most 4 over each field of characteristic $p$ has a resolution. Lean: `Singularity.ResolutionBaseChangeFour`.

**Proposition 12.1.8 (the split of the global form).** Conjecture 2.7.13 holds if and only if $\mathrm{Patch}_4^{\rm ac}$ and K4 hold.

Lean: `Singularity.resolution_of_localUniformization_four_iff`. It is proved in Lean.

Status: a step of logic only. It does not make the problem smaller.

*Proof.* Assume Conjecture 2.7.13. An algebraically closed field is a field, so its conclusion contains the conclusion of $\mathrm{Patch}_4^{\rm ac}$. The conclusion of K4 is the conclusion of Conjecture 2.7.13 under the same premise. Conversely, assume $\mathrm{Patch}_4^{\rm ac}$ and K4, and assume the premise. $\mathrm{Patch}_4^{\rm ac}$ gives resolution over each algebraically closed field of characteristic $p$, and then K4 gives resolution over each field of characteristic $p$. $\square$

### The kernels

The open part of the route is named by three kernels. The names K1, K2 and K4 follow the Lean work, where $\mathrm{Fund}_4$ is called K3.

**Conjecture 12.1.9 (kernel K1, weak principalization in dimension 4).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Let $U$ be a regular quasi-projective variety of dimension 4 over $k$, and let $I \subseteq \mathcal{O}_U$ be a nonzero coherent ideal. Write $I = \mathcal{O}_U(-D) I'$ with $D$ an effective divisor and $V(I')$ of codimension at least 2 (Lemma 3.25.1). Then there is a projective birational morphism $\sigma \colon W \to U$ with $W$ regular, $\sigma$ an isomorphism over $U \setminus V(I')$, and $I \mathcal{O}_W$ invertible.

Node: SG000000BV · Lean: `Singularity.WeakPrincipalizationFour` (the statement only, over each field, for regular separated schemes of finite type of dimension at most 4)

Status: open for each prime $p$. This is $\mathrm{Princ}_4^{\rm w}$ of Definition 3.25.2. The known cases are listed in Theorem 3.25.4: monomial and binomial ideals, and ideals near a point that is not closed. Theorem 3.29.11 proves that embedded resolution of threefolds with a boundary, in the form $\mathrm{Emb}_3^{\rm bd,iso}$, gives K1 over an infinite field over which each regular 4-fold is smooth, for example an algebraically closed field (Lean: `Singularity.weakPrincipalization_of_embeddedResolution`, the statement only). $\mathrm{Emb}_3^{\rm bd,iso}$ is open in characteristic $p$, and Section 3.29 calls it the central open node of the road.

**Conjecture 12.1.10 (kernel K2, the condition (A$^{\rm w}$)).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and assume K1 over $k$. Let $(V_0, V_1, N)$ be as in $\mathrm{Fund}_4$. Then the principalizations in Steps 2 and 3 of the proof of Theorem 3.24.13 can be chosen such that the condition (A$^{\rm w}$) of Proposition 3.24.21 holds: with $U_i = \operatorname{Reg}(V_i)$, the morphism $\alpha \colon V_2 \to V_1$, the set $L \subseteq U_2$ of Step 4 and the fundamental locus $\Phi$ of $V_2 \dashrightarrow V_3$, there is an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and $\overline{\Phi \cap \tilde U_2} \cap \alpha^{-1}(U_1) \subseteq \tilde U_2$.

Node: SG000000C9 · Lean: `Singularity.T8FundamentalRoute.KernelTwoFour` (a named Prop, for the models of Zariski, with complete normal models in place of projective ones)

The Lean form asks for models $V_2$ and $V_3$ with the properties of Construction 12.7.11 (`Singularity.T8FundamentalRoute.IsCutkoskyData`) that satisfy (A$^{\rm w}$) (`Singularity.T8FundamentalRoute.WeakPatchingCondition`). So the Lean form of K2 also contains the existence of the models of Construction 12.7.11, which the handbook builds from K1. It is open. Remark 12.1.16 proves that, given Step 5, the Lean form is equivalent to the conclusion of $\mathrm{Fund}_4$, and that its projective form also contains the open statement $\mathrm{RegChow}_4$.

Status: open for each prime $p$. Four facts bound it. First, the stronger Claim A of the proof of Theorem 3.24.13 follows from the factorization statement $\mathrm{Fac}_3^L$, and $\mathrm{Fac}_3$ is false over each field (Corollary 3.24.18). Second, (A$^{\rm w}$) fails for the toric pair of Construction 3.24.19 with the choice $J = \mathcal{O}$ in Step 2 (Theorem 3.24.20, part 2). For the other choices this is open. Third, Conjecture 3.24.25, patching along curves, is a local form of K2 at one curve of $\Phi$. Fourth, Theorem 3.67.4 restates (A$^{\rm w}$) as the absence of a bad chain of components of $\Phi$.

**Conjecture 12.1.11 (kernel K4, the change of the base field).** Let $p$ be a prime. Assume that local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, and that each variety of dimension at most 4 over each algebraically closed field of characteristic $p$ has a resolution. Then each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Lean: `Singularity.ResolutionBaseChangeFour` (the statement only).

Status: open, as far as we know. For a field that is not algebraically closed, K4 asks for the whole conclusion of Conjecture 2.7.13, and no known argument uses its premise of resolution over algebraically closed fields. So K4 is not smaller than Conjecture 2.7.13 for these fields. Its value is that it isolates the part of Conjecture 2.7.13 that $\mathrm{Fund}_4$, which is stated over algebraically closed fields only, does not reach.

*K4 and the route over each field.* Two relations replace the premise of K4 on algebraically closed fields by statements over the field itself. They do not prove K4, because the statements that they use are open. Let $p$ be a prime. For a field $k$ of characteristic $p$, write K1($k$) and K2($k$) for Conjectures 12.1.9 and 12.1.10 over $k$, read with "algebraically closed" deleted. Write K6 over each field for the kernel K6 of Remark 12.7.5, item 5, read with "algebraically closed" deleted in its two places: if local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, and if each integral variety of dimension 4 over each field of characteristic $p$ has a regular modification, then $\mathrm{Res}_4^{\rm iso}(k)$ (Definition 12.7.1, part 3, read for each field) holds for each field $k$ of characteristic $p$. K6 over each field is the core of the form of `Singularity.StrongResolutionOfRegularModificationFour` over each field, for the reason of Remark 12.7.5, item 5.

1. Assume K1($k$) and K2($k$) for each field $k$ of characteristic $p$, and K6 over each field. Then K4 holds at $p$, and the proof does not use the premise of K4 on algebraically closed fields.
2. Assume K5 (Conjecture 12.13.2) for each field of characteristic $p$, and K6 over each field. Then K4 holds at $p$.

*Proof.* Assume that local uniformization holds in each transcendence degree at most 4 over each field of characteristic $p$, and let $k$ be a field of characteristic $p$. We first show in each case that each integral variety of dimension 4 over $k$ has a regular modification. Let $X$ be such a variety. Each valuation of $k(X)/k$ has local uniformization, so $X$ satisfies the hypothesis of Target T8. In case 1, Theorem 12.7.13 over $k$ (the paragraph after Construction 12.7.11) gives $\mathrm{Fund}_4(k)$ from K1($k$) and K2($k$), and the paragraph after the proof of Proposition 12.1.7 gives Target T8 over $k$ from $\mathrm{Fund}_4(k)$. In case 2, let $\bar k$ be an algebraic closure of $k$, and let $Z$ be an integral variety of dimension 4 over $\bar k$. The premise of K4 gives a resolution $\pi \colon Y \to Z$. The set $\pi^{-1}(\mathrm{Reg}\, Z)$ is isomorphic to $\mathrm{Reg}\, Z$, so it is irreducible, and it is dense in $Y$. So $Y$ is irreducible, and it is reduced because it is regular. So $Y$ is integral, $\pi$ is proper and birational, and $Y$ is regular. So $\mathrm{T8}(\bar k)$ holds (Definition 12.13.1), and K5 gives $\mathrm{T8}(k)$. In both cases $X$ has a proper birational morphism $X' \to X$ with $X'$ regular. Now K6 over each field gives $\mathrm{Res}_4^{\rm iso}(k)$. Let $X$ be a variety of dimension at most 4 over $k$. The proof that statement 2 of Proposition 12.7.4 gives statement 1 works over $k$ without change. It uses the reduction to the irreducible components (Proposition 1.3.3 of Volume 9), which holds over each field, and the theorem of Cossart and Piltant (Theorem 2.1.4), which holds for each reduced, separated, quasi-excellent Noetherian scheme of dimension at most 3. So $X$ has a resolution. This is the conclusion of K4. $\square$

So K4 is not needed as a separate kernel if K1 and K2 are proved over each field of characteristic $p$, and if K6 is proved over each field. None of K1($k$), K2($k$) and K6 over each field is in Lean in this form, but the Lean statements `Singularity.WeakPrincipalizationFour` and `Singularity.T8RemovalModel.KernelTwoProj` are stated over each field (Section 12.7, Status).

**Proposition 12.1.12 (K1 and K2 give $\mathrm{Fund}_4$).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Assume K1 over $k$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$ for which K2 holds. Then the conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1, N)$. In particular, K1 and K2 over $k$ give $\mathrm{Fund}_4$ over $k$.

Node: SG000000C6 · Lean: `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_kernelTwo` (box E5)

The Lean theorem is box E5 of tamnd/singularity-lean#686 (pull request #733), for the models of Zariski, with complete normal models in place of projective ones. Its conclusion is `Singularity.FundamentalTheoremInDim p 4`. It is proved with four hypotheses: K1 over each algebraically closed field of characteristic $p$; the named Prop `Singularity.T8FundamentalRoute.PrincipalizationGivesRemoval`, which is Step 5 of the proof of Theorem 12.7.13; K2 in the form `Singularity.T8FundamentalRoute.KernelTwoFour`; and `Singularity.T8Reductions.CompleteNormalCompletion`. The handbook proves Step 5 from K1, and this theorem takes Step 5 as a hypothesis. Box S5a (pull request #792) proves Step 5 in the projective form from the model form of K1, and box S5b proves the bridge from K1 to its model form, given the theorem of Nagata (Section 12.14). So `Singularity.T8RemovalModel.fundamentalTheoremInDim_of_kernelTwoProj` has the same conclusion with the projective form of Step 5 in place of Step 5, and this form follows from K1 and the theorem of Nagata. Box A1n (pull request #765) removes the fourth hypothesis: `Singularity.T8AssemblyNoCompletion.fundamentalTheoremInDim_of_kernelTwo'` has the same conclusion, with K1, Step 5 and K2 as its only hypotheses.

Status: a result of this project, proved in Part 3. It is not yet in a journal.

*Proof.* This is Proposition 3.24.21 together with Lemma 3.25.3. Steps 1 to 3 of the proof of Theorem 3.24.13 need only a regular principalization of $I|_{U_0}$ and a regular $W_1$ that dominates $\alpha^{-1}(U_1)$, and K1 gives both (Lemma 3.25.3, parts 1 and 2). Step 4 defines $L$ and $\Phi$. K2 gives the choices and the open set $\tilde U_2$ with (A$^{\rm w}$). Proposition 3.24.21 runs Steps 5 and 6 with this $\tilde U_2$ and $G = \Phi \cap \tilde U_2$. Step 5 uses K1 for the ideal $J_2$ on $\tilde U_2$ (Lemma 3.25.3, part 3). It also uses that $\Phi$ has codimension at least 2, which is Theorem 12.2.24, because $V_2$ is normal and $V_3$ is projective. The proof does not use Claim A, so it does not use Lemma 3.24.11, which is the only step that needs the strong form of principalization (Lemma 3.25.3, part 4). $\square$

Section 12.7 writes this proof again in full (Theorem 12.7.13).

**Corollary 12.1.13 (K1 and K2 give Target T8 over an algebraically closed field).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Assume K1 over $k$, and K2 for each triple $(V_0, V_1, N)$ over $k$. Then Target T8 holds for each integral variety of dimension 4 over $k$.

Lean: `Singularity.T8AssemblyNoCompletion.patchFourAlgClosed_of_kernels'` (box A1n of tamnd/singularity-lean#686, pull request #765), in the file `Singularity/Valuation/T8AssemblyNoCompletion.lean`, for the models of Zariski. Its conclusion is `Singularity.T8Reductions.PatchFourAlgClosed`. The proof is box A1n in place of box E5 (Proposition 12.1.12), followed by box E9 in place of box E8 (Proposition 12.1.7). It is proved with exactly three named hypotheses: K1, Step 5 of the proof of Theorem 12.7.13, and K2. The companion `Singularity.T8AssemblyNoCompletion.twoModelsFourAlgClosed_of_kernels'` gives the problem on two models over an algebraically closed field from the same three hypotheses. The only axioms are `propext`, `Classical.choice` and `Quot.sound`. The older theorem `Singularity.T8Assembly.patchFourAlgClosed_of_kernels` (box A1, pull request #752) has two more hypotheses, the known statements `CompleteNormalCompletion` and `ModelRestriction`. This is a conditional assembly. It does not prove Target T8, because K1 and K2 are open, and Lean does not prove its form of Step 5. The theorem `Singularity.T8RemovalModel.patchFourAlgClosed_of_kernelsProj` (pull request #792) has no Step 5 hypothesis. Its hypotheses are K1, the bridge S5b of Section 12.14 and K2 in the projective form. Pull request #837 proves the bridge from the theorem of Nagata. So `Singularity.T8Bridge.patchFourAlgClosed_of_kernelsProj_of_nagata` has the hypotheses K1, K2 in the projective form and the theorem of Nagata `Singularity.T8Bridge.NagataCompactificationFour`. The theorem of Nagata is known, but Lean does not prove it. Section 12.9 lists the hypotheses.

Status: a conditional result of this project. K1 and K2 are open.

*Proof.* Proposition 12.1.12 gives $\mathrm{Fund}_4$ over $k$, and Proposition 12.1.7 gives Target T8. $\square$

**Remark 12.1.14 (two sets of kernels).** Section 2.7 also has kernels K1, K2 and K3 (Conjectures 2.7.10 to 2.7.12). They are cells of Layer I: each one is local uniformization for a class of valuations. The kernels K1, K2 and K4 of this chapter are statements of Layer II. The names clash. In this chapter K1, K2, K3 and K4 always mean the kernels of Layer II: weak principalization, the condition (A$^{\rm w}$), $\mathrm{Fund}_4$ and the change of the base field. When we refer to the cells of Section 2.7, we give the number of the conjecture.

**Remark 12.1.15 (fields that are not algebraically closed).** Let $k$ be a field of characteristic $p$ that is not algebraically closed. The route through $\mathrm{Fund}_4$ works over $k$ itself: $\mathrm{Fund}_4(k)$ gives Target T8 over $k$ (the paragraph after the proof of Proposition 12.1.7), and K1 and K2 over $k$ give $\mathrm{Fund}_4(k)$ (Theorem 12.7.13, which holds over each field). These statements over $k$ are open. This chapter gives no route from Target T8 over an algebraic closure $\bar k$ to Target T8 for one variety $X$ over $k$. The base change $X_{\bar k}$ can fail to be reduced when $k$ is imperfect, a valuation of $\bar k(X_{\bar k})$ does not restrict to a valuation with the same properties, and we know no way to descend a resolution of $X_{\bar k}$ to a resolution of $X$. The global statement K4 asks for all of the conclusion, and the relations after Conjecture 12.1.11 replace its premise on algebraically closed fields by statements over each field. The Lean plan tamnd/singularity-lean#686 now names Target T8 for one variety over these fields as the kernel K5. It is open. Section 12.13 studies K5 and reduces it to two open steps.

**Remark 12.1.16 (the Lean form of K2 is a statement of existence).** The Lean form `Singularity.T8FundamentalRoute.KernelTwo` of K2, and its projective form `Singularity.T8RemovalModel.KernelTwoProj`, ask only that some models $V_2$ and $V_3$ exist with the properties of Construction 12.7.11 that the proof uses (`Singularity.T8FundamentalRoute.IsCutkoskyData`) and with (A$^{\rm w}$). These properties are the properties of an admissible pair (Definition 3.67.1), for complete normal models. The Lean form does not ask that $V_2$ and $V_3$ come from the principalizations of Steps 2 and 3. So the Lean form of K2 is not a smaller problem than $\mathrm{Fund}_4$. We prove three facts. They hold over each field $k$, and they do not need $k$ to be perfect.

1. The conclusion of $\mathrm{Fund}_4$ gives the Lean form of K2.
2. With Step 5 of the proof of Theorem 12.7.13, the Lean form of K2 is equivalent to the conclusion of $\mathrm{Fund}_4$. This is the Lean form of Proposition 3.67.3, part 2.
3. The projective form of K2 gives the statement $\mathrm{RegChow}$: each complete normal model $X$ of $K/k$ has a projective normal model $Y$ that dominates $X$, such that each valuation with a regular center on $X$ has a regular center on $Y$. $\mathrm{RegChow}_4$ is this statement for each function field of transcendence degree 4 over each algebraically closed field of characteristic $p$.

*Proof.* Part 1. Let $V_0$ and $V_1$ be complete normal models, and let $W$ be a complete normal model given by the conclusion of $\mathrm{Fund}_4$: $W$ dominates $V_0$ and $V_1$, and each valuation with a regular center on $V_0$ or on $V_1$ has a regular center on $W$. Put $V_2 = V_3 = W$. Then $V_2$ and $V_3$ are complete normal models that dominate $V_0$ and $V_1$. Each valuation with a regular center on $V_0$ has a regular center on $V_2$, and each valuation with a regular center on $V_1$ has a regular center on $V_3$. The rational map $V_3 \dashrightarrow V_2$ is the identity, so it is defined at each point, and the fundamental locus $\Phi$ of $V_2 \dashrightarrow V_3$ is empty. For (A$^{\rm w}$), let $\tilde U_2 = \mathrm{Reg}\, W$. It is open, because a scheme of finite type over a field is excellent, and it is regular. Each point of $L$ is the center of a valuation with a regular center on $V_0$, so it is a regular point of $W$, and $L \subseteq \tilde U_2$. The closure condition holds because $\Phi = \emptyset$. This is the trivial pair of the proof of Proposition 3.67.3, part 2. If $W$ is projective, the same pair gives the projective form.

Part 2. Part 1 gives one direction. Box E5 gives the conclusion of $\mathrm{Fund}_4$ from the Lean form of K2 and Step 5 (Proposition 12.1.12).

Part 3. Let $X$ be a complete normal model, and apply the projective form of K2 to $V_0 = V_1 = X$. It gives a model $V_3$ that is projective and normal and dominates $V_1 = X$, and each valuation with a regular center on $V_1$ has a regular center on $V_3$. So $Y = V_3$ has the properties of $\mathrm{RegChow}$. $\square$

Lean: all three facts are proved on `main`, in the file `Singularity/Valuation/T8KernelTwoTrivial.lean`, with no hypothesis on the field. The open regular locus is `Singularity.T8KernelTwoTrivial.exists_regularLocusModel`. The identity map is `Singularity.T8KernelTwoTrivial.isDefinedAt_self` and `Singularity.T8KernelTwoTrivial.not_isInFundamentalClosure_self`. The trivial pair is `Singularity.T8KernelTwoTrivial.isCutkoskyData_self` and `Singularity.T8KernelTwoTrivial.weakPatchingCondition_self`. Part 1 is `Singularity.T8KernelTwoTrivial.kernelTwo_of_fundamentalPair`, and in the projective form `Singularity.T8KernelTwoTrivial.kernelTwoProj_of_fundamentalPairProj`, where `Singularity.T8KernelTwoTrivial.FundamentalPairProj` is the conclusion of $\mathrm{Fund}_4$ with a projective normal output. Part 2 is `Singularity.T8KernelTwoTrivial.kernelTwo_iff_fundamentalPair`, with Step 5 as the hypothesis. Part 3 is `Singularity.T8KernelTwoTrivial.regularProjectiveChow_of_kernelTwoProj`, and for dimension 4 `Singularity.T8KernelTwoTrivial.regularProjectiveChowFour_of_kernelTwoFourProj`, with `Singularity.T8KernelTwoTrivial.RegularProjectiveChowFour` for $\mathrm{RegChow}_4$. With Step 5 in the projective form, `Singularity.T8KernelTwoTrivial.kernelTwoProj_iff_fundamentalPair_and_regularProjectiveChow` proves that the projective form of K2 is equivalent to the conclusion of $\mathrm{Fund}_4$ together with $\mathrm{RegChow}$.

So the hypothesis `Singularity.T8RemovalModel.KernelTwoFourProj` of the Lean assembly (Corollary 12.1.13) contains $\mathrm{RegChow}_4$. The handbook form of K2 does not ask for it, because in Conjecture 12.1.10 the models $V_0$ and $V_1$ are projective. In characteristic 0, $\mathrm{RegChow}$ holds: Chow's lemma gives a projective variety $X'$ with a birational morphism $X' \to X$, and the theorem of Hironaka gives a regular projective variety $Y$ with a birational morphism $Y \to X'$. Each valuation has a center on $Y$, because $Y$ is complete, and this center is regular. In characteristic $p$ and dimension 4, $\mathrm{RegChow}_4$ is open, as far as we know. The handbook form of K1 does not give it, because Conjecture 12.1.9 is stated for quasi-projective $U$, and a complete normal $X$ that is not projective has a regular locus that need not be quasi-projective. Section 12.9 lists this as a known gap between the Lean kernels and the handbook. The content of the method of K2, the choice of the principalizations in Steps 2 and 3, is not in the Lean form. Its gluing form is Problem 3.67.16, and we do not know whether that problem is equivalent to $\mathrm{Fund}_4$ (Section 3.67, open item 1).

### The map of the proof

Over an algebraically closed field $k$ of characteristic $p > 0$, the route from the hypothesis of Target T8 to its conclusion has these steps. Each step is marked as proved here, cited, or open.

1. The center of a valuation, its uniqueness, its existence on proper models, and the join of two models. Proved in Section 12.2, with the valuative criteria cited from [Har].
2. The fundamental locus of a rational map from a normal model to a proper model has codimension at least 2. Proved in Section 12.2 (Theorem 12.2.24).
3. Compactness: finitely many projective models $X_i \to X$ with open sets $U_i \subseteq \operatorname{Reg}(X_i)$ that cover $\operatorname{ZR}_X$. Proved in Section 12.3 (Theorem 12.3.9), with the openness of the regular locus cited from Volume 1.
4. Normal projective models and the last step over $X$. Proved here (Proposition 12.1.7, Steps 1, 2, 4 and 5), with Chow's lemma and the projectivity of the normalization cited.
5. $\mathrm{Fund}_4$ for pairs of normal projective models. Open. K1 and K2 give it (Proposition 12.1.12, proved in full in Section 12.7 as Theorem 12.7.13). K1 and K2 are open. Embedded resolution of threefolds with a boundary, $\mathrm{Emb}_3^{\rm bd,iso}$, gives K1 (Theorem 12.7.29), and it is open too.
6. Steps 1 to 5 give Target T8 over $k$. Proved here: Proposition 12.1.7 turns $\mathrm{Fund}_4$ into Target T8, and Corollary 12.1.13 and Corollary 12.7.31 state the whole chain as one conditional result.

So over an algebraically closed field the chain is: K1 and K2 give $\mathrm{Fund}_4$ (Theorem 12.7.13), and $\mathrm{Fund}_4$ gives Target T8 (Proposition 12.1.7). Each arrow is proved, and only K1 and K2 are open. Over a field $k$ that is not algebraically closed, the same chain works with $\mathrm{Fund}_4$, K1 and K2 over $k$ (Remark 12.1.15), and these statements over $k$ are open. K4 is a statement about the global form, Conjecture 2.7.13: with $\mathrm{Patch}_4^{\rm ac}$ it gives that form (Proposition 12.1.8). It does not give Target T8 for one variety, because its premise is local uniformization for all function fields, and the hypothesis of Target T8 is only about the valuations with a center on $X$. K4 is open. The end of the introduction of this chapter draws the whole chain with the statement numbers.

Section 12.4 does the bookkeeping of the forms in each dimension $n$. It proves that under $\mathrm{LU}_n(k)$ the problem on two models, Form 1 of the patching statement, the global form and $\mathrm{Res}_n(k)$ are equivalent, and that Form 1 gives Form 2. Section 12.5 proves every form in dimension 2 over each field. It rests on the theorem of Lipman, which it cites, and it adds the factorization of birational morphisms of regular surfaces into blowups of points. Sections 12.6 to 12.8 treat the patching in dimension 3, the route through $\mathrm{Fund}_4$ in full and the kernels, and Section 12.9 gives a table of the Lean statements. This section does not depend on them.

### Exercises

1. Let $X$ be an integral variety of dimension 1 over a field $k$. Show that the normalization $\tilde X \to X$ is a proper birational morphism with $\tilde X$ regular. Deduce that Target T8 holds in dimension 1 with no hypothesis. Hint: Volume 1, Theorem 2.5.6.
2. Let $F/k$ be a function field. Show that the trivial valuation $\mathcal{O}_\nu = F$ has the plain form. Hint: its center on each model is the generic point, and the local ring there is the field $F$.
3. Show that there is no birational morphism $\mathbb{P}^1_k \to \mathbb{A}^1_k$ of models of $k(t)$. Hint: the valuation at infinity has a center on $\mathbb{P}^1_k$ and none on $\mathbb{A}^1_k$, and a birational morphism maps centers to centers (Proposition 12.2.13).
4. Write out the proof of Proposition 12.1.8 as a proof in propositional logic with three letters, one for the premise and one for each conclusion.
5. Let $X$ satisfy the hypothesis of Target T8, and let $X'' \to X$ be a proper birational morphism. Show that $X''$ satisfies the hypothesis of Target T8, and that a resolution of $X''$ gives a resolution of $X$. Hint: $\operatorname{ZR}_{X''} = \operatorname{ZR}_X$ by Proposition 12.2.8.
6. In Example 12.1.5, compute the center on $X$ and on $\operatorname{Bl}_O X$ of the valuation with ring $k[x, u]_{(u)}$. Show that the center on $X$ is the generic point of the line $y = z = 0$, and that it is a regular point of $X$. Hint: $x$ is a unit in the valuation ring, and $y = z^2/x$.

### What this section does not prove

- It does not prove Target T8, local uniformization in dimension 4, or resolution in dimension 4 in characteristic $p$.
- It does not prove $\mathrm{Fund}_4$, K1, K2 or K4.
- It does not prove that K2 holds for one triple that is not regular in the sense of Section 3.24: (A$^{\rm w}$) is easy when $V_0$ or $V_1$ is regular, and it fails for one choice on the toric pair of Construction 3.24.19.
- It gives no route from Target T8 over an algebraic closure $\bar k$ to Target T8 for one variety over $k$. Over $k$ itself the route needs $\mathrm{Fund}_4$, or K1 and K2, over $k$, and these are open.
- It does not prove $\mathrm{RegChow}_4$, which the projective Lean form of K2 contains (Remark 12.1.16).
- It does not prove the reverse of Proposition 12.1.6, part 2.

### Status

- Conjecture 12.1.1 is Conjecture 2.9.7. It is open for each prime $p$.
- Lemma 12.1.4 and Propositions 12.1.6 and 12.1.7 are proved here. They are elementary, and we do not claim that they are new. Proposition 12.1.7 is the argument of Theorem 3.24.4 and of [Cut09, Theorems 16.1 and 16.2], with Theorem 12.3.9 in place of the compactness step.
- Proposition 12.1.8 is a step of logic, and it is proved in Lean.
- Conjectures 12.1.9, 12.1.10 and 12.1.11 are open. The two relations after Conjecture 12.1.11 are proved here: K4 follows from K1 and K2 over each field of characteristic $p$ together with K6 over each field, and also from K5 together with K6 over each field.
- Proposition 12.1.7 holds over each field, with $\mathrm{Fund}_4$ over that field (the paragraph after its proof).
- Remark 12.1.16 proves that the Lean form of K2 is equivalent to the conclusion of $\mathrm{Fund}_4$, given Step 5, and that its projective form contains $\mathrm{RegChow}_4$, which is open in characteristic $p$. These facts are proved in Lean on `main`.
- Proposition 12.1.12 is Proposition 3.24.21 with Lemma 3.25.3, results of this project. Corollary 12.1.13 is conditional on K1 and K2.
- Lean: Proposition 12.1.7 is proved on `main` for the models of Zariski, with $\mathrm{Fund}_4$ as its only hypothesis (boxes E8 and E9). Part 3 of Proposition 12.1.6 is proved on `main` for the models of Zariski (box C4). Proposition 12.1.12 is proved on `main` for the models of Zariski, with K1, Step 5 and K2 as hypotheses (boxes E5 and A1n). Corollary 12.1.13 is proved on `main` for the models of Zariski, with exactly the three hypotheses K1, Step 5 and K2 (box A1n). It is also proved with the three hypotheses K1, the bridge S5b and K2 in the projective form, because box S5a proves Step 5 in the projective form from the model form of K1 (pull request #792). Box S5b proves the bridge from the theorem of Nagata (pull request #837), so it is also proved with the three hypotheses K1, K2 in the projective form and the theorem of Nagata. These are conditional results. K1, K2 and K4 are open, and so is the kernel K5 of the Lean plan: Target T8 for one variety over a field that is not algebraically closed (Remark 12.1.15). Section 12.9 gives the names.

### Notes and references

The two layers are the layers of Section 2.7. The route through $\mathrm{Fund}_4$ is the route of Zariski [Zar44] and of Cutkosky [Cut09]. The kernels and their Lean names come from the Lean module `Singularity/Valuation/OpenCasePatchFund4.lean` and from Sections 3.24, 3.25 and 3.29.

- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited only for the history.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: Theorem 15.1, Corollary 15.2 and Theorems 16.1 and 16.2. The numbers are those of the journal version, and the Notes of Section 12.6 map them to arXiv version 3.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: through Section 2.9, for the patching in dimension 3.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: the quoted sentence of Section 1.2(ii).
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751, and the survey arXiv 1509.06350. Used: Definition 2.22 and the report on the equivalence of the embedded forms.
- [CM17] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, arXiv 1711.02726. Used: Definition 1.1.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Chapter II, Exercise 4.9 and Theorem 7.6, and Chapter III, Exercise 5.7(d).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 20.3, as elsewhere in this handbook.
- [Stacks] The Stacks project. Used: Chow's lemma, Tag 0200, as elsewhere in this handbook.
