---
title: "Dimension 3: patching by Zariski, Cutkosky and Cossart-Piltant"
nodes: [SG0000001J, SG0000001D, SG0000001C, SG0000001F, SG0000001V, SG0000004A, SG000000BQ, SG000000BV, SG000000BY, SG000000C1, SG000000C3, SG000000C5, SG000000C6, SG000000C7, SG000000C9, SG000000CC]
sources: [Zar44, Cut09, Cut99, CP08, CP09, CP19, Abh56, Abh59, Cos92, CJS20, Lip78, Har, ZS2, Pil]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension 3: patching by Zariski, Cutkosky and Cossart-Piltant

This section gives the patching step in dimension 3 in full. The main result is the theorem of Cutkosky [Cut09, Theorem 15.1], here Theorem 12.6.6. We give its proof step by step, and we mark each place where the proof uses dimension 3. Then we derive the consequences of Cutkosky [Cut09, Corollary 15.2 and Theorems 16.1 and 16.2], we compare the proof with the patching of Cossart and Piltant [CP08, CP09, CP19], and we list the steps that need an open statement in dimension 4.

The section uses Sections 12.2 and 12.3, and two sections that come before it in this part: "The bookkeeping of the forms" (Section 12.4) and "Dimension two in full" (Section 12.5). From Section 12.5 we use only the local factorization theorem for regular local rings of dimension 2. From Section 3.24 we use the proof of Theorem 3.24.13, which is the proof of Cutkosky written for dimension 4.

### Setting

Unless we say otherwise, $k$ is an algebraically closed field of any characteristic, and $K$ is a function field over $k$. A *variety* is an integral separated scheme of finite type over $k$. A *model* of $K/k$ is a variety with function field $K$, as in Section 12.2. A valuation of $K/k$ is a valuation ring $\mathcal{O}_\nu$ of $K$ that contains $k$. The center of $\nu$ on a model $X$ is the point $x$ such that $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$. It is unique if it exists (Proposition 12.2.5), it exists if $X$ is proper (Proposition 12.2.8), and a birational morphism maps centers to centers (Proposition 12.2.8). We write $\mathrm{Reg}\, X$ for the regular locus, which is open (Theorem 12.3.6), and $\mathrm{Sing}\, X$ for its complement.

A center is not always a closed point. A valuation whose residue field is $k$ has a closed point as its center on each model, because the residue field of the center embeds into the residue field of the valuation. Cutkosky works with these valuations. We do not need this restriction (Corollary 12.6.7).

**Definition 12.6.1 ($\mathrm{Fund}_n(k)$).** Let $n \ge 1$. $\mathrm{Fund}_n(k)$ is the statement: for each function field $K/k$ of transcendence degree $n$ and each pair $V_0$, $V_1$ of normal projective models of $K/k$, let $N$ be the set of the valuations of $K/k$ whose center on $V_0$ or on $V_1$ is a regular point. Then there is a normal projective model $W$ of $K/k$, with birational morphisms $W \to V_0$ and $W \to V_1$, such that each $\nu \in N$ has a regular center on $W$.

Node: SG000000BQ · Lean: for $n = 4$, `Singularity.FundamentalTheoremFour` (the statement only, with complete models in place of projective models)

The faithful Lean form for one function field is `Singularity.T8KernelsQP.FundamentalPairProjective`, in the file `Singularity/Valuation/T8KernelsQP.lean`. Its models $V_0$, $V_1$ and $W$ are projective and normal, as in the definition. The older forms `Singularity.FundamentalTheoremFour`, `Singularity.T8Reductions.FundamentalPair` and `Singularity.FundamentalTheoremInDim` take complete normal models $V_0$ and $V_1$. Each projective model is complete, so these forms have more inputs, and in this sense they are stronger. The form with complete inputs and a projective output, `Singularity.T8KernelTwoTrivial.FundamentalPairProj`, gives the faithful form (`Singularity.T8KernelsQP.fundamentalPairProjective_of_fundamentalPairProj`). We do not know if the faithful form gives the forms with complete inputs. Target T8 needs only the faithful form (Proposition 12.1.7 and `Singularity.T8KernelsQP.patchFour_conclusion_of_fundamentalPairProjective`).

For $n = 4$ this is Conjecture 3.24.3. The statement for the largest set $N$ gives the statement for each subset of $N$, because the conclusion is a property of each valuation separately. A triple $(V_0, V_1, N)$ with $N$ a subset of this largest set is called a triple *as in* $\mathrm{Fund}_n$.

### What patching means in dimension 3

Local uniformization gives, for each valuation, a model on which that valuation has a regular center. Compactness of the Zariski-Riemann space (Theorem 12.3.9) reduces the problem to finitely many projective models $X_1, \dots, X_m$, such that each valuation has a regular center on at least one of them. Patching is the step that replaces this finite list by one model. By induction on $m$, it is enough to patch two models, and this is the statement $\mathrm{Fund}_n$ of Definition 12.6.1. This is the two-model statement of Section 12.4.

In dimension 2 the proof of Section 12.5 works as follows. The fundamental locus of a birational map between normal surfaces is a finite set of closed points (Theorem 12.2.24). At a regular point the local ring has dimension 2, and the local factorization theorem says that a regular local ring of dimension 2 that birationally dominates another one is obtained from it by finitely many quadratic transforms. So a birational morphism between regular surfaces is a composite of point blowups, and the patching follows from this factorization.

This proof does not extend to dimension 3, for two reasons.

1. The fundamental locus of a birational map between normal 3-folds has codimension at least 2 (Theorem 12.2.24). So its components are closed points and curves. At a closed point the local ring has dimension 3.
2. Factorization fails for regular local rings of dimension 3. Let $F$ be a field and $R = F[x, y, z]_{(x, y, z)}$. Theorem 3.24.17 gives a regular local ring $S_0$ of dimension 3, the local ring of a toric variety at its torus-fixed point, that birationally dominates $R$ and is not an iterated monoidal transform of $R$, for each choice of regular centers. With $F = k$, this is a statement about a closed point of a regular 3-fold. With $F = k(t)$ it gives Corollary 3.24.18: the statement $\mathrm{Fac}_3$ of Definition 3.24.12 is false, over each field and in each characteristic.

So in dimension 3 the patching cannot factor a birational morphism into blowups. The proofs of Zariski, of Cutkosky and of Cossart and Piltant replace the global factorization by two tools. The first tool is principalization of ideals on a regular 3-fold by blowups of points and of nonsingular curves (Theorem 12.6.3). The second tool is the factorization in dimension 2, used only at the generic points of curves, where the local rings have dimension 2 (Lemmas 12.6.4 and 12.6.5). At closed points the proofs never factor. They only principalize.

### The theorem of Zariski

**Theorem 12.6.2 (Zariski, cited).** Let $K$ be a function field in three variables over an algebraically closed field $k$ of characteristic zero. Let $\mathcal{N}$ be a set of valuations of $K$, trivial on $k$. If there is a resolving system of $\mathcal{N}$ that consists of two projective models $V$ and $V'$, then there is a resolving model for $\mathcal{N}$, that is, a projective model of $K/k$ on which each valuation of $\mathcal{N}$ has a regular center.

Lean: none yet

Status: cited. This is Theorem 2.9.3, in the form of [CP19, Proposition 4.1]. Zariski proved it in [Zar44]. We do not reprove the proof of Zariski. Corollary 12.6.7 gives a proof of a statement that contains it over an algebraically closed field of any characteristic, by the method of Cutkosky.

*Sketch of the proof, from the accounts of [CP19] and [Cut09].* We did not check the sketch against [Zar44]. Cossart and Piltant write that the proof of Zariski "relies on the next three propositions which were only known for varieties of characteristic zero at the time". These are [CP19, Propositions 4.2, 4.3 and 4.4]: the factorization of Abhyankar for regular local rings of dimension 2, the embedded resolution of surfaces, and principalization of ideals on a regular scheme of dimension 3. They also write that the patching theorem itself "only requires Proposition 4.2 and Lemma 4.5". Cutkosky writes: "Zariski's original characteristic zero proof [Z4] made use of general Bertini theorems which are not valid in positive characteristic" [Cut09, Section 3, Step 4]. Here [Z4] is [Zar44]. The plan of the proof has three steps.

1. Replace $V$ and $V'$ by their normalizations, and take the graph of $V \dashrightarrow V'$. The normalization does not change a regular point, so the hypothesis stays true.
2. Remove the fundamental locus of the birational map on the regular part of one model by blowups of points and of curves. At the generic point of a fundamental curve that maps onto a curve, the two local rings are regular of dimension 2, and the factorization in dimension 2 controls the blowups. At the other points, principalization of an ideal does the work.
3. After step 2, the fundamental locus that meets the valuations of $\mathcal{N}$ lies over the singular locus of the other model. Then a final principalization and a join give the resolving model.

The proof of Theorem 12.6.6 below has the same plan. It gives each step in full.

### Principalization on a regular 3-fold

**Theorem 12.6.3 (principalization in dimension 3, cited).** Let $V$ be a nonsingular variety of dimension 3 over an algebraically closed field $k$, and let $\mathcal{I} \subseteq \mathcal{O}_V$ be a nonzero ideal sheaf. Then there is a sequence of blowups $V_n \to \dots \to V_0 = V$ such that $\mathcal{I}\mathcal{O}_{V_n}$ is locally principal. Each $V_i \to V_{i-1}$ is the blowup of a point or of a nonsingular curve that lies in the locus where $\mathcal{I}\mathcal{O}_{V_{i-1}}$ is not invertible.

Lean: none yet

Status: cited. This is Volume 6, Theorem 1.2.3, and [Cut09, Theorem 1.3]. Cutkosky derives it from his order reduction for weak transforms of ideals [Cut09, Theorem 5.6]. For quasi-projective regular 3-folds over a field with $[k : k^p] < \infty$ it is [CP08, Proposition 4.2], and for regular excellent schemes of dimension 3 it is [CP19, Proposition 4.4]. We do not prove it.

Two remarks on the statement. First, each $V_i$ is nonsingular, because the blowup of a nonsingular variety along a nonsingular center is nonsingular. Second, the theorem gives the strong form of Definition 3.25.2: the centers are regular, and they lie in the locus where the ideal is not invertible. The proof of Lemma 12.6.5 uses both properties of the centers. Theorem 12.6.3 does not use the embedded resolution of surfaces. In [Cut09] both Theorem 1.2, the embedded resolution of surfaces, and Theorem 1.3 come from Theorem 5.6.

### Two local lemmas at the generic point of a curve

The next lemma says that the local ring at the generic point of a curve on a 3-fold is the local ring of a surface over a larger field. This is the place where the patching in dimension 3 meets the theory of surfaces.

**Lemma 12.6.4 (the generic point of a curve).** Let $k$ be a field, let $U$ be a variety of dimension 3 over $k$ with function field $K$, let $\eta \in U$ be a point whose closure is a curve, and put $R = \mathcal{O}_{U,\eta}$. Then there is an element $t \in R$, transcendental over $k$, such that $k(t) \subseteq R$ and $R$ is the local ring of a point of an affine model of $K/k(t)$ of dimension 2. If $Y$ is a model of $K/k$, $y \in Y$, and $S = \mathcal{O}_{Y,y}$ dominates $R$, then $S$ is also the local ring of a point of an affine model of $K/k(t)$.

Lean: none yet

*Proof.* Let $\operatorname{Spec} B$ be an affine open set that contains $\eta$, and let $\mathfrak{q}$ be the prime of $\eta$. The field $\kappa(\eta) = \operatorname{Frac}(B/\mathfrak{q})$ has transcendence degree 1 over $k$, because the closure of $\eta$ is a curve. The ring $B/\mathfrak{q}$ is generated over $k$ by the images of finitely many elements of $B$. If all of these images were algebraic over $k$, then $\kappa(\eta)$ would be algebraic over $k$. So there is $t \in B$ whose image $\bar t \in B/\mathfrak{q}$ is transcendental over $k$. Then $t$ is transcendental over $k$. Let $f \in k[T]$ be nonzero. If $f(t) \in \mathfrak{q}$, then $f(\bar t) = 0$, which is false. So $k[t] \cap \mathfrak{q} = 0$, each nonzero $f(t)$ is a unit of $R = B_{\mathfrak{q}}$, and $k(t) \subseteq R$.

Put $\Sigma = k[t] \setminus \{0\}$ and $B' = \Sigma^{-1} B = B \otimes_{k[t]} k(t)$. It is a domain, it is generated over $k(t)$ by the generators of $B$, and its fraction field is $K$. Since $\Sigma \cap \mathfrak{q} = \emptyset$, the ideal $\mathfrak{q} B'$ is a prime of $B'$, and $B'_{\mathfrak{q}B'} = B_{\mathfrak{q}} = R$. The transcendence degree of $K$ over $k(t)$ is $3 - 1 = 2$. So $\operatorname{Spec} B'$ is an affine model of $K/k(t)$ of dimension 2, and $R$ is one of its local rings.

Now let $S = \mathcal{O}_{Y,y}$ dominate $R$. Then $t \in R \subseteq S$. A nonzero $f(t)$ is a unit of $R$, so it is not in $\mathfrak{m}_R = \mathfrak{m}_S \cap R$, and it is a unit of $S$. Let $\operatorname{Spec} C$ be an affine open set of $Y$ that contains $y$, with prime $\mathfrak{r}$. Then $S = C_{\mathfrak{r}}$, so $t = c/s$ with $c \in C$ and $s \notin \mathfrak{r}$. Replace $C$ by $C_s$. Then $t \in C$, and the argument above for $C$ in place of $B$ shows that $S$ is the local ring of $C \otimes_{k[t]} k(t)$ at the prime $\mathfrak{r}$. $\square$

*Where dimension 3 is used.* The transcendence degree of $K$ over $k(t)$ is $\dim U - 1$. It is 2, so $R$ and $S$ are local rings of surfaces. In dimension 4 the same argument makes them local rings of 3-folds over $k(t)$, and the factorization of the next lemma fails there (Proposition 3.24.22).

The field $k(t)$ is not algebraically closed, and in characteristic $p$ it is not perfect. So the next lemma needs the local factorization theorem of Section 12.5 over an arbitrary base field, and not only over $k$. Section 12.5 states it in this form, for local rings of surfaces that are models of $F/k$ with $k$ any field. It is also the theorem of Abhyankar [Abh56, Theorem 3], in the form of [CP19, Proposition 4.2], which holds for each pair of regular local rings of dimension 2.

**Lemma 12.6.5 (faithfulness at the generic point of a curve).** Let $U$ be a nonsingular variety of dimension 3 over $k$, let $K \subseteq \mathcal{O}_U$ be a nonzero ideal, let $\alpha \colon Z \to U$ be the normalized blowup of $K$, and let $\sigma \colon W = X_n \to \dots \to X_0 = U$ be a sequence of blowups as in Theorem 12.6.3, with $K \mathcal{O}_W$ invertible. Since $W$ is normal, $\sigma$ factors through a morphism $\tau \colon W \to Z$. Let $\zeta \in Z$ such that $S = \mathcal{O}_{Z,\zeta}$ is regular of dimension 2 and $R = \mathcal{O}_{U,\alpha(\zeta)}$ has dimension 2. Then there is a point $w \in W$ with $\tau(w) = \zeta$ and $\mathcal{O}_{W,w} = S$, and the birational map $\tau^{-1} \colon Z \dashrightarrow W$ is a morphism on a neighborhood of $\zeta$.

Node: SG000000BY · Lean: none yet

The ideal and the function field are both written with the letter $K$ in [Cut09]. We keep this notation, as Section 3.24 does. The meaning is clear from the context.

*Proof.* The morphism $\tau$ exists because $K \mathcal{O}_W$ is invertible, so $\sigma$ factors through the blowup of $K$ by its universal property, and then through its normalization $Z$ because $W$ is normal.

Step 1 (the quadratic sequence). Put $u = \alpha(\zeta)$. Then $S$ dominates $R$. Both rings are regular of dimension 2, because $U$ is nonsingular. Choose a valuation $\nu$ of $K/k$ that dominates $S$ (Volume 3, Theorem 1.3.2). By Lemma 12.6.4, $R$ and $S$ are local rings of surfaces over the field $k(t)$. By the local factorization theorem of Section 12.5 there is a sequence $R = S_0 \subsetneq S_1 \subsetneq \dots \subsetneq S_m = S$, in which $S_{j+1}$ is the local ring of the blowup of $\operatorname{Spec} S_j$ at its closed point at the center of $\nu$. This is the quadratic sequence of $R$ along $\nu$. The inclusions are strict: for $j < m$ the ideal $\mathfrak{m}_{S_j} S_{j+1}$ is principal, and $\mathfrak{m}_{S_j}$ is not, because $S_j$ is regular of dimension 2.

*Where dimension 3 is used.* Here, through Lemma 12.6.4. The rings $R$ and $S$ have dimension 2 because $\overline{\{u\}}$ is a curve in a 3-fold.

Step 2 ($K S_j$ is not invertible for $j < m$). The ideal $K S = K \mathcal{O}_{Z,\zeta}$ is invertible, because $K \mathcal{O}_Z$ is invertible. Suppose that $K S_j$ is invertible for some $j$. Then the morphism $\operatorname{Spec} S_j \to U$ lifts to the blowup of $K$, by its universal property, and then to $Z$, because $S_j$ is normal. The closed point of $\operatorname{Spec} S_j$ goes to a point $z \in Z$, and $S_j$ dominates $\mathcal{O}_{Z,z}$. The valuation $\nu$ dominates $S \supseteq S_j$, so it dominates $\mathcal{O}_{Z,z}$ and $\mathcal{O}_{Z,\zeta}$. By uniqueness of the center (Proposition 12.2.5), $z = \zeta$. So $S = \mathcal{O}_{Z,\zeta} \subseteq S_j \subseteq S$, and $S_j = S$. Since the sequence is strictly increasing, $j = m$.

Step 3 (follow the center of $\nu$). Let $x_i$ be the center of $\nu$ on $X_i$. Then $x_0 = u$, and $x_{i+1}$ maps to $x_i$ (Proposition 12.2.8). We show by induction on $i$ that $\mathcal{O}_{X_i, x_i} = S_{j(i)}$ for some $j(i) \le m$. For $i = 0$ we have $j(0) = 0$. Suppose that $\mathcal{O}_{X_i, x_i} = S_j$, and let $C_i$ be the center of the blowup $X_{i+1} \to X_i$.

- If $x_i \notin C_i$, then the blowup is an isomorphism over the open set $X_i \setminus C_i$, which contains $x_i$. So $\mathcal{O}_{X_{i+1}, x_{i+1}} = S_j$.
- If $x_i \in C_i$, then $K S_j$ is not invertible, because $C_i$ lies in the locus where $K \mathcal{O}_{X_i}$ is not invertible. So $j < m$ by Step 2. The ring $S_j$ has dimension 2, so the closure of $x_i$ in the 3-fold $X_i$ is a curve, and $x_i$ is not a closed point. So $C_i$ is not a point, and it is a nonsingular curve. The closure of $x_i$ is an irreducible closed subset of dimension 1 of $C_i$, so $x_i$ is the generic point of a component of $C_i$. The local ring of the reduced curve $C_i$ at a generic point is a field, so the ideal of $C_i$ at $x_i$ is the maximal ideal of $S_j$. Blowing up commutes with the flat base change $\operatorname{Spec} S_j \to X_i$, because the Rees algebra commutes with flat base change. So $X_{i+1} \times_{X_i} \operatorname{Spec} S_j$ is the blowup of $\operatorname{Spec} S_j$ at its closed point. The center $x_{i+1}$ lies on it, and its local ring is the local ring of this blowup at the center of $\nu$, which is $S_{j+1}$.

*Where dimension 3 is used.* In the second case. A center of Theorem 12.6.3 is a point or a curve. A curve through a point with a 2-dimensional local ring has this point as a generic point. So each blowup acts on $S_j$ as a quadratic transform or as the identity. In dimension 4 a center through $x_i$ can be a surface, or a curve that passes through $x_i$ without having it as a generic point. Lemma 3.24.11 treats this by a base change, and it needs the strong form of principalization in dimension 4.

So $j(i)$ increases by at most 1 at each step. At the end, $K \mathcal{O}_{W, x_n} = K S_{j(n)}$ is invertible, so $j(n) = m$ by Step 2. Put $w = x_n$. Then $\mathcal{O}_{W,w} = S$. The point $\tau(w)$ is the center of $\nu$ on $Z$ (Proposition 12.2.8), which is $\zeta$.

Step 4 ($\tau^{-1}$ is a morphism near $\zeta$). Choose an affine open set $\operatorname{Spec} A$ of $Z$ that contains $\zeta$, and an affine open set $\operatorname{Spec} B$ of $W$ that contains $w$ with $\tau(\operatorname{Spec} B) \subseteq \operatorname{Spec} A$. Then $A \subseteq B \subseteq K$. Write $B = A[b_1, \dots, b_r]$. Each $b_i$ lies in $\mathcal{O}_{W,w} = S = A_{\mathfrak{p}}$, where $\mathfrak{p}$ is the prime of $\zeta$. So $b_i = a_i / s_i$ with $s_i \notin \mathfrak{p}$. Put $s = s_1 \cdots s_r$. Then $B \subseteq A_s$, so $B_s = A_s$. So $\tau$ maps the open set $\operatorname{Spec} B_s$ of $W$ isomorphically onto the open neighborhood $\operatorname{Spec} A_s$ of $\zeta$. The inverse is a morphism $\operatorname{Spec} A_s \to W$ that agrees with $\tau^{-1}$. $\square$

The proof of Lemma 3.24.11 adds Zariski's Main Theorem and shows that $\tau$ is an isomorphism over a neighborhood of $\zeta$. The proof of Theorem 12.6.6 needs only that $\tau^{-1}$ is defined at $\zeta$.

### The theorem of Cutkosky

We state the theorem in the words of Cutkosky. In this chapter the numbers of [Cut09] are those of the journal version, and the Notes of this section map them to arXiv version 3.

**Theorem 12.6.6 (Cutkosky [Cut09, Theorem 15.1]).** Suppose that $K$ is a 3-dimensional algebraic function field over an algebraically closed field $k$. Let $N$ be a set of valuation rings of $K$ which contain $k$ and whose residue fields are $k$. Suppose that $V_0$ and $V_1$ are normal projective varieties with function field $K$ such that each element of $N$ dominates a regular point on $V_0$ or $V_1$. Then there exists a normal projective variety $W$, with birational morphisms to $V_0$ and $V_1$, such that each element of $N$ dominates a nonsingular point of $W$.

Node: SG0000001D · Lean: none yet

Status: proved here, given Theorem 12.6.3 and the local factorization theorem of Section 12.5. The proof is the proof of Cutkosky, with the repair of his text that Section 3.24 gives (the Remark after the proof of Theorem 3.24.13). It is Theorem 3.24.13 in dimension 3, where its two hypotheses are theorems. The proof does not use the hypothesis on the residue fields.

*Proof.* Put $U_i = \mathrm{Reg}\, V_i$ for $i = 0, 1$. These sets are open (Theorem 12.3.6). Each $U_i$ is a nonsingular quasi-projective 3-fold.

Step 1 (the graph). Let $\Gamma \subseteq V_0 \times V_1$ be the closure of the graph of the birational map $V_0 \dashrightarrow V_1$. The projection $\Gamma \to V_0$ is projective and birational, and $V_0$ is quasi-projective. So $\Gamma \cong \mathrm{Bl}_I V_0$ for a coherent ideal $I \subseteq \mathcal{O}_{V_0}$ [Har, Theorem II.7.17].

Step 2 (make the regular part of $V_0$ dominate $\Gamma$). Apply Theorem 12.6.3 to $I|_{U_0}$ on $U_0$. This gives a sequence of blowups $W_0 \to U_0$ with $W_0$ nonsingular and $I \mathcal{O}_{W_0}$ invertible. The morphism $W_0 \to U_0$ is projective and birational, so $W_0 = \mathrm{Bl}_J U_0$ for a coherent ideal $J$ [Har, Theorem II.7.17]. By Lemma 3.24.9, with $G = V(J)$, there is a coherent ideal $J'$ on $V_0$ with $J'|_{U_0} = J$. Let $X_1 = \mathrm{Bl}_{J'} V_0$. Then $X_1$ is projective over $V_0$, and the preimage of $U_0$ in $X_1$ is $W_0$. Let $V_2$ be the normalization of the blowup of $I \mathcal{O}_{X_1}$. It is projective, because the normalization is finite (Volume 1, Theorem 2.4.7). Over $U_0$ the ideal $I \mathcal{O}_{W_0}$ is invertible, so the blowup does not change $W_0$, and $W_0$ is normal. So the preimage of $U_0$ in $V_2$ is $W_0$, and it is regular. The ideal $I \mathcal{O}_{V_2}$ is invertible, so by the universal property of the blowup $V_2 \to V_0$ factors through $\Gamma$. Let $\alpha \colon V_2 \to \Gamma \to V_1$ be the composite, and put $U_2 = \mathrm{Reg}\, V_2$.

*Where dimension 3 is used.* Theorem 12.6.3 on $U_0$. Only its weak form is used here: $W_0$ is regular and $I \mathcal{O}_{W_0}$ is invertible (Lemma 3.25.3, part 1).

Step 3 (principalize the map to $V_1$ on the regular part of $V_1$). The morphism $\alpha$ is projective and birational, and $V_2$ is normal. So $V_2 = \mathrm{Bl}_K V_1$ for a coherent ideal $K$ [Har, Theorem II.7.17], and $Z = \alpha^{-1}(U_1)$ is the blowup of $K|_{U_1}$, which is normal, so it is the normalized blowup. Apply Theorem 12.6.3 to $K|_{U_1}$ on $U_1$. This gives a sequence of blowups $W_1 \to U_1$, with $W_1$ nonsingular and $K \mathcal{O}_{W_1}$ invertible, and a morphism $\tau \colon W_1 \to Z$ as in Lemma 12.6.5. Write $W_1 = \mathrm{Bl}_H U_1$ [Har, Theorem II.7.17]. By Lemma 3.24.9 there is a coherent ideal $H'$ on $V_1$ with $H'|_{U_1} = H$. Let $\beta \colon V_3 \to V_1$ be the normalization of $\mathrm{Bl}_{H'} V_1$. Then $\beta^{-1}(U_1) \cong W_1$, because $W_1$ is regular and so normal. Let $\gamma \colon V_3 \dashrightarrow V_2$ be the birational map. On $\beta^{-1}(U_1) \cong W_1$ it is the morphism $\tau$.

*Where dimension 3 is used.* Theorem 12.6.3 on $U_1$. Here the strong form is needed, because Step 4 applies Lemma 12.6.5 to $W_1$, and that lemma follows the centers one at a time.

Step 4 (Claim A). Let $L \subseteq V_2$ be the set of the centers on $V_2$ of the valuations $\nu \in N$ whose center on $V_1$ is singular. Such a $\nu$ has a regular center on $V_0$, which lies in $U_0$. Its center on $V_2$ maps to it, so it lies in the preimage of $U_0$, which is regular. So $L \subseteq U_2$. Let $\Phi \subseteq V_2$ be the fundamental locus of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$ (Definition 3.24.10). It is closed of codimension at least 2 (Theorem 12.2.24), so each of its irreducible components is a closed point or a curve.

*Claim A.* Each irreducible component $\Gamma_2$ of $\Phi$ that meets $L$ is contained in $\alpha^{-1}(\mathrm{Sing}\, V_1)$.

*Proof of Claim A.* Let $\eta_2$ be the generic point of $\Gamma_2$, and let $p_2 \in \Gamma_2 \cap L$. Then $\eta_2$ is a generization of $p_2 \in U_2$, and $U_2$ is open, so $\eta_2 \in U_2$. Put $\eta_1 = \alpha(\eta_2)$ and $d = \dim \overline{\{\eta_1\}}$. Then $d \le \dim \Gamma_2 \le 1$. There are three cases.

- If $\eta_1 \in \mathrm{Sing}\, V_1$, then $\Gamma_2 \subseteq \alpha^{-1}(\overline{\{\eta_1\}}) \subseteq \alpha^{-1}(\mathrm{Sing}\, V_1)$, because $\mathrm{Sing}\, V_1$ is closed.
- If $d = 0$, then $\eta_1$ is a closed point, and $\alpha(p_2) \in \overline{\{\eta_1\}}$, so $\alpha(p_2) = \eta_1$. The point $p_2$ is in $L$, so it is the center of some $\nu \in N$ whose center $\alpha(p_2)$ on $V_1$ is singular. So $\eta_1 \in \mathrm{Sing}\, V_1$, and the first case applies.
- Let $d = 1$ and $\eta_1 \in U_1$. Then $\Gamma_2$ is a curve that maps onto a curve. The ring $\mathcal{O}_{V_1, \eta_1}$ is regular of dimension $3 - 1 = 2$. The ring $\mathcal{O}_{V_2, \eta_2}$ is regular, because $\eta_2 \in U_2$, and it has dimension 2. The point $\eta_2$ lies in $Z = \alpha^{-1}(U_1)$. So Lemma 12.6.5 applies to $U_1$, $K|_{U_1}$, $Z$, $W_1$ and $\zeta = \eta_2$. It says that $\tau^{-1}$ is a morphism on a neighborhood of $\eta_2$ in $Z$. On $Z$ the map $\gamma^{-1}$ is $\tau^{-1}$ followed by the open immersion $W_1 \cong \beta^{-1}(U_1) \subseteq V_3$. So $\gamma^{-1}$ is a morphism near $\eta_2$, and $\eta_2 \notin \Phi$. This contradicts $\eta_2 \in \Gamma_2 \subseteq \Phi$. So this case does not occur.

So only the first case occurs. This proves Claim A.

*Where dimension 3 is used.* Twice. First, $\dim \Phi \le 1$, so $d \le 1$, and the case $d = 2$ of Theorem 3.24.13 does not occur. Second, in the case $d = 1$ the two local rings have dimension 2, so Lemma 12.6.5 and the factorization in dimension 2 apply. In dimension 4 the case $d = 1$ involves a local ring of dimension 3 at $\eta_1$, and Claim A can fail (Theorem 3.24.20).

Step 5 (principalize the inverse map near $L$). Let $\tilde U_2$ be $U_2$ minus the union of the components of $\Phi$ that do not meet $L$. There are finitely many components, so $\tilde U_2$ is open, and it contains $L$. Put $G = \Phi \cap \tilde U_2$. It is closed in $\tilde U_2$, of codimension at least 2, and it is contained in the union of the components of $\Phi$ that meet $L$. By Claim A, this union is a closed subset of $\alpha^{-1}(\mathrm{Sing}\, V_1)$. So the closure $\bar G$ of $G$ in $V_2$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$.

Let $Z_2$ be the closure of the graph of $\tilde U_2 \dashrightarrow V_3$. It is projective and birational over $\tilde U_2$, and it is an isomorphism over $\tilde U_2 \setminus G$, where the map is a morphism. By Lemma 3.24.8, $Z_2 = \mathrm{Bl}_{J_2} \tilde U_2$ for a coherent ideal $J_2$ with $V(J_2) \subseteq G$. Apply Theorem 12.6.3 to $J_2$ on $\tilde U_2$. This gives $W_2 \to \tilde U_2$ with $W_2$ nonsingular and $J_2 \mathcal{O}_{W_2}$ invertible. Its centers lie in the locus where $J_2$ is not invertible, which lies over $V(J_2) \subseteq G$. So $W_2 \to \tilde U_2$ is an isomorphism over $\tilde U_2 \setminus G$. Since $J_2 \mathcal{O}_{W_2}$ is invertible, $W_2 \to \tilde U_2$ factors through $Z_2$, and so $W_2 \to Z_2 \to V_3$ is a morphism. By Lemma 3.24.8 again, $W_2 = \mathrm{Bl}_{H_2} \tilde U_2$ with $V(H_2) \subseteq G$. By Lemma 3.24.9 there is a coherent ideal $J'$ on $V_2$ with $J'|_{\tilde U_2} = H_2$ and $J' = \mathcal{O}_{V_2}$ on $V_2 \setminus \bar G$. Let $\delta \colon V_4 \to V_2$ be the normalization of $\mathrm{Bl}_{J'} V_2$. Then $\delta^{-1}(\tilde U_2) \cong W_2$, and $\delta$ is an isomorphism over $V_2 \setminus \bar G$, because $V_2$ is normal.

*Where dimension 3 is used.* Theorem 12.6.3 on $\tilde U_2$. Only the weak form is used: $W_2$ is regular, $J_2 \mathcal{O}_{W_2}$ is invertible, and $W_2 \to \tilde U_2$ is an isomorphism over $\tilde U_2 \setminus G$ (Lemma 3.25.3, part 3).

Step 6 (the join). Let $V_5$ be the normalization of the closure of the graph of $V_4 \dashrightarrow V_3$ in $V_4 \times V_3$. It is a normal projective model of $K$, and it has birational morphisms to $V_4$, $V_2$, $V_0$, $V_3$ and $V_1$. Let $\nu \in N$, with center $p_i$ on $V_i$ for $i = 0, \dots, 5$. These centers exist because the models are projective, and the morphisms map them to each other (Proposition 12.2.8). If a birational map $f$ from a normal model $Y$ to a projective model $Y'$ is a morphism on an open set $O \subseteq Y$, then over $O$ the closure of the graph of $f$ is the graph of $f|_O$, which is isomorphic to $O$ and normal. This is Lemma 12.2.20 for the open set $O$.

- Suppose that $p_1 \in U_1$. Then $p_3 \in \beta^{-1}(U_1) \cong W_1$, so $p_3$ is regular, and $\gamma = \tau$ is a morphism near $p_3$ with $\gamma(p_3) = p_2$. Since $\alpha(p_2) = p_1$ is regular and $\bar G \subseteq \alpha^{-1}(\mathrm{Sing}\, V_1)$, the point $p_2$ is not in $\bar G$. So $\delta$ is an isomorphism over a neighborhood of $p_2$, and $\delta^{-1} \circ \gamma \colon V_3 \dashrightarrow V_4$ is a morphism near $p_3$. By the remark above, applied to $V_3 \dashrightarrow V_4$, the morphism $V_5 \to V_3$ is an isomorphism near $p_5$, and $\mathcal{O}_{V_5, p_5} \cong \mathcal{O}_{V_3, p_3}$ is regular.
- Suppose that $p_1 \in \mathrm{Sing}\, V_1$. Then $p_2 \in L \subseteq \tilde U_2$, so $p_4 \in \delta^{-1}(\tilde U_2) \cong W_2$ is regular, and $W_2 \to V_3$ is a morphism. So $V_4 \dashrightarrow V_3$ is a morphism near $p_4$, and $\mathcal{O}_{V_5, p_5} \cong \mathcal{O}_{V_4, p_4}$ is regular.

So $W = V_5$ has the required property. $\square$

The following table lists the steps, what each step uses, and whether it uses dimension 3.

| Step | Input | Uses dimension 3 |
|---|---|---|
| 1 | graph and blowup [Har, Theorem II.7.17] | no |
| 2 | Theorem 12.6.3 on $U_0$, weak form | yes, principalization on a regular 3-fold |
| 3 | Theorem 12.6.3 on $U_1$, strong form | yes, principalization on a regular 3-fold |
| 4, cases $\eta_1$ singular and $d = 0$ | definitions of $L$ and $\Phi$ | no |
| 4, case $d = 1$ | Lemmas 12.6.4 and 12.6.5, the factorization of Section 12.5 | yes, the local rings have dimension 2 |
| 4, no case $d = 2$ | Theorem 12.2.24 | yes, $\dim \Phi \le 1$ |
| 5 | Lemmas 3.24.8 and 3.24.9, Theorem 12.6.3 on $\tilde U_2$, weak form | yes, principalization on a regular 3-fold |
| 6 | Lemma 12.2.20, Proposition 12.2.8 | no |

The proof does not use the embedded resolution of surfaces (Volume 6, Theorem 1.2.2, [Cut09, Theorem 1.2]). In [Cut09] the embedded resolution of surfaces enters the local step, that is, the proof of local uniformization [Cut09, Theorem 14.4]. Cutkosky writes of this step: "This step is where the theorem on principalization of ideals (Theorem 1.3) is required. It is essential in this application that we blow up only above the locus where the ideal sheaf is not principal" [Cut09, Section 3, Step 4].

**Corollary 12.6.7 ($\mathrm{Fund}_3$).** Let $k$ be an algebraically closed field of any characteristic. Then $\mathrm{Fund}_3(k)$ holds. In particular, Theorem 12.6.2 holds over each algebraically closed field.

Node: SG0000001D · Lean: none yet

Status: proved here, given Theorem 12.6.3 and the local factorization theorem of Section 12.5. The statement is elementary given the proof of Cutkosky, and we do not claim that it is new.

*Proof.* Let $(V_0, V_1, N)$ be as in Definition 12.6.1, with $N$ the largest set. Run the proof of Theorem 12.6.6. It uses the elements of $N$ only through their centers on $V_0, \dots, V_5$. It uses that these centers exist, that the morphisms map them to each other, and that each $\nu \in N$ has a regular center on $V_0$ or on $V_1$. It never uses that a center is a closed point or that the residue field is $k$. In Step 4, the case $d = 0$ uses only that $\alpha(p_2)$ is the center of $\nu$ on $V_1$. So the proof gives $\mathrm{Fund}_3(k)$.

For Theorem 12.6.2, let $V$ and $V'$ be projective models such that each $\nu \in \mathcal{N}$ has a regular center on $V$ or on $V'$. Let $\bar V$ and $\bar V'$ be their normalizations, which are normal and projective (Volume 1, Theorem 2.4.7). A regular local ring is normal, so the normalization is an isomorphism over a neighborhood of each regular point, and each $\nu \in \mathcal{N}$ has a regular center on $\bar V$ or on $\bar V'$. Apply $\mathrm{Fund}_3(k)$ to $\bar V$ and $\bar V'$. $\square$

### The consequences in [Cut09]

Cutkosky uses Theorem 12.6.6 only for valuations with residue field $k$, because his local uniformization theorem [Cut09, Theorem 14.4] treats only these valuations. The next lemma passes to the other valuations.

**Lemma 12.6.8 (composite valuations).** Let $K/k$ be a function field, with $k$ algebraically closed.

1. Let $\mathcal{O}_\nu$ be a valuation ring of $K/k$, with maximal ideal $\mathfrak{m}_\nu$. There is a valuation ring $\mathcal{O}^*$ of $K/k$ with residue field $k$ such that $\mathcal{O}^* \subseteq \mathcal{O}_\nu$, $\mathfrak{m}_\nu$ is a prime of $\mathcal{O}^*$, and $\mathcal{O}_\nu = \mathcal{O}^*_{\mathfrak{m}_\nu}$. If $\mathcal{O}_\nu$ dominates the local ring $\mathcal{O}_{X,x}$ of a closed point $x$ of a model $X$, then so does $\mathcal{O}^*$.
2. In part 1, let $X$ be a model on which $\mathcal{O}^*$ has a regular center $p^*$. Then $\mathcal{O}_\nu$ has a regular center $p$ on $X$, and $\mathcal{O}_{X,p}$ is a localization of $\mathcal{O}_{X,p^*}$.
3. Each closed point of a model of $K/k$ is the center of a valuation of $K/k$ with residue field $k$.

Lean: none yet

Status: proved here. This is the construction of composite valuations that Cutkosky quotes from [Abh59, page 57] in the proof of [Cut09, Theorem 16.1].

*Proof.* Part 1. Let $\kappa_\nu$ be the residue field of $\mathcal{O}_\nu$, and write $a \mapsto \bar a$ for the residue map. If $\bar a_1, \dots, \bar a_r \in \kappa_\nu$ are algebraically independent over $k$, then so are $a_1, \dots, a_r \in K$: a nonzero relation $f(a) = 0$ with $f$ over $k$ reduces to $f(\bar a) = 0$. So $\kappa_\nu$ has finite transcendence degree $r$ over $k$. First we find a valuation ring $\mathcal{O}'$ of $\kappa_\nu$ that contains $k$ and has residue field $k$. If $r = 0$, then $\kappa_\nu$ is algebraic over $k$, so $\kappa_\nu = k$, and we put $\mathcal{O}' = \kappa_\nu$. If $r \ge 1$, choose a transcendence basis $s_1, \dots, s_r$ of $\kappa_\nu$ over $k$. For a nonzero polynomial $f = \sum c_a s^a$ in $k[s_1, \dots, s_r]$, let $w(f) \in \mathbb{Z}^r$ be the smallest exponent $a$ with $c_a \ne 0$ in the lexicographic order. Since the lexicographic order is compatible with addition, the smallest terms multiply, and $w(fg) = w(f) + w(g)$. Also $w(f + g) \ge \min(w(f), w(g))$. So $w$ extends to a valuation of $k(s)$ by $w(f/g) = w(f) - w(g)$. Let $\mathcal{O}_0$ be its valuation ring. If $w(f) = w(g) = a$, with lowest coefficients $c$ and $d$, then $w(df - cg) > a$, so $f/g$ has residue $c/d$. So the residue field of $\mathcal{O}_0$ is $k$. Choose a valuation ring $\mathcal{O}'$ of $\kappa_\nu$ that dominates $\mathcal{O}_0$ (Volume 3, Theorem 1.3.2). Then $\mathcal{O}' \cap k(s)$ is a valuation ring of $k(s)$ that dominates $\mathcal{O}_0$, so it is $\mathcal{O}_0$, because valuation rings are maximal for domination. Since $\kappa_\nu$ is algebraic over $k(s)$, the residue field of $\mathcal{O}'$ is algebraic over the residue field $k$ of $\mathcal{O}_0$ [ZS2, Chapter VI]. Since $k$ is algebraically closed, the residue field of $\mathcal{O}'$ is $k$.

Put $\mathcal{O}^* = \{ a \in \mathcal{O}_\nu : \bar a \in \mathcal{O}' \}$. It is a ring, it contains $k$ and $\mathfrak{m}_\nu$, and $\mathcal{O}^* / \mathfrak{m}_\nu \cong \mathcal{O}'$. It is a valuation ring of $K$. Let $a \in K$, $a \ne 0$. If $a \notin \mathcal{O}_\nu$, then $a^{-1} \in \mathfrak{m}_\nu \subseteq \mathcal{O}^*$. If $a \in \mathfrak{m}_\nu$, then $a \in \mathcal{O}^*$. If $a$ is a unit of $\mathcal{O}_\nu$, then $\bar a$ or $\bar a^{-1}$ lies in $\mathcal{O}'$, so $a$ or $a^{-1}$ lies in $\mathcal{O}^*$. The maximal ideal of $\mathcal{O}^*$ is the preimage of the maximal ideal of $\mathcal{O}'$, so the residue field of $\mathcal{O}^*$ is the residue field $k$ of $\mathcal{O}'$. The ideal $\mathfrak{m}_\nu$ is a prime of $\mathcal{O}^*$, because $\mathcal{O}^*/\mathfrak{m}_\nu \cong \mathcal{O}'$ is a domain. The elements of $\mathcal{O}^* \setminus \mathfrak{m}_\nu$ are units of $\mathcal{O}_\nu$, so $\mathcal{O}^*_{\mathfrak{m}_\nu} \subseteq \mathcal{O}_\nu$. Conversely, let $a \in \mathcal{O}_\nu$. If $a \in \mathcal{O}^*$ there is nothing to show. Otherwise $a$ is a unit of $\mathcal{O}_\nu$ with $\bar a \notin \mathcal{O}'$, so $\bar a^{-1} \in \mathfrak{m}_{\mathcal{O}'}$. Then $a^{-1} \in \mathcal{O}^* \setminus \mathfrak{m}_\nu$, and $a = 1/a^{-1} \in \mathcal{O}^*_{\mathfrak{m}_\nu}$.

Let $x$ be a closed point of a model $X$ such that $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$. Its residue field is $k$, by the Nullstellensatz. So the image of $\mathcal{O}_{X,x}$ in $\kappa_\nu$ is $k \subseteq \mathcal{O}'$, and $\mathcal{O}_{X,x} \subseteq \mathcal{O}^*$. Also $\mathfrak{m}_x \subseteq \mathfrak{m}_\nu \subseteq \mathfrak{m}_{\mathcal{O}^*}$. So $\mathcal{O}^*$ dominates $\mathcal{O}_{X,x}$.

Part 2. We have $\mathcal{O}_{X,p^*} \subseteq \mathcal{O}^* \subseteq \mathcal{O}_\nu$. Let $P = \mathfrak{m}_\nu \cap \mathcal{O}_{X,p^*}$. It is a prime, so it corresponds to a point $p$ of $X$ that is a generization of $p^*$, with $\mathcal{O}_{X,p} = (\mathcal{O}_{X,p^*})_P$. The elements of $\mathcal{O}_{X,p^*} \setminus P$ are units of $\mathcal{O}_\nu$, so $\mathcal{O}_{X,p} \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap \mathcal{O}_{X,p} = P \mathcal{O}_{X,p}$. So $p$ is the center of $\mathcal{O}_\nu$. A localization of a regular local ring at a prime is regular [Mat, Theorem 19.3].

Part 3. Let $x$ be a closed point of a model $X$. Choose a valuation ring $\mathcal{O}_\nu$ of $K$ that dominates $\mathcal{O}_{X,x}$ (Volume 3, Theorem 1.3.2). It contains $k$. By part 1, the ring $\mathcal{O}^*$ has residue field $k$ and dominates $\mathcal{O}_{X,x}$. $\square$

**Corollary 12.6.9 (Cutkosky [Cut09, Corollary 15.2]).** Suppose that $K$ is a 3-dimensional algebraic function field over an algebraically closed field $k$. Let $N$ be the set of all valuation rings of $K$ which contain $k$ and whose residue field is $k$. Suppose that $V_1, \dots, V_n$ are normal projective varieties with function field $K$ such that each element of $N$ dominates a nonsingular point on some $V_i$, with $1 \le i \le n$. Then there exists a nonsingular projective variety $W$ such that the function field of $W$ is $K$.

Lean: none yet

Status: proved here, given Theorem 12.6.6. Cutkosky writes that the proof "is immediate from induction on the statement of Theorem 15.1". We give the induction and the last step. Proposition 2.9.10 does the same induction in dimension 4, from the two-model statement.

*Proof.* Put $W_1 = V_1$. Suppose that $W_j$ is a normal projective model such that each element of $N$ with a regular center on one of $V_1, \dots, V_j$ has a regular center on $W_j$. Let $N_j$ be the set of the elements of $N$ with a regular center on $W_j$ or on $V_{j+1}$. Theorem 12.6.6 for $(W_j, V_{j+1}, N_j)$ gives a normal projective model $W_{j+1}$ on which each element of $N_j$ has a regular center. Each element of $N$ with a regular center on one of $V_1, \dots, V_{j+1}$ lies in $N_j$, so $W_{j+1}$ has the property for $j + 1$. Put $W = W_n$. Each element of $N$ has a regular center on $W$.

Let $x$ be a closed point of $W$. By Lemma 12.6.8, part 3, it is the center of an element of $N$, so it is regular. The set $\mathrm{Sing}\, W$ is closed (Theorem 12.3.6). A nonempty closed subset of a variety contains a closed point. So $\mathrm{Sing}\, W$ is empty, and $W$ is nonsingular. $\square$

**Theorem 12.6.10 (existence of a nonsingular model, after [Cut09, Theorem 16.1]).** Let $K$ be a function field of transcendence degree 3 over an algebraically closed field $k$. Assume that each valuation ring $\mathcal{O}$ of $K/k$ with residue field $k$ dominates a regular local ring $A$ with fraction field $K$ that is essentially of finite type over $k$. Then there is a nonsingular projective variety with function field $K$.

Lean: none yet

Status: proved here, given Theorem 12.6.6. This is the proof of [Cut09, Theorem 16.1]. Cutkosky states the theorem for $k$ of characteristic not 2, 3 or 5, and he gets the hypothesis from his local uniformization theorem [Cut09, Theorem 14.4]. That theorem is cited here, not proved. In each characteristic the hypothesis follows from the local uniformization of Cossart and Piltant (Volume 6, Theorem 1.1.6) and Lemma 12.1.4, parts 1 and 2.

*Proof.* Step 1 (one model for each valuation). Let $\mathcal{O}_\nu$ be a valuation ring of $K/k$. Let $\mathcal{O}^*$ be as in Lemma 12.6.8, part 1. By hypothesis $\mathcal{O}^*$ dominates a regular local ring $A$ as in the statement. By Lemma 12.1.4, part 2, $A = B_{\mathfrak{q}}$ for an affine model $\operatorname{Spec} B$, and the center of $\mathcal{O}^*$ on $\operatorname{Spec} B$ is $\mathfrak{q}$. Write $B = k[b_1, \dots, b_r]$, embed $\operatorname{Spec} B$ in $\mathbb{A}^r_k \subseteq \mathbb{P}^r_k$, let $\bar X$ be its closure, and let $W_\nu$ be the normalization of $\bar X$. It is a normal projective model (Volume 1, Theorem 2.4.7). The ring $B_{\mathfrak{q}}$ is regular, so it is normal. Normalization commutes with localization, so there is exactly one point $p^*$ of $W_\nu$ over $\mathfrak{q}$, with local ring $B_{\mathfrak{q}}$. It is the center of $\mathcal{O}^*$ on $W_\nu$, and it is regular. By Lemma 12.6.8, part 2, the center of $\mathcal{O}_\nu$ on $W_\nu$ is regular.

Step 2 (compactness). For each $\nu$ let $\mathcal{U}_\nu$ be the set of the valuations of $K/k$ whose center on $W_\nu$ is regular. Cover $W_\nu$ by affine open sets $\operatorname{Spec} A_1, \dots, \operatorname{Spec} A_s$. Each valuation has a center on the projective model $W_\nu$, and the center lies in some $\operatorname{Spec} A_j$. So $\mathcal{U}_\nu$ is the union of the sets $c_{A_j}^{-1}(\mathrm{Reg}\, W_\nu \cap \operatorname{Spec} A_j)$, which are open by Theorem 12.3.6 and Corollary 12.3.7. The sets $\mathcal{U}_\nu$ cover the Zariski-Riemann space of $K/k$, because $\nu \in \mathcal{U}_\nu$. This space is quasi-compact (Theorem 12.3.2). So finitely many $W_{\nu_1}, \dots, W_{\nu_n}$ suffice.

Step 3 (patching). Each valuation of $K/k$, and in particular each valuation with residue field $k$, has a regular center on some $W_{\nu_i}$. Corollary 12.6.9 gives a nonsingular projective model. $\square$

**Theorem 12.6.11 (Cutkosky [Cut09, Theorem 16.2]).** Let $V$ be a projective variety of dimension 3 over an algebraically closed field $k$, and assume that its function field has a nonsingular projective model $W_0$. Then there exist a nonsingular projective variety $W$ and a birational morphism $\varphi \colon W \to V$.

Lean: none yet

Status: proved here, given Theorem 12.6.3. Cutkosky states it for $k$ of characteristic not 2, 3 or 5, where Theorem 12.6.10 with [Cut09, Theorem 14.4] gives $W_0$. By Volume 6, Theorem 1.1.6, and Theorem 12.6.10, the hypothesis holds in each characteristic.

*Proof.* Let $\Gamma \subseteq V \times W_0$ be the closure of the graph of the birational map $V \dashrightarrow W_0$. The projection $\Gamma \to W_0$ is projective and birational, so $\Gamma \cong \mathrm{Bl}_I W_0$ for a coherent ideal $I$ [Har, Theorem II.7.17]. Theorem 12.6.3 gives a sequence of blowups $W \to W_0$ of points and nonsingular curves with $I \mathcal{O}_W$ invertible. Then $W$ is nonsingular, and it is projective, because $W \to W_0$ is projective. By the universal property of the blowup, $W \to W_0$ factors through $\Gamma$. The composite $W \to \Gamma \to V$ is birational. $\square$

*Where dimension 3 is used.* Theorem 12.6.11 uses Theorem 12.6.3 on the nonsingular 3-fold $W_0$. Theorem 12.6.10 and Corollary 12.6.9 use dimension 3 only through Theorem 12.6.6.

**Remark 12.6.12 (what the patching does not give).** The model $W$ of Theorem 12.6.11 is not an isomorphism over $\mathrm{Reg}\, V$. Cutkosky gets this stronger form in a separate step, the last section of [Cut09], Section 17, with [Cut09, Lemma 17.1] on the strict transforms of curves and the method of Cossart [Cos92]. Both Step 4 and Step 5 of his outline use that "a birational morphism of nonsingular 3-folds factors in a canonical way over the general point of a curve", and of this fact he writes: "This fails completely in higher dimensions" [Cut09, Section 3, Steps 4 and 5]. This step is not part of the patching. Target T8 and Conjecture 2.9.7 ask only for a regular model, so they do not need it. Also, the hypothesis on the characteristic in [Cut09, Theorem 1.1] comes from the local step [Cut09, Theorem 14.4], which uses the embedded resolution of surfaces. Theorems 12.6.6 and 12.6.11 and Corollary 12.6.9 have no hypothesis on the characteristic.

### Cossart and Piltant

Cossart and Piltant prove resolution of quasi-excellent schemes of dimension 3 in each characteristic, including mixed characteristic. The patching part of their proof is in [CP19, Section 4]. Section 2.9 states it as Theorem 2.9.6. We repeat the part that does the patching. We did not open [CP19] beyond the parts that Sections 2.9 and 3.24 quote, and we take the numbers of its statements from those sections, which use arXiv version 2.

**Theorem 12.6.13 (Cossart and Piltant [CP19, Lemma 4.5 and Proposition 4.6], cited).** Let $A$ be a reduced excellent Noetherian domain of dimension 3.

1. Let $\mathcal{X} \to \operatorname{Spec} A$ and $\mathcal{Y} \to \operatorname{Spec} A$ be projective birational morphisms, with birational map $\rho \colon \mathcal{Y} \dashrightarrow \mathcal{X}$ and fundamental locus $\mathcal{F} \subseteq \mathcal{Y}$. There is a sequence $\pi \colon \mathcal{Y}' \to \mathcal{Y}$ of blowups along regular centers, each center fundamental for the map at its stage, such that $\rho \circ \pi$ is a morphism on $\pi^{-1}(\mathcal{F} \cap \mathrm{Reg}\, \mathcal{Y})$.
2. Let $\mathcal{X}$ be a reduced separated Noetherian quasi-excellent scheme of dimension at most 3, and assume (LU) of Theorem 2.9.6 for each local ring of dimension 3 of each irreducible component of $\mathcal{X}$. Then there is a proper birational morphism $\pi \colon \mathcal{X}' \to \mathcal{X}$ with $\mathcal{X}'$ regular, $\pi$ an isomorphism over $\mathrm{Reg}\, \mathcal{X}$, and $\pi^{-1}(\mathrm{Sing}\, \mathcal{X})$ a strict normal crossings divisor.

Node: SG0000001V · Lean: none yet

Status: cited. This is Theorem 2.9.6. Part 2 is [CP19, Theorem 1.1] in the form of Theorem 2.1.4. We do not prove it.

In Step 3 of the proof of [CP19, Proposition 4.6], the patching problem is this: for projective birational morphisms $\mathcal{X}_1, \mathcal{X}_2 \to \operatorname{Spec} A$, find a projective birational $\mathcal{Y} \to \operatorname{Spec} A$ with morphisms $\pi_i \colon \mathcal{Y} \to \mathcal{X}_i$ such that $\pi_1^{-1}(\mathrm{Reg}\, \mathcal{X}_1) \cup \pi_2^{-1}(\mathrm{Reg}\, \mathcal{X}_2) \subseteq \mathrm{Reg}\, \mathcal{Y}$. Each point of $\mathcal{Y}$ is the center of a valuation, so this condition says that each valuation with a regular center on $\mathcal{X}_1$ or on $\mathcal{X}_2$ has a regular center on $\mathcal{Y}$. So it is the analogue of $\mathrm{Fund}_3$ over $\operatorname{Spec} A$, for the largest set $N$. Cossart and Piltant write: "As indicated in [85] on p.539, Zariski's Patching Theorem only requires Proposition 4.2 and Lemma 4.5 (here in our characteristic free context) in order to deduce step 3 from (LU)."

Their patching differs from the patching of Cutkosky in five ways.

1. *The base.* Cutkosky works with varieties over an algebraically closed field. Cossart and Piltant work with schemes that are projective over the spectrum of an excellent domain $A$ of dimension 3. This includes the arithmetic case.
2. *The input.* Cutkosky uses local uniformization for the valuations with residue field $k$, and Lemma 12.6.8 passes to the others. The input (LU) of Cossart and Piltant is relative to a local domain, and it asks only for the valuations whose residue field is algebraic over the residue field of the local domain: "The assumption on $v$ in (LU) means that $v$ is a closed point of $\mathrm{Zar}(\mathcal{X})$" [CP19, proof of Proposition 4.6, Step 3].
3. *The mechanism.* Cutkosky principalizes on both models and compares them through Claim A. Cossart and Piltant remove the fundamental locus $\mathcal{F}^\circ = \mathcal{F} \cap \mathrm{Reg}\, \mathcal{Y}$ directly (part 1). They use $\dim \mathcal{F}^\circ \le 1$, they blow up closed points and curves, and they use the factorization in dimension 2 [CP19, Proposition 4.2] at the generic points of fundamental curves. There they need that the ideal of the center becomes invertible above the generic point $\xi$ of the image curve, that is, that $\mathfrak{m}_R S$ is principal for the two local rings $R \subsetneq S$ of dimension 2. Then they finish with principalization [CP19, Proposition 4.4]. As Proposition 3.24.22 records, this gives that the preliminary principalization is an isomorphism away from finitely many closed points.
4. *The output.* Cutkosky's patching gives only a model on which the valuations of $N$ have regular centers. Cossart and Piltant also make the resolution an isomorphism over the regular locus, with the work of Cossart [Cos92] (Step 4 of their proof), and they make the preimage of the singular locus a strict normal crossings divisor with the embedded resolution of Cossart, Jannsen and Saito [CP19, Proposition 4.3], [CJS20]. Step 1 of their proof reduces to an irreducible scheme of dimension 3, with resolution in dimension at most 2 by Lipman [Lip78].
5. *The earlier papers.* In [CP08, CP09] the base is a quasi-projective variety over a field $k$ with $[k : k^p] < \infty$. There the principalization on a regular 3-fold is [CP08, Proposition 4.2], and [CP08, Proposition 9.1] gives the descent of local uniformization from the Henselization. We did not open [CP08] for its patching step, so we do not describe it.

Both proofs use dimension 3 in the same two places: the fundamental locus on the regular part has dimension at most 1, and at the generic point of a fundamental curve the local rings have dimension 2. At this point Cutkosky needs that $S$ is an iterated quadratic transform of $R$, and Cossart and Piltant need that $\mathfrak{m}_R S$ is principal when $S \ne R$. In dimension 2 both statements are the factorization theorem. Piltant gives an axiomatic form of the patching theorem of Zariski [Pil]. We did not use it here.

### What goes wrong in dimension 4

We run the proof of Theorem 12.6.6 with $\dim = 4$. Section 3.24 does this in Theorem 3.24.13, and Section 3.25 sorts the uses of principalization. The following list contains no new claim. It collects, for each step, what the step needs in dimension 4 and the status of that statement.

**Remark 12.6.14 (the steps in dimension 4).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$.

1. *Steps that use no dimension.* Compactness (Theorem 12.3.9), the induction on the number of models (Corollary 12.6.9, and Proposition 2.9.10 in dimension 4), composite valuations (Lemma 12.6.8), Lemma 12.6.4 with $k(t)$ and a local ring of dimension 3, the graph (Step 1), Lemmas 3.24.8 and 3.24.9, the cases of Step 4 where $\eta_1$ is singular or $d = 0$, and the join (Step 6). These are proved in dimension 4.
2. *Steps 2, 3 and 5.* They need principalization on a regular 4-fold. By Lemma 3.25.3, parts 1 to 3, the weak form $\mathrm{Princ}_4^{\rm w}$ is enough. This is kernel K1 (Conjecture 12.1.9). It is open in characteristic $p$. Theorem 3.29.11 shows that a form of embedded resolution of 3-folds with an isomorphism clause gives a form of it.
3. *Step 4, the case $d = 2$.* In dimension 4 the fundamental locus can have dimension 2 (Example 12.2.26), so a surface $\Gamma_2$ can map onto a surface. The local rings have dimension 2, and Lemma 3.24.11, the 4-dimensional form of Lemma 12.6.5, handles this case. But it follows the centers one at a time, so it needs the strong form $\mathrm{Princ}_4$ (Conjecture 3.24.7), and this is the only place where the strong form is used (Lemma 3.25.3, part 4).
4. *Step 4, the case $d = 1$.* Here $\eta_1$ is the generic point of a curve, and $\mathcal{O}_{V_1, \eta_1}$ has dimension 3. Lemma 12.6.4 makes it a local ring of a 3-fold over $k(t)$, and factorization fails for such rings: $\mathrm{Fac}_3$ is false (Corollary 3.24.18). On the toric pair of Construction 3.24.19, Claim A and $\mathrm{Fac}_3^L$ fail, for each choice of the principalizations in Steps 2 and 3 (Theorem 3.24.20, part 1). The weakest form of Claim A that Steps 5 and 6 need is the condition (A$^{\rm w}$) of Proposition 3.24.21. That (A$^{\rm w}$) holds for some choice of the principalizations in Steps 2 and 3 is kernel K2 (Conjecture 12.1.10). It is open, and it fails on the toric pair for one choice in Step 2 (Theorem 3.24.20, part 2). The step of Cossart and Piltant fails at the same place: $\mathfrak{m}_R S$ need not be principal, already for one monoidal transform along a curve (Proposition 3.24.22).
5. *Embedded resolution.* The plain patching does not need the embedded resolution of 3-folds, as in dimension 3 it does not need the embedded resolution of surfaces. The forms with normal crossings need it.
6. *The isomorphism over the regular locus.* It is not needed (Remark 12.6.12).
7. *The base field.* The proof works over an algebraically closed field. Kernel K4 (Conjecture 12.1.11) is the passage to other fields.

By Proposition 12.1.12, K1 and K2 over $k$ give $\mathrm{Fund}_4$ over $k$. By Proposition 12.1.7, $\mathrm{Fund}_4$ over $k$ gives Target T8 over $k$. So the list above reduces the patching in dimension 4 over an algebraically closed field to K1 and K2. Both are open, $\mathrm{Fund}_4$ is open, and Target T8 is open. Resolution of 4-folds in characteristic $p$ is open.

Node: SG0000001J · Lean: none yet

### Examples

**Example 12.6.15 (two curve blowups and a regular point of $Z$).** Let $U = \mathbb{A}^3_k = \operatorname{Spec} k[x, y, z]$ and $K = (x, y^2)$. The ideal is not invertible exactly along the line $C_0 = V(x, y)$. Blow up $C_0$. On the chart $x = y u$ the ideal is $(yu, y^2) = y(u, y)$, and on the chart $y = x v$ it is $(x, x^2 v^2) = x \mathcal{O}$, which is invertible. So the new locus where the ideal is not invertible is the line $C_1 = V(y, u)$ of the first chart. Blow up $C_1$. On the chart $u = y a$ the ideal is $y(ya, y) = y^2 \mathcal{O}$, and on the chart $y = u b$ it is $ub(u, ub) = u^2 b \mathcal{O}$. So $W$ is principalized after two blowups of nonsingular curves, as Theorem 12.6.3 says. On the chart $u = ya$ we have $a = x/y^2$, and the chart is $\operatorname{Spec} k[y, z, a]$.

Now the blowup of $K$ itself. On the chart $a = x/y^2$ it is $\operatorname{Spec} k[y, z, a]$, which is regular. On the chart $c = y^2/x$ it is $\operatorname{Spec} k[x, y, z, c]/(y^2 - cx)$, a quadric cone times a line, which is normal and singular along the line $x = y = c = 0$. So $Z = \mathrm{Bl}_K U$ is normal. Let $\zeta$ be the generic point of the curve $\{y = 0, a = e\}$ in the first chart, for a constant $e \in k$. Then $S = \mathcal{O}_{Z,\zeta} = k[y, z, a]_{(y, a - e)}$ is regular of dimension 2, and $\alpha(\zeta)$ is the generic point of $C_0$, with $R = k[x, y, z]_{(x, y)}$. The quadratic sequence is $R \subset k[y, u, z]_{(y, u)} \subset S$, with $u = x/y = ya$. Lemma 12.6.5 says that $S$ is a local ring of $W$, and this is visible on the chart $\operatorname{Spec} k[y, z, a]$ of $W$. Now let $\zeta'$ be the generic point of the singular line of $Z$. Then $\mathcal{O}_{Z,\zeta'}$ is not regular and $W$ is regular, so $\tau^{-1}$ is not a morphism near $\zeta'$. So the hypothesis that $S$ is regular in Lemma 12.6.5 is necessary.

**Example 12.6.16 (the join is not enough).** Take Example 12.2.22 times a line. Let $V_0' = \mathrm{Bl}_O \mathbb{A}^2_k \times \mathbb{A}^1_k$ and $V_1' = \mathrm{Bl}_{(x, y^3)} \mathbb{A}^2_k \times \mathbb{A}^1_k$, with the coordinate $s$ on the line. These are normal models of $k(x, y, s)$, and $V_0'$ is regular. By Example 12.2.22, the join of $V_0'$ and $V_1'$ over $\mathbb{A}^3_k$ has a chart $\operatorname{Spec} k[a, b, c, s]/(c^2 - ab)$. It is singular along the line $a = b = c = 0$, and this line maps to the line $y = r = 0$ of the chart $\operatorname{Spec} k[y, r, s]$ of $V_0'$, which is regular. Each valuation centered on this singular line has a regular center on $V_0'$. So the join of the two models does not solve the patching problem, even over the regular locus of one model. This is why Steps 2 to 5 of Theorem 12.6.6 modify the models before Step 6 takes the join. These models are not projective. The same holds for projective models that contain them as open sets.

**Example 12.6.17 (a closed point where factorization fails).** Take $F = k$ in Theorem 3.24.17. The ring $S_0$ is the local ring of a regular toric 3-fold over $k$ at its torus-fixed point, and it birationally dominates $R = k[x, y, z]_{(x, y, z)}$. No sequence of blowups along regular centers turns $R$ into $S_0$, and $\mathfrak{m}_R S_0$ is not principal. So a birational morphism of regular 3-folds need not be a composite of blowups along regular centers near a closed point. The proof of Theorem 12.6.6 never meets this problem: at a closed point of $\Phi$ it uses only the case $d = 0$ of Claim A and principalization. In dimension 4 the same ring over $k(t)$ appears at the generic point of a curve, and there the proof needs a factorization (Remark 12.6.14, item 4).

### Exercises

1. Show that the statement of Definition 12.6.1 for the largest set $N$ gives the statement for each subset of $N$. Deduce Theorem 12.6.6 from Corollary 12.6.7.
2. In the proof of Theorem 12.6.6, show directly that no component of $\Phi$ maps onto a surface of $V_1$. Hint: a component has dimension at most 1 (Theorem 12.2.24), and its image has dimension at most 1.
3. Compute all the charts of the two blowups in Example 12.6.15. Check that $W$ is covered by the charts $\operatorname{Spec} k[y, z, a]$, $\operatorname{Spec} k[u, b, z]$ and $\operatorname{Spec} k[x, v, z]$, find the points of $W$ over the generic point of the singular line of $Z$, and show that none of their local rings is equal to the local ring of $Z$ at this generic point.
4. Let $V_1$ be nonsingular in Theorem 12.6.6. Show that the set $L$ is empty, that Claim A has no content, and that one principalization on $V_1$ of an ideal $I_1$ with $\Gamma \cong \mathrm{Bl}_{I_1} V_1$ already proves the theorem. Hint: $\Gamma \to V_1$ is a projective birational morphism.
5. Show that $\mathrm{Fund}_3(k)$ gives the two-model statement of Section 12.4 in dimension 3 for normal projective models. Show that the normality is not a restriction, as in the proof of Corollary 12.6.7.
6. In Theorem 12.6.11, show that the morphism $W \to V$ is projective. Hint: $W$ is projective over $k$, and $V$ is separated.
7. Show that Lemma 12.6.4 holds for a variety $U$ of any dimension $n$, with an affine model of $K/k(t)$ of dimension $n - 1$. Which step of the proof of Lemma 12.6.5 fails for $n = 4$?

### What this section does not prove

- It does not prove principalization on a regular 3-fold (Theorem 12.6.3). It cites it from [Cut09, Theorem 1.3] and [CP19, Proposition 4.4].
- It does not prove the local factorization theorem in dimension 2. It uses it from Section 12.5.
- It does not reprove the proof of Zariski (Theorem 12.6.2), and it does not check the sketch against [Zar44].
- It does not prove local uniformization in dimension 3 ([Cut09, Theorem 14.4] and Volume 6, Theorem 1.1.6), or the results of Cossart and Piltant (Theorem 12.6.13).
- It does not give a resolution that is an isomorphism over the regular locus, or a normal crossings condition.
- It does not prove $\mathrm{Fund}_4$, K1, K2 or K4. It does not prove Target T8, local uniformization in dimension 4, or resolution in dimension 4 in characteristic $p$.

### Status

- Theorem 12.6.2 is a theorem of Zariski [Zar44], cited in the form of [CP19, Proposition 4.1]. Corollary 12.6.7 gives a proof of it over algebraically closed fields of each characteristic, given Theorem 12.6.3 and Section 12.5.
- Theorem 12.6.3 is cited from [Cut09, Theorem 1.3], [CP08, Proposition 4.2] and [CP19, Proposition 4.4].
- Lemmas 12.6.4, 12.6.5 and 12.6.8 are proved here. Lemma 12.6.5 is Lemma 3.24.11 in dimension 3, and its proof is the argument of Cutkosky in the case $d = 1$ of [Cut09, Theorem 15.1].
- Theorem 12.6.6 and Corollary 12.6.9 are results of Cutkosky [Cut09, Theorem 15.1 and Corollary 15.2]. Their proofs are given here in full, given Theorem 12.6.3 and Section 12.5, with the repair of Section 3.24.
- Corollary 12.6.7 is proved here. It is elementary given the proof of Cutkosky, and we do not claim that it is new.
- Theorems 12.6.10 and 12.6.11 are the arguments of [Cut09, Theorems 16.1 and 16.2], proved here given their inputs.
- Theorem 12.6.13 is a theorem of Cossart and Piltant, cited as Theorem 2.9.6.
- Remark 12.6.14 collects statements of Sections 3.24, 3.25 and 12.1. $\mathrm{Fund}_4$, K1, K2, K4 and Target T8 are open.

### Notes and references

The proof of Theorem 12.6.6 follows [Cut09, Section 15] and the 4-dimensional version in Section 3.24.

*The numbering of [Cut09].* Part 12 cites [Cut09] in the numbering of the journal version, Amer. J. Math. 131 (2009), no. 1, 59-127. We read the final copy of the author, which carries the journal reference, and arXiv version 4 (math/0606530v4), which says that it is the final version to appear in the journal. The two have the same numbers. We did not see the typeset pages of the journal. arXiv version 3 has other numbers, and Sections 2.7 and 2.9 use them. The map is as follows.

| journal and arXiv version 4 | arXiv version 3 |
|---|---|
| Theorems 1.2 and 1.3 | Theorems 1.2 and 1.3 |
| Section 3, Steps 4 and 5 (the outline of the proof) | the outline in Section 1, with other words |
| Theorem 14.4 (local uniformization) | Theorem 8.4 |
| Section 15, Patching | Section 9, Patching |
| Theorem 15.1 and Corollary 15.2 | Theorem 9.1 and Corollary 9.2 |
| Section 16, Theorems 16.1 and 16.2 | Section 10, Theorems 10.1 and 10.2 |
| Section 17 and Lemma 17.1 | Section 11 and Lemma 11.1 |

We checked each row in the two texts. The statements of Theorem 15.1 and Corollary 15.2 are word for word those of Theorem 9.1 and Corollary 9.2. Theorem 5.6 of the journal, order reduction for a resolution datum, has no row. Version 3 has a comparable statement, Theorem 5.1, on the weak transform of an ideal, but its form is different, and we do not claim that the two match. The quotes in this section are from the journal version. In its outline version 3 has two sentences that the journal does not have: "The patching argument in the fourth step is proven directly", and "The patching argument of Step 4 and the argument of step 5 also do not extend to higher dimensions". In the proof of Theorem 16.1 the journal quotes the composite valuations from "page 57 [Ab4]", and version 3 from "page 57 [Ab2]". Both keys are the book of Abhyankar on ramification theoretic methods, [Abh59] here. So Theorem 9.1 and Corollary 9.2 in Theorem 2.9.4 are Theorem 15.1 and Corollary 15.2 here, and Theorems 8.4 and 10.1 in Section 2.9 are Theorems 14.4 and 16.1 here.

- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited for Theorem 12.6.2 and for the history. Not opened.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Used: Theorems 1.3, 15.1, 16.1 and 16.2 and Corollary 15.2, with their proofs, Theorems 1.2, 5.6 and 14.4 (cited), Section 17 and Lemma 17.1 (cited), and the outline of the proof in Section 3.
- [Cut99] S. D. Cutkosky, Local monomialization and factorization of morphisms, Astérisque 260 (1999). Used: through Section 2.9, for the examples of Sally and Shannon.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Used: Propositions 4.2 and 9.1, through the handbook. The patching step was not opened.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Used: the setting, through the handbook.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: Propositions 4.1, 4.2, 4.3 and 4.4, Lemma 4.5 and Proposition 4.6, through Sections 2.9 and 3.24.
- [Abh56] S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: Theorem 3, the factorization in dimension 2, in the form of [CP19, Proposition 4.2] and of Section 12.5.
- [Abh59] S. Abhyankar, Ramification Theoretic Methods in Algebraic Geometry, Princeton 1959. Cited by Cutkosky for composite valuations. Lemma 12.6.8 gives a proof.
- [Cos92] V. Cossart, Modèle projectif régulier et désingularisation, Math. Ann. 293 (1992). Cited for the isomorphism over the regular locus.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, LNM 2270 (2020). Cited as [CP19, Proposition 4.3].
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for Step 1 of [CP19, Proposition 4.6].
- [Pil] O. Piltant, An axiomatic version of Zariski's patching theorem, RACSAM 107 (2013). Cited only.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Theorem II.7.17.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II, Van Nostrand 1960. Used: Chapter VI, on the residue field of an extension of a valuation.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 19.3, as elsewhere in this handbook.
