---
title: The compactification theorem of Nagata
nodes: [SG0000001J]
sources: [AM69, Mat, ZS2, Har, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The compactification theorem of Nagata

Section 12.14 uses the compactification theorem of Nagata once, in Step 3 of the proof of Proposition 12.14.11. The Lean proof of the bridge S5b has the absolute form of the theorem as a named hypothesis, `Singularity.T8Completion.NagataCompactification`. The theorem is known mathematics, so this hypothesis is not a gap in the mathematics. It is a gap in the formal proof, and box E9n of the Lean plan tamnd/singularity-lean#686 removes it. This section gives the proof that the Lean work formalizes. The statement is Theorem 12.15.25: each Zariski model of a function field is a subset of a complete Zariski model.

The theorem has several proofs. Nagata proved it in 1962 and 1963. Deligne gave a proof with blowups, and Conrad wrote it out. Lütkebohmert gave a proof in rigid geometry. Vojta gave a short proof of the general relative form for Noetherian schemes, in P. Vojta, Nagata's embedding theorem, arXiv:0706.1907 (2007). We follow the proof of Vojta. We rewrite each step in the language of Zariski models, because the Lean work uses this language (Definition 12.2.14).

The model language makes the proof shorter. A Zariski model is a finite set of finitely generated subalgebras of the function field $K$. An open subscheme is a smaller Zariski model with the same local rings. Separatedness is the separation condition of Definition 12.2.14, so we never glue schemes and never check that a glued scheme is separated. Properness over $k$ is completeness, so the valuative criterion is the definition. A blowup is a finite set of charts $C[I/g]$. So the proof needs no coherent sheaf, no Proj construction and no extension theorem for coherent sheaves. It needs commutative algebra and the theorem of Chevalley on the existence of valuations.

### The idea of the proof

Let $\mathcal{X} = \{A_1, \dots, A_n\}$ be a Zariski model. A single chart is easy to compactify. If $A = k[a_1, \dots, a_r]$, then the closure of $\operatorname{Spec} A$ in $\mathbb{P}^r_k$ under $(1 : a_1 : \dots : a_r)$ is a complete model that contains $A$ as a chart. In model language this is the projective closure $\mathcal{P}(T)$ of the set $T = \{1, a_1, \dots, a_r\}$ (Lemma 12.15.10). The difficulty is to put the charts together. The model $\mathcal{P}(T)$ and the model $\mathcal{X}$ need not glue: their union need not satisfy the separation condition. Example 12.15.11 shows this for the affine plane minus a point. The closure of one chart contracts a curve of $\mathcal{X}$ to a point.

The proof has four steps.

1. A blowup of $\mathcal{P}(T)$ away from $A$ makes the identity of $K$ a quasi-domination $\mathcal{P}(T)' \dashrightarrow \mathcal{X}$ (Definition 12.15.3). This is the theorem of Deligne (Theorem 12.15.18). Its proof uses two tools: a blowup that separates closed sets (Lemma 12.15.17), and the pole lemma (Lemma 12.15.15). For each chart $A_i$ this gives a complete model $\mathcal{Y}_i$ that contains $A_i$ with its local rings and quasi-dominates $\mathcal{X}$ (Corollary 12.15.19).
2. Two models that both contain a model $\mathcal{U}$ with its local rings glue after blowups away from $\mathcal{U}$ (Proposition 12.15.21). The glued model contains the valuations with a center on either model.
3. Let $F_i$ be the set of the valuations with a center on $\mathcal{X}$ but not on $A_i$. Remove the closure of $F_i$ from $\mathcal{Y}_i$ and add $\mathcal{X}$. The result is a model $\mathcal{M}_i$ that contains $\mathcal{X}$ with its local rings (Lemma 12.15.26). If the closures of the $F_i$ have no common point, then each valuation has a center on some $\mathcal{M}_i$.
4. The closures can meet (Example 12.15.25). A further blowup of each $\mathcal{Y}_i$ separates them (Lemma 12.15.24). Then Step 2 glues the models $\mathcal{M}_i$ into a complete model that contains $\mathcal{X}$ with its local rings. A last union puts the charts of $\mathcal{X}$ in (Corollary 12.15.5).

### Conventions

In this section $k$ is a field and $K/k$ is a function field. A *valuation* is a valuation of $K/k$, and $\operatorname{ZR}(K/k)$ is the set of the valuations (Definition 12.2.2). The trivial valuation, with ring $K$, is a valuation. For a valuation $\nu$ we write $\mathcal{O}_\nu$ and $\mathfrak{m}_\nu$ for its ring and its maximal ideal. A *chart* is an affine model of $K/k$: a finitely generated $k$-subalgebra $C \subseteq K$ with fraction field $K$. A *model* in this section is a Zariski model (Definition 12.2.14): a finite nonempty set of charts with the separation condition. We write models with calligraphic letters. For two subrings $A, B \subseteq K$, we write $AB$ for the ring that they generate. If $A$ and $B$ are charts, then $AB$ is a chart.

For a subring $S \subseteq \mathcal{O}_\nu$ we put $P_\nu(S) = \mathfrak{m}_\nu \cap S$, a prime of $S$, and $S_\nu = S_{P_\nu(S)}$. Then $S_\nu \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap S_\nu$ is the maximal ideal of $S_\nu$. We use five facts again and again.

1. If $S \subseteq S' \subseteq \mathcal{O}_\nu$, then $S_\nu \subseteq S'_\nu$. Indeed, an element of $S \setminus P_\nu(S)$ lies in $S' \setminus P_\nu(S')$, so it is a unit of $S'_\nu$.
2. If $S \subseteq S' \subseteq S_\nu$, then $S'_\nu = S_\nu$. Indeed, fact 1 gives $S_\nu \subseteq S'_\nu \subseteq (S_\nu)_\nu$, and $(S_\nu)_\nu = S_\nu$ because $S_\nu$ is local with maximal ideal $\mathfrak{m}_\nu \cap S_\nu$.
3. If $A, B \subseteq \mathcal{O}_\nu$ are subrings, then $(A_\nu B)_\nu = (AB)_\nu$. Indeed, $AB \subseteq A_\nu B \subseteq (AB)_\nu$, because $A_\nu \subseteq (AB)_\nu$ by fact 1. Now apply fact 2.
4. Let $S \subseteq \mathcal{O}_\nu \cap \mathcal{O}_\mu$. Then $S_\nu \subseteq S_\mu$ if and only if $P_\mu(S) \subseteq P_\nu(S)$. Indeed, if $P_\mu(S) \subseteq P_\nu(S)$, then each element of $S \setminus P_\nu(S)$ lies outside $P_\mu(S)$, so it is a unit of $S_\mu$. Conversely, let $S_\nu \subseteq S_\mu$ and $s \in S \setminus P_\nu(S)$. Then $s$ is a unit of $S_\nu$, hence of $S_\mu \subseteq \mathcal{O}_\mu$, so $\mu(s) = 0$ and $s \notin P_\mu(S)$.
5. Let $C$ be a chart and let $\nu$ be a nontrivial valuation with $C \subseteq \mathcal{O}_\nu$. Then $P_\nu(C) \ne 0$. Indeed, if $P_\nu(C) = 0$, then each nonzero element of $C$ is a unit of $\mathcal{O}_\nu$, so $K = \operatorname{Frac} C \subseteq \mathcal{O}_\nu$, and $\nu$ is trivial.

We use the theorem of Chevalley (Volume 3, Theorem 1.3.2) in this form: if $T$ is a subring of $K$ with $k \subseteq T$ and $Q$ is a prime of $T$, then there is a valuation $\mu$ with $T \subseteq \mathcal{O}_\mu$ and $P_\mu(T) = Q$. Indeed, a valuation that dominates the local ring $T_Q$ has this property. We say that $\mu$ *dominates* $T_Q$. We use one fact on Noetherian rings: in a Noetherian ring each ideal contains a power of its radical [AM69, Proposition 7.14], and it has finitely many minimal primes [AM69, Theorem 7.13 and Proposition 4.6]. Localization commutes with finite intersections of submodules [AM69, Corollary 3.4], and an element of a module lies in a submodule if it does so after localization at each maximal ideal [AM69, Proposition 3.8].

### Points, specialization and closures

**Definition 12.15.1 (points, open submodels and closures).** Let $\mathcal{X}$ be a model.

1. $\operatorname{ZR}_{\mathcal{X}}$ is the set of the valuations $\nu$ with a center on $\mathcal{X}$, that is, with $C \subseteq \mathcal{O}_\nu$ for some $C \in \mathcal{X}$. For $\nu \in \operatorname{ZR}_{\mathcal{X}}$ the *local ring* of $\mathcal{X}$ at $\nu$ is $\mathcal{O}_{\mathcal{X},\nu} = C_\nu$, for any $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$.
2. A model $\mathcal{U}$ is *open in* $\mathcal{X}$, and we write $\mathcal{U} \sqsubseteq \mathcal{X}$, if $\mathcal{U}$ has its local rings in $\mathcal{X}$ (Definition 12.14.1, part 2). This means: $\operatorname{ZR}_{\mathcal{U}} \subseteq \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{O}_{\mathcal{U},\nu} = \mathcal{O}_{\mathcal{X},\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{U}}$.
3. Let $\nu, \mu \in \operatorname{ZR}_{\mathcal{X}}$. Then $\nu$ *specializes* $\mu$ on $\mathcal{X}$ if $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X},\mu}$.
4. Let $P \subseteq \operatorname{ZR}(K/k)$. The *closure* $\operatorname{cl}_{\mathcal{X}}(P)$ is the set of the $\nu \in \operatorname{ZR}_{\mathcal{X}}$ that specialize some $\mu \in P \cap \operatorname{ZR}_{\mathcal{X}}$ on $\mathcal{X}$. The set $P$ is *closed in* $\mathcal{X}$ if $P \subseteq \operatorname{ZR}_{\mathcal{X}}$ and $\operatorname{cl}_{\mathcal{X}}(P) = P$.
5. A model $\mathcal{X}'$ *dominates* $\mathcal{X}$ if for each $C' \in \mathcal{X}'$ and each $\nu$ with $C' \subseteq \mathcal{O}_\nu$ some chart of $\mathcal{X}$ lies in $C'_\nu$ (Remark 12.2.17).

Lean: part 2 is `Singularity.T8Reductions.HasLocalRingsIn`, part 3 is `Singularity.T8FundamentalRoute.CenterSpecializes`, and part 5 is `Singularity.ModelDominates`.

The local ring in part 1 does not depend on $C$. If $C, C' \in \mathcal{X}$ both lie in $\mathcal{O}_\nu$, then $C \subseteq C'_\nu$ by the separation condition, so $C_\nu \subseteq C'_\nu$ by fact 2 of the conventions, and by symmetry $C_\nu = C'_\nu$. Each chart $A$ of a model $\mathcal{X}$ gives an open submodel $\{A\} \sqsubseteq \mathcal{X}$, because $\mathcal{O}_{\mathcal{X},\nu} = A_\nu$ for each $\nu$ with $A \subseteq \mathcal{O}_\nu$.

By Proposition 12.14.3 a model $\mathcal{X}$ glues to a variety $X_{\mathcal{X}}$, and the center of $\nu$ on $X_{\mathcal{X}}$ is the point with local ring $\mathcal{O}_{\mathcal{X},\nu}$. Each point is a center (Volume 3, Theorem 1.3.2). By Lemma 12.14.4, $\nu$ specializes $\mu$ on $\mathcal{X}$ if and only if the center of $\nu$ lies in the closure of the center of $\mu$. So $\operatorname{cl}_{\mathcal{X}}(P)$ is the set of the valuations whose center lies in the closure of the set of the centers of $P$. By Proposition 12.14.5, $\mathcal{U} \sqsubseteq \mathcal{X}$ means that $X_{\mathcal{U}}$ is an open subscheme of $X_{\mathcal{X}}$. We do not use these facts in the proofs. We use them only to read the statements.

**Lemma 12.15.2 (specialization).** Let $\mathcal{X}$ be a model.

1. Let $\nu, \mu \in \operatorname{ZR}_{\mathcal{X}}$ and let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Then $\nu$ specializes $\mu$ on $\mathcal{X}$ if and only if $C \subseteq \mathcal{O}_\mu$ and $P_\mu(C) \subseteq P_\nu(C)$.
2. Specialization on $\mathcal{X}$ is reflexive and transitive. For $P, Q \subseteq \operatorname{ZR}(K/k)$ we have $P \cap \operatorname{ZR}_{\mathcal{X}} \subseteq \operatorname{cl}_{\mathcal{X}}(P)$, $\operatorname{cl}_{\mathcal{X}}(\operatorname{cl}_{\mathcal{X}}(P)) = \operatorname{cl}_{\mathcal{X}}(P)$, and $\operatorname{cl}_{\mathcal{X}}(P \cup Q) = \operatorname{cl}_{\mathcal{X}}(P) \cup \operatorname{cl}_{\mathcal{X}}(Q)$.
3. Let $\mathcal{U} \sqsubseteq \mathcal{X}$. If $\nu \in \operatorname{ZR}_{\mathcal{U}}$ specializes $\mu$ on $\mathcal{X}$, then $\mu \in \operatorname{ZR}_{\mathcal{U}}$. For $\nu, \mu \in \operatorname{ZR}_{\mathcal{U}}$, $\nu$ specializes $\mu$ on $\mathcal{U}$ if and only if it does on $\mathcal{X}$. So $\operatorname{cl}_{\mathcal{U}}(P) = \operatorname{cl}_{\mathcal{X}}(P) \cap \operatorname{ZR}_{\mathcal{U}}$ for each $P \subseteq \operatorname{ZR}_{\mathcal{U}}$.
4. Let $\mathcal{X}'$ dominate $\mathcal{X}$. Then $\operatorname{ZR}_{\mathcal{X}'} \subseteq \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X}',\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{X}'}$. If $\nu$ specializes $\mu$ on $\mathcal{X}'$, then $\nu$ specializes $\mu$ on $\mathcal{X}$. So $\operatorname{cl}_{\mathcal{X}'}(P) \subseteq \operatorname{cl}_{\mathcal{X}}(P)$ for each $P \subseteq \operatorname{ZR}_{\mathcal{X}'}$. If $\mathcal{X}''$ dominates $\mathcal{X}'$, then $\mathcal{X}''$ dominates $\mathcal{X}$.

Lean: file L4 of the plan, `Singularity/Valuation/T8NagataClosed.lean`. The Lean proof is in progress.

Status: proved here.

*Proof.* Part 1. Let $\nu$ specialize $\mu$. Then $C \subseteq C_\nu = \mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X},\mu} \subseteq \mathcal{O}_\mu$. So $\mathcal{O}_{\mathcal{X},\mu} = C_\mu$, and $C_\nu \subseteq C_\mu$. Fact 4 of the conventions gives $P_\mu(C) \subseteq P_\nu(C)$. Conversely, if $C \subseteq \mathcal{O}_\mu$ and $P_\mu(C) \subseteq P_\nu(C)$, then fact 4 gives $C_\nu \subseteq C_\mu$, which is $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X},\mu}$.

Part 2. Inclusion of rings is reflexive and transitive. The three claims on closures follow at once.

Part 3. Let $D \in \mathcal{U}$ with $D \subseteq \mathcal{O}_\nu$. Then $D \subseteq \mathcal{O}_{\mathcal{U},\nu} = \mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X},\mu} \subseteq \mathcal{O}_\mu$, so $\mu \in \operatorname{ZR}_{\mathcal{U}}$. For $\nu, \mu \in \operatorname{ZR}_{\mathcal{U}}$ the local rings of $\mathcal{U}$ and of $\mathcal{X}$ agree, so the two relations agree.

Part 4. Let $\nu \in \operatorname{ZR}_{\mathcal{X}'}$ and let $C' \in \mathcal{X}'$ with $C' \subseteq \mathcal{O}_\nu$. Some $C \in \mathcal{X}$ lies in $C'_\nu \subseteq \mathcal{O}_\nu$. So $\nu \in \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{O}_{\mathcal{X},\nu} = C_\nu \subseteq (C'_\nu)_\nu = C'_\nu = \mathcal{O}_{\mathcal{X}',\nu}$ by fact 1. Now let $\nu$ specialize $\mu$ on $\mathcal{X}'$, and let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Then $C \subseteq \mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X}',\nu} \subseteq \mathcal{O}_{\mathcal{X}',\mu} \subseteq \mathcal{O}_\mu$. Let $c \in C \setminus P_\nu(C)$. Then $c$ is a unit of $\mathcal{O}_{\mathcal{X},\nu}$, hence of $\mathcal{O}_{\mathcal{X}',\mu} \subseteq \mathcal{O}_\mu$, so $c \notin P_\mu(C)$. So $P_\mu(C) \subseteq P_\nu(C)$, and part 1 shows that $\nu$ specializes $\mu$ on $\mathcal{X}$. For the last claim, let $C'' \in \mathcal{X}''$ and $C'' \subseteq \mathcal{O}_\nu$. Some $C' \in \mathcal{X}'$ lies in $C''_\nu$, and some $C \in \mathcal{X}$ lies in $C'_\nu \subseteq C''_\nu$. $\square$

Part 3 says that an open submodel is stable under generization: if the center of $\nu$ lies in the open set, so does the center of each $\mu$ that $\nu$ specializes. Part 4 says that a birational morphism maps the closure of a set into the closure of its image.

### Quasi-domination and the union trick

A birational morphism $W \to X$ of models is a domination in model language (Proposition 12.2.13 and Remark 12.2.17). The proof needs a weaker notion. Vojta calls it a quasi-domination: a morphism from an open dense subscheme $V \subseteq W$ to $X$ whose graph is closed in $W \times_k X$ (Vojta, Definition 2.1). In model language this is one inclusion of local rings at the common valuations.

**Definition 12.15.3 (quasi-domination).** Let $\mathcal{W}$ and $\mathcal{X}$ be models. Then $\mathcal{W}$ *quasi-dominates* $\mathcal{X}$, and we write $\mathcal{W} \dashrightarrow \mathcal{X}$, if $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{W},\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{W}} \cap \operatorname{ZR}_{\mathcal{X}}$.

Lean: `Singularity.T8Nagata.QuasiDominates`, in the file `Singularity/Valuation/T8NagataQdom.lean` (file L1 of the plan, pull request #857). It is stated with charts:

```lean
def QuasiDominates (W X : Set (Subalgebra k K)) : Prop :=
  ∀ V : ValuationSubring K, ∀ A ∈ X, ∀ C ∈ W, (∀ a : A, (a : K) ∈ V) →
    (∀ c : C, (c : K) ∈ V) → (A : Set K) ⊆ centerLocalRing V C
```

The two forms agree. If $A \in \mathcal{X}$ and $C \in \mathcal{W}$ lie in $\mathcal{O}_\nu$, then $A \subseteq C_\nu$ if and only if $A_\nu \subseteq C_\nu$, by fact 1 of the conventions. A model quasi-dominates itself if and only if it satisfies the separation condition.

We explain the name. Let $J$ be the join of $\mathcal{W}$ and $\mathcal{X}$ (Lemma 12.15.6 below). Then $\mathcal{W} \dashrightarrow \mathcal{X}$ says that $J$ is open in $\mathcal{W}$. In scheme language, the projection from the closure of the graph to $W$ is an open immersion onto the domain of definition of the map $W \dashrightarrow X$ (Lemma 12.2.23). So the map is a morphism on an open set of $W$, and its graph over this open set is closed in $W \times_k X$. This is Definition 2.1 of Vojta.

**Lemma 12.15.4 (properties of quasi-domination).** Let $\mathcal{W}$, $\mathcal{W}'$, $\mathcal{X}$ and $\mathcal{U}$ be models.

1. If $\mathcal{W}$ dominates $\mathcal{X}$, then $\mathcal{W} \dashrightarrow \mathcal{X}$.
2. If $\mathcal{W} \dashrightarrow \mathcal{X}$ and $\mathcal{W}_0 \sqsubseteq \mathcal{W}$, then $\mathcal{W}_0 \dashrightarrow \mathcal{X}$. If $\mathcal{W} \dashrightarrow \mathcal{X}$ and $\mathcal{X}_0 \sqsubseteq \mathcal{X}$, then $\mathcal{W} \dashrightarrow \mathcal{X}_0$.
3. If $\mathcal{W}'$ dominates $\mathcal{W}$ and $\mathcal{W} \dashrightarrow \mathcal{X}$, then $\mathcal{W}' \dashrightarrow \mathcal{X}$.
4. If $\mathcal{U} \sqsubseteq \mathcal{X}$, then $\mathcal{U} \dashrightarrow \mathcal{X}$ and $\mathcal{X} \dashrightarrow \mathcal{U}$.
5. If $\mathcal{W} \dashrightarrow \mathcal{X}$ and $\mathcal{X} \dashrightarrow \mathcal{W}$, then $\mathcal{W} \cup \mathcal{X}$ is a model, $\operatorname{ZR}_{\mathcal{W} \cup \mathcal{X}} = \operatorname{ZR}_{\mathcal{W}} \cup \operatorname{ZR}_{\mathcal{X}}$, $\mathcal{W} \sqsubseteq \mathcal{W} \cup \mathcal{X}$ and $\mathcal{X} \sqsubseteq \mathcal{W} \cup \mathcal{X}$.

Lean: these are in `Singularity/Valuation/T8NagataQdom.lean` (pull request #857). Part 1 is `Singularity.T8Nagata.quasiDominates_of_modelDominates`, part 2 is `QuasiDominates.of_hasLocalRingsIn` and `QuasiDominates.mono_right`, part 3 is `QuasiDominates.of_modelDominates_left`, and part 4 is `quasiDominates_of_hasLocalRingsIn`. Part 5 is Lemma 2.7 of Vojta:

```lean
theorem isModel_union_of_quasiDominates (hW : IsModel k W) (hX : IsModel k X)
    (h₁ : QuasiDominates W X) (h₂ : QuasiDominates X W) : IsModel k (W ∪ X)
```

Status: proved here. Parts 2 and 3 are Lemma 2.2 (b) and (d) of Vojta, and part 5 is his Lemma 2.7.

*Proof.* Part 1. Let $\nu \in \operatorname{ZR}_{\mathcal{W}}$. Lemma 12.15.2, part 4, gives $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{W},\nu}$.

Part 2. For $\nu \in \operatorname{ZR}_{\mathcal{W}_0}$ we have $\nu \in \operatorname{ZR}_{\mathcal{W}}$ and $\mathcal{O}_{\mathcal{W}_0,\nu} = \mathcal{O}_{\mathcal{W},\nu}$. The second claim is the same argument on the other side.

Part 3. Let $\nu \in \operatorname{ZR}_{\mathcal{W}'} \cap \operatorname{ZR}_{\mathcal{X}}$. By Lemma 12.15.2, part 4, $\nu \in \operatorname{ZR}_{\mathcal{W}}$ and $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{W},\nu} \subseteq \mathcal{O}_{\mathcal{W}',\nu}$.

Part 4. On $\operatorname{ZR}_{\mathcal{U}} = \operatorname{ZR}_{\mathcal{U}} \cap \operatorname{ZR}_{\mathcal{X}}$ the two local rings are equal.

Part 5. The set $\mathcal{W} \cup \mathcal{X}$ is finite and nonempty, and its members are charts. We check the separation condition for $C, C' \in \mathcal{W} \cup \mathcal{X}$ with $C, C' \subseteq \mathcal{O}_\nu$. If both lie in $\mathcal{W}$, or both in $\mathcal{X}$, this is the separation condition of $\mathcal{W}$ or of $\mathcal{X}$. Let $C \in \mathcal{W}$ and $C' \in \mathcal{X}$. Then $\nu \in \operatorname{ZR}_{\mathcal{W}} \cap \operatorname{ZR}_{\mathcal{X}}$, and the two quasi-dominations give $C_\nu = C'_\nu$. So $C \subseteq C'_\nu$ and $C' \subseteq C_\nu$. The claim on $\operatorname{ZR}$ is clear. For $\nu \in \operatorname{ZR}_{\mathcal{W}}$ the local ring of $\mathcal{W} \cup \mathcal{X}$ at $\nu$ is $C_\nu$ for any of its charts $C \subseteq \mathcal{O}_\nu$, so we may take $C \in \mathcal{W}$. So $\mathcal{W} \sqsubseteq \mathcal{W} \cup \mathcal{X}$, and in the same way $\mathcal{X} \sqsubseteq \mathcal{W} \cup \mathcal{X}$. $\square$

In scheme language, part 5 glues $W$ and $X$ along the common open set where the two maps are inverse isomorphisms. The separation condition at a valuation with a center on both pieces is the closedness of the two graphs. Vojta checks that the diagonal of the glued scheme is closed. In model language there is nothing to glue.

**Corollary 12.15.5 (the union trick).** Let $\mathcal{X}$ and $\mathcal{M}$ be models with $\mathcal{X} \sqsubseteq \mathcal{M}$, and let $\mathcal{M}$ be complete. Then $\mathcal{X} \cup \mathcal{M}$ is a complete model that contains $\mathcal{X}$, and $\mathcal{X} \sqsubseteq \mathcal{X} \cup \mathcal{M}$.

Lean: `Singularity.T8Nagata.nagata_of_hasLocalRingsIn`, in `Singularity/Valuation/T8NagataQdom.lean` (pull request #857):

```lean
theorem nagata_of_hasLocalRingsIn (hX : IsModel k X) (hM : IsModel k M) (hXM : HasLocalRingsIn X M)
    (hMc : ∀ V, (∀ c : k, algebraMap k K c ∈ V) → HasCenterOn V M) :
    ∃ X', X ⊆ X' ∧ IsModel k X' ∧ ∀ V, (∀ c : k, algebraMap k K c ∈ V) → HasCenterOn V X'
```

Status: proved here.

*Proof.* Lemma 12.15.4, part 4, gives $\mathcal{X} \dashrightarrow \mathcal{M}$ and $\mathcal{M} \dashrightarrow \mathcal{X}$. Part 5 of the lemma gives the rest. The union is complete because $\operatorname{ZR}_{\mathcal{M}}$ is the set of all valuations. $\square$

The corollary means that we may work up to local rings. The theorem of Nagata asks for a complete model that contains the charts of $\mathcal{X}$. It is enough to find a complete model $\mathcal{M}$ with $\mathcal{X} \sqsubseteq \mathcal{M}$. All the constructions below change the charts, and only the last step needs the charts of $\mathcal{X}$ themselves.

**Lemma 12.15.6 (the join).** Let $\mathcal{V}$ and $\mathcal{W}$ be models, and let $J(\mathcal{V}, \mathcal{W}) = \{VW : V \in \mathcal{V}, W \in \mathcal{W}\}$.

1. $J(\mathcal{V}, \mathcal{W})$ is a model, $\operatorname{ZR}_{J(\mathcal{V}, \mathcal{W})} = \operatorname{ZR}_{\mathcal{V}} \cap \operatorname{ZR}_{\mathcal{W}}$, and $J(\mathcal{V}, \mathcal{W})$ dominates $\mathcal{V}$ and $\mathcal{W}$.
2. For $\nu \in \operatorname{ZR}_{\mathcal{V}} \cap \operatorname{ZR}_{\mathcal{W}}$ the local ring of $J(\mathcal{V}, \mathcal{W})$ at $\nu$ is $(\mathcal{O}_{\mathcal{V},\nu} \mathcal{O}_{\mathcal{W},\nu})_\nu$.
3. If $\mathcal{V} \dashrightarrow \mathcal{W}$, then $J(\mathcal{V}, \mathcal{W}) \sqsubseteq \mathcal{V}$.

Lean: part 1 is `Singularity.T8Join.isModel_join`, `Singularity.T8Join.hasCenterOn_join_iff`, `Singularity.T8Join.modelDominates_join_left` and `Singularity.T8Join.modelDominates_join_right` (Proposition 12.2.19). Parts 2 and 3 are in file L1 or L4 of the plan, and their Lean proof is in progress.

Status: proved here. Part 1 is Proposition 12.2.19, parts 1 and 4, in model language.

*Proof.* Part 1. Each $VW$ is a chart. Let $VW, V'W' \subseteq \mathcal{O}_\nu$. Then $V, V' \in \mathcal{V}$ and $W, W' \in \mathcal{W}$ lie in $\mathcal{O}_\nu$, so $V_\nu = V'_\nu$ and $W_\nu = W'_\nu$. So $VW \subseteq V_\nu W_\nu = V'_\nu W'_\nu \subseteq (V'W')_\nu$, by fact 1 of the conventions. This is the separation condition. A valuation contains $VW$ if and only if it contains $V$ and $W$, which gives the claim on $\operatorname{ZR}$. If $VW \subseteq \mathcal{O}_\nu$, then $V \subseteq VW \subseteq (VW)_\nu$, so $J(\mathcal{V}, \mathcal{W})$ dominates $\mathcal{V}$, and in the same way $\mathcal{W}$.

Part 2. Let $V, W \subseteq \mathcal{O}_\nu$. Fact 3 of the conventions, applied twice, gives $(VW)_\nu = (V_\nu W)_\nu = (V_\nu W_\nu)_\nu$.

Part 3. Let $\nu \in \operatorname{ZR}_{J(\mathcal{V}, \mathcal{W})}$. Then $\mathcal{O}_{\mathcal{W},\nu} \subseteq \mathcal{O}_{\mathcal{V},\nu}$, so part 2 gives the local ring $(\mathcal{O}_{\mathcal{V},\nu})_\nu = \mathcal{O}_{\mathcal{V},\nu}$. $\square$

For a finite list of models we put $J(\mathcal{Y}_1, \dots, \mathcal{Y}_n) = J(J(\mathcal{Y}_1, \dots, \mathcal{Y}_{n-1}), \mathcal{Y}_n)$. By part 1 and Lemma 12.15.2, part 4, it is a model that dominates each $\mathcal{Y}_i$, and its set $\operatorname{ZR}$ is the intersection of the sets $\operatorname{ZR}_{\mathcal{Y}_i}$. If each $\mathcal{Y}_i$ is complete, then so is the join.
