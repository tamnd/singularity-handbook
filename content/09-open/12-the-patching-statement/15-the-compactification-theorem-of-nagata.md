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

### Ideal sheaves and blowups

A coherent ideal sheaf on a variety is given on each affine chart by finitely many generators, and the generators on two charts generate the same ideal of each local ring of the overlap. In model language we keep only this.

**Definition 12.15.7 (ideal sheaves).** Let $\mathcal{X}$ be a model. For a subring $R \subseteq K$ and a set $F \subseteq K$ we write $FR$ for the $R$-submodule of $K$ that $F$ generates.

1. An *ideal sheaf* $I$ on $\mathcal{X}$ assigns to each $C \in \mathcal{X}$ a finite set $I(C) \subseteq K$ with a nonzero element, such that $I(C) \subseteq I(C')\,\mathcal{O}_{\mathcal{X},\nu}$ for each $\nu$ and each $C, C' \in \mathcal{X}$ with $C, C' \subseteq \mathcal{O}_\nu$. For $\nu \in \operatorname{ZR}_{\mathcal{X}}$ the *stalk* is $I_\nu = I(C)\,\mathcal{O}_{\mathcal{X},\nu}$, for any $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. The ideal sheaf is *integral* if $I(C) \subseteq C$ for each $C$.
2. The *zero locus* of $I$ is the set $Z(I)$ of the $\nu \in \operatorname{ZR}_{\mathcal{X}}$ with $I_\nu \subseteq \mathfrak{m}_\nu$. Equivalently, $I(C) \subseteq \mathfrak{m}_\nu$ for some, or each, $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$.
3. $I$ is *principal at* $\nu \in \operatorname{ZR}_{\mathcal{X}}$ if there are $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$ and $g \in I(C)$ with $I(C) \subseteq g\,\mathcal{O}_{\mathcal{X},\nu}$.
4. Let $\mathcal{U} \sqsubseteq \mathcal{X}$. The ideal sheaf $I$ is $\mathcal{U}$-*admissible* if it is integral and principal at each $\nu \in \operatorname{ZR}_{\mathcal{U}}$.
5. The *sum* of ideal sheaves $I_1, \dots, I_n$ is $(I_1 + \dots + I_n)(C) = I_1(C) \cup \dots \cup I_n(C)$. The *product* of $I$ and $J$ is $(IJ)(C) = \{ab : a \in I(C), b \in J(C)\}$.

Lean: file L2 of the plan, `Singularity/Valuation/T8NagataBlowup.lean`, for parts 1 to 3, and file L3, `Singularity/Valuation/T8NagataIdealOps.lean`, for parts 4 and 5. See the Status subsection for the state of the Lean proof.

The stalk does not depend on $C$, by the condition in part 1. The condition in part 2 does not depend on $C$ either, because $\mathfrak{m}_\nu$ is an $\mathcal{O}_{\mathcal{X},\nu}$-module. Part 3 does not depend on $C$, and it says that $I_\nu$ is a principal module. Indeed, let $I(C) \subseteq gR$ with $R = \mathcal{O}_{\mathcal{X},\nu}$ and $g \in I(C)$. Then $g \ne 0$, because $I(C)$ has a nonzero element. Let $C' \in \mathcal{X}$ with $C' \subseteq \mathcal{O}_\nu$. Then $I(C')R = gR$, so $g = \sum_j r_j h_j$ with $r_j \in R$ and $h_j \in I(C')$. Each $h_j/g$ lies in $R$, and $1 = \sum_j r_j (h_j/g)$. The ring $R$ is local, so some $h_j/g$ is a unit of $R$. Then $I(C') \subseteq gR = h_jR$. This is the argument of Lemma 12.14.8. If $I$ is integral and $\nu \notin Z(I)$, then $I_\nu = R$, and $I$ is principal at $\nu$.

The stalk of a sum is the sum of the stalks, and the stalk of a product is the product of the stalks. So a sum and a product of ideal sheaves are ideal sheaves, and they are integral if the summands or the factors are. A product of two $\mathcal{U}$-admissible ideal sheaves is $\mathcal{U}$-admissible, because $(gR)(hR) = ghR$. We also have $Z(I_1 + \dots + I_n) = Z(I_1) \cap \dots \cap Z(I_n)$.

**Definition 12.15.8 (blowups and towers).** Let $I$ be an ideal sheaf on a model $\mathcal{X}$. For $C \in \mathcal{X}$ and $g \in I(C)$ with $g \ne 0$ we write $C[I(C)/g]$ for the ring generated by $C$ and the quotients $h/g$ with $h \in I(C)$. The *blowup* of $\mathcal{X}$ along $I$ is the set of charts

$$\operatorname{Bl}_I \mathcal{X} = \{C[I(C)/g] : C \in \mathcal{X},\ g \in I(C),\ g \ne 0\}.$$

Let $\mathcal{U} \sqsubseteq \mathcal{X}$. A $\mathcal{U}$-*admissible tower* over $\mathcal{X}$ is a model $\mathcal{X}_r$ with a chain $\mathcal{X} = \mathcal{X}_0, \mathcal{X}_1, \dots, \mathcal{X}_r$ such that $\mathcal{X}_{i+1} = \operatorname{Bl}_{I_i} \mathcal{X}_i$ for a $\mathcal{U}$-admissible ideal sheaf $I_i$ on $\mathcal{X}_i$. Here $\mathcal{U} \sqsubseteq \mathcal{X}_i$ for each $i$, by Proposition 12.15.9, part 5, and induction.

Lean: file L2 of the plan, `Singularity/Valuation/T8NagataBlowup.lean`, for the blowup, and file L3, `Singularity/Valuation/T8NagataIdealOps.lean`, for the towers.

The chart $C[I(C)/g]$ is the affine chart $g \ne 0$ of the blowup of $\operatorname{Spec} C$ along the ideal $I(C)C$. Vojta composes blowups into one blowup [Vojta, Proposition 1.5]. With towers we do not need this.

**Proposition 12.15.9 (blowups).** Let $I$ be an ideal sheaf on a model $\mathcal{X}$, and put $\mathcal{X}' = \operatorname{Bl}_I \mathcal{X}$.

1. Let $C \in \mathcal{X}$ and $g \in I(C)$ with $g \ne 0$. Then $C[I(C)/g] \subseteq \mathcal{O}_\nu$ if and only if $C \subseteq \mathcal{O}_\nu$ and $\nu(g) \le \nu(h)$ for each $h \in I(C)$.
2. $\mathcal{X}'$ is a model, $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{X}'$ dominates $\mathcal{X}$.
3. Let $\nu \in \operatorname{ZR}_{\mathcal{X}}$, let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$, and let $g \in I(C)$ have the least value $\nu(g)$ in $I(C)$. Then $\mathcal{O}_{\mathcal{X}',\nu} = (\mathcal{O}_{\mathcal{X},\nu}[I(C)/g])_\nu$.
4. If $I$ is principal at $\nu$, then $\mathcal{O}_{\mathcal{X}',\nu} = \mathcal{O}_{\mathcal{X},\nu}$.
5. Let $\mathcal{U} \sqsubseteq \mathcal{X}$. If $I$ is principal at each $\nu \in \operatorname{ZR}_{\mathcal{U}}$, then $\mathcal{U} \sqsubseteq \mathcal{X}'$.
6. Let $\mathcal{U} \sqsubseteq \mathcal{X}$ and let $\mathcal{X}'$ be a $\mathcal{U}$-admissible tower over $\mathcal{X}$. Then $\mathcal{X}'$ is a model, $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}}$, $\mathcal{X}'$ dominates $\mathcal{X}$, and $\mathcal{U} \sqsubseteq \mathcal{X}'$. A $\mathcal{U}$-admissible tower over $\mathcal{X}'$ is a $\mathcal{U}$-admissible tower over $\mathcal{X}$. If $\mathcal{X}$ is complete, then $\mathcal{X}'$ is complete.

Lean: file L2 of the plan, `Singularity/Valuation/T8NagataBlowup.lean`, for parts 1 to 5, and file L3, `Singularity/Valuation/T8NagataIdealOps.lean`, for part 6.

Status: proved here.

*Proof.* Part 1. The ring $C[I(C)/g]$ lies in $\mathcal{O}_\nu$ if and only if $C \subseteq \mathcal{O}_\nu$ and $h/g \in \mathcal{O}_\nu$ for each $h \in I(C)$.

Part 2. Each $C[I(C)/g]$ is finitely generated over $k$, and it contains $C$, so it is a chart. The set $\mathcal{X}'$ is finite and nonempty. We check the separation condition. Let $E = C[I(C)/g]$ and $E' = C'[I(C')/g']$ lie in $\mathcal{O}_\nu$. Then $C, C' \subseteq \mathcal{O}_\nu$, and by part 1, $g$ and $g'$ have the least values in $I(C)$ and in $I(C')$. Put $R = C_\nu = C'_\nu$. Since $g \in I(C')R$, we can write $g = \sum_j r_j h_j$ with $r_j \in R$ and $h_j \in I(C')$, so $\nu(g) \ge \min_j \nu(h_j) \ge \nu(g')$. By symmetry $\nu(g) = \nu(g')$. Now $R = C'_\nu \subseteq E'_\nu$ by fact 1 of the conventions. The element $g/g' = \sum_j r_j (h_j/g')$ lies in $E'_\nu$, and its value is 0, so it is a unit of $E'_\nu$. Let $h \in I(C)$. Then $h \in I(C')R$, so $h/g' \in E'_\nu$ in the same way, and $h/g = (h/g')(g'/g) \in E'_\nu$. Also $C \subseteq R \subseteq E'_\nu$. So $E \subseteq E'_\nu$.

A valuation that contains a chart of $\mathcal{X}'$ contains a chart of $\mathcal{X}$. Conversely, let $C \in \mathcal{X}$ lie in $\mathcal{O}_\nu$. The set $I(C)$ is finite and has a nonzero element, so some $g \in I(C)$ with $g \ne 0$ has the least value. By part 1, $C[I(C)/g] \subseteq \mathcal{O}_\nu$. So $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}}$. If $E = C[I(C)/g] \subseteq \mathcal{O}_\nu$, then the chart $C$ of $\mathcal{X}$ lies in $E \subseteq E_\nu$. So $\mathcal{X}'$ dominates $\mathcal{X}$.

Part 3. Put $E = C[I(C)/g]$ and $R = C_\nu$. By part 1, $E \subseteq \mathcal{O}_\nu$. Then $E \subseteq R[I(C)/g] \subseteq E_\nu$, because $R \subseteq E_\nu$. Fact 2 of the conventions gives $(R[I(C)/g])_\nu = E_\nu = \mathcal{O}_{\mathcal{X}',\nu}$.

Part 4. Let $I(C) \subseteq gR$ with $g \in I(C)$ and $R = \mathcal{O}_{\mathcal{X},\nu}$. Then $\nu(g) \le \nu(h)$ for each $h \in I(C)$, and $R[I(C)/g] = R$. Part 3 gives $\mathcal{O}_{\mathcal{X}',\nu} = R_\nu = R$.

Part 5. By part 2, $\operatorname{ZR}_{\mathcal{U}} \subseteq \operatorname{ZR}_{\mathcal{X}} = \operatorname{ZR}_{\mathcal{X}'}$. By part 4, $\mathcal{O}_{\mathcal{X}',\nu} = \mathcal{O}_{\mathcal{X},\nu} = \mathcal{O}_{\mathcal{U},\nu}$ for $\nu \in \operatorname{ZR}_{\mathcal{U}}$.

Part 6. This follows from parts 2 and 5 by induction on the length of the tower, with Lemma 12.15.2, part 4, for the domination. A tower over a tower is the concatenation of the two chains. $\square$

Part 4 is the reason for the admissible towers. A blowup along an ideal sheaf that is principal on $\mathcal{U}$ does not change the local rings at the valuations with a center on $\mathcal{U}$. In scheme language, it is an isomorphism over the open set $X_{\mathcal{U}}$. With Lemma 12.15.4, part 3, a tower over a model that quasi-dominates $\mathcal{Y}$ also quasi-dominates $\mathcal{Y}$.

**Lemma 12.15.10 (products and sums).** Let $\mathcal{X}$ be a model.

1. Let $I$ and $J$ be ideal sheaves on $\mathcal{X}$. Then $\operatorname{Bl}_{IJ} \mathcal{X}$ dominates $\operatorname{Bl}_I \mathcal{X}$.
2. Let $I_1, \dots, I_n$ be ideal sheaves on $\mathcal{X}$, let $\Sigma = I_1 + \dots + I_n$, and let $\mathcal{X}' = \operatorname{Bl}_\Sigma \mathcal{X}$. Then for each $\nu \in \operatorname{ZR}_{\mathcal{X}}$ there is an index $i$ with $\nu \notin \operatorname{cl}_{\mathcal{X}'}(Z(I_i) \setminus Z(\Sigma))$. So $\bigcap_{i=1}^n \operatorname{cl}_{\mathcal{X}'}(Z(I_i) \setminus Z(\Sigma)) = \emptyset$.

Lean: file L3 of the plan, `Singularity/Valuation/T8NagataIdealOps.lean`.

Status: proved here. Part 1 is Lemma 1.4 of Vojta, and part 2 is his Lemma 1.1 [Har, Chapter II, Exercise 7.12].

*Proof.* Part 1. Let $E = C[(IJ)(C)/(ab)]$ be a chart of $\operatorname{Bl}_{IJ} \mathcal{X}$, with $a \in I(C)$ and $b \in J(C)$, and let $E \subseteq \mathcal{O}_\nu$. By Proposition 12.15.9, part 1, $ab$ has the least value in $(IJ)(C)$. Then $a$ has the least value in $I(C)$: if $\nu(a') < \nu(a)$ for some $a' \in I(C)$, then $\nu(a'b) < \nu(ab)$. For $a' \in I(C)$ we have $a'/a = a'b/(ab) \in E$. So the chart $C[I(C)/a]$ of $\operatorname{Bl}_I \mathcal{X}$ lies in $E \subseteq E_\nu$.

Part 2. Let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Choose $g$ with the least value in the finite set $\Sigma(C) = I_1(C) \cup \dots \cup I_n(C)$ among its nonzero elements, and let $i$ be an index with $g \in I_i(C)$. Put $E = C[\Sigma(C)/g]$. Then $E \subseteq \mathcal{O}_\nu$ by Proposition 12.15.9, part 1. Assume that $\nu$ specializes some $\mu \in Z(I_i) \setminus Z(\Sigma)$ on $\mathcal{X}'$. By Lemma 12.15.2, part 1, $E \subseteq \mathcal{O}_\mu$, so $C \subseteq \mathcal{O}_\mu$. Since $\mu \notin Z(\Sigma)$, some $h \in \Sigma(C)$ has $\mu(h) \le 0$. Since $h/g \in E \subseteq \mathcal{O}_\mu$, we get $\mu(g) \le \mu(h) \le 0$. But $\mu \in Z(I_i)$ and $g \in I_i(C)$, so $\mu(g) > 0$. This is a contradiction. $\square$

In scheme language, part 2 says that after the blowup along the sum, the strict transforms of the zero loci have no common point. The strict transform of $V(I_i)$ is the closure of $V(I_i) \setminus V(\Sigma)$. The proof is the usual one: on the chart where $g \in I_i$ divides all generators of the sum, the strict transform of $V(I_i)$ is empty.

### A single chart, and why the closure is not enough

**Lemma 12.15.11 (the projective closure).** Let $T \subseteq K$ be a finite set with $1 \in T$, such that $k[T]$ is a chart. Put

$$\mathcal{P}(T) = \{k[T/t] : t \in T,\ t \ne 0\}, \qquad k[T/t] = k[s/t : s \in T].$$

Then $\mathcal{P}(T)$ is a complete model, and $k[T] = k[T/1]$ is one of its charts.

Lean: file L9 or L10 of the plan, `Singularity/Valuation/T8NagataDeligne.lean` or `T8NagataGlue.lean`. The Lean proof is in progress.

Status: proved here.

*Proof.* Let $t \in T$ with $t \ne 0$. The ring $k[T/t]$ is finitely generated over $k$. It contains $1/t$ and $s/t$ for $s \in T$, so its fraction field contains $s = (s/t)/(1/t)$, and it contains $k(T) = \operatorname{Frac} k[T] = K$. So $k[T/t]$ is a chart. Let $\nu$ be a valuation, and choose $t \in T$, $t \ne 0$, with the least value $\nu(t)$. Then $k[T/t] \subseteq \mathcal{O}_\nu$. So $\mathcal{P}(T)$ is complete. Let $k[T/t]$ and $k[T/t']$ lie in $\mathcal{O}_\nu$. Then $\nu(t) \le \nu(t')$ and $\nu(t') \le \nu(t)$, so $t/t'$ is an element of $k[T/t']$ of value 0, hence a unit of $k[T/t']_\nu$. So $s/t = (s/t')(t'/t) \in k[T/t']_\nu$ for each $s \in T$, and $k[T/t] \subseteq k[T/t']_\nu$. $\square$

If $T = \{1, t_1, \dots, t_r\}$, then $\mathcal{P}(T)$ is the Zariski model of the closure of the image of $\operatorname{Spec} k[T]$ under the map $(1 : t_1 : \dots : t_r)$ to $\mathbb{P}^r_k$. It is the blowup of the one-chart model $\{k[T]\}$ along the constant ideal sheaf $T$, which is principal there because $1 \in T$. For a chart $A$ of $\mathcal{X}$ with generators $a_1, \dots, a_r$, the model $\mathcal{P}(\{1, a_1, \dots, a_r\})$ is a complete model with $\{A\} \sqsubseteq \mathcal{P}$. The next example shows that it need not fit with the other charts of $\mathcal{X}$.

**Example 12.15.12 (the affine plane minus a point).** Let $K = k(x, y)$, and let $\mathcal{X} = \{A_1, A_2\}$ with $A_1 = k[x, y, 1/x]$ and $A_2 = k[x, y, 1/y]$. A valuation contains $A_1$ if and only if $\nu(x) = 0 \le \nu(y)$, and it contains $A_2$ if and only if $\nu(y) = 0 \le \nu(x)$. If it contains both, then $x$ and $y$ are units of its ring, and $A_1 \subseteq (A_2)_\nu$ and $A_2 \subseteq (A_1)_\nu$. So $\mathcal{X}$ is a model. It is the Zariski model of $\mathbb{A}^2_k \setminus \{0\}$, and it is not complete: the valuation $\nu_0$ with $\nu_0(x) = \nu_0(y) = 1$, whose value on a polynomial is the least degree of its terms, has no center on $\mathcal{X}$.

*The naive closure.* Take the generators $x, y, 1/x$ of $A_1$ and $T_1 = \{1, x, y, 1/x\}$. The projective closure $\mathcal{P}(T_1)$ has the four charts

$$k[T_1/1] = A_1, \quad k[T_1/x] = k[1/x, y/x], \quad k[T_1/y] = k[1/y, x/y, 1/(xy)], \quad k[T_1/(1/x)] = k[x, xy].$$

In homogeneous coordinates $(X_0 : X_1 : X_2 : X_3) = (1 : x : y : 1/x)$ it is the quadric cone $X_0^2 = X_1 X_3$ in $\mathbb{P}^3_k$. It is a complete model that contains $A_1$. Now let $\nu = \operatorname{ord}_x$, the valuation of the line $x = 0$, with $\nu(x) = 1$ and $\nu(y) = 0$. It has a center on $\mathcal{X}$, with local ring $(A_2)_\nu = k[x, y]_{(x)}$, which contains $y$. On $\mathcal{P}(T_1)$ the least of the values $0, 1, 0, -1$ of $1, x, y, 1/x$ is the value of $1/x$. So the center of $\nu$ lies on the chart $k[x, w]$ with $w = xy$. Here $\nu(x) = \nu(w) = 1$, so $P_\nu(k[x, w]) = (x, w)$, and the local ring is $k[x, w]_{(x, w)}$, the local ring of a smooth point of a surface. It does not contain $y = w/x$. So $\mathcal{O}_{\mathcal{X},\nu} \not\subseteq \mathcal{O}_{\mathcal{P}(T_1),\nu}$: the model $\mathcal{P}(T_1)$ does not quasi-dominate $\mathcal{X}$, and $\mathcal{X} \cup \mathcal{P}(T_1)$ fails the separation condition for the charts $A_2$ and $k[x, xy]$. Geometrically, the map $(1 : x : y : 1/x)$ sends a point $(x, y)$ with $x \ne 0$ to $(x : x^2 : xy : 1)$, and as $x \to 0$ with $y$ fixed this tends to $(0 : 0 : 0 : 1)$. The closure of $\operatorname{Spec} A_1$ contracts the whole line $x = 0$ of $\mathcal{X}$ to one point. So the closure of one chart does not contain the other chart as an open set, and no gluing of $\mathcal{P}(T_1)$ with $\mathcal{X}$ can be separated.

*The blowup.* Blow up the point $(0 : 0 : 0 : 1)$, the origin of the chart $k[x, w]$. Let $I(k[x, w]) = \{x, w\}$, and let $I(C) = \{1\}$ for the other three charts $C$. This is an ideal sheaf. Indeed, if $\nu$ contains $k[x, w]$ and a second chart, then $\nu(1/x) \ge 0$ or $\nu(1/(xy)) \ge 0$, so $\nu(x) \le 0$ or $\nu(w) \le 0$. Then $x$ or $w$ is a unit of the local ring, and $\{x, w\}$ and $\{1\}$ generate the same ideal. The ideal sheaf is integral, and it is $\{A_1\}$-admissible: if $\nu$ contains $A_1$, then $\nu(x) = 0$, so $I$ is principal at $\nu$. The blowup $\mathcal{Y}' = \operatorname{Bl}_I \mathcal{P}(T_1)$ keeps the three charts with $I(C) = \{1\}$ and replaces $k[x, w]$ by $k[x, w][w/x] = k[x, y]$ and $k[x, w][x/w] = k[xy, 1/y]$. So

$$\mathcal{Y}' = \{A_1,\ k[1/x, y/x],\ k[1/y, x/y, 1/(xy)],\ k[x, y],\ k[xy, 1/y]\}.$$

It is complete by Proposition 12.15.9, part 6, and $\{A_1\} \sqsubseteq \mathcal{Y}'$. It quasi-dominates $\mathcal{X}$. Let $\nu \in \operatorname{ZR}_{\mathcal{X}}$. If $\nu(x) = 0$, then $\nu$ contains $A_1$, and both local rings are $(A_1)_\nu$. If $\nu(x) > 0$, then $\nu(y) = 0$, so $\nu$ contains $k[x, y]$, and $y$ is a unit of $k[x, y]_\nu$. Then $(A_2)_\nu = k[x, y]_\nu$. So the two models have the same local ring at each common valuation, and $\mathcal{X} \cup \mathcal{Y}'$ is a complete model that contains $\mathcal{X}$ (Lemma 12.15.4, part 5). The blowup has the exceptional curve $x = 0$ on the chart $k[x, y]$: it puts back the line that the closure contracted.

The example shows the two points of the general proof. The closure of one chart is complete but does not fit. A blowup away from the chart, along an ideal sheaf that is principal on the chart, makes it fit. Here we chose the blowup by hand. The theorem of Deligne (Theorem 12.15.19) finds one in general.
