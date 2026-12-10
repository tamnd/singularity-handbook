---
title: The compactification theorem of Nagata
nodes: [SG0000001J]
sources: [AM69, Mat, ZS2, Har, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The compactification theorem of Nagata

Section 12.14 uses the compactification theorem of Nagata once, in Step 3 of the proof of Proposition 12.14.11. The theorem is known mathematics. Box E9n of the Lean plan tamnd/singularity-lean#686 proves it in Lean as `Singularity.T8Nagata.nagataCompactification`, with no hypothesis (tamnd/singularity-lean#938). So the Lean proof of the bridge S5b no longer has the theorem as a named hypothesis: the file `Singularity/Valuation/T8BridgeNagataFree.lean` gives the Lean theorems of Section 12.14 without it. This section gives the proof that the Lean work formalizes. The statement is Theorem 12.15.28: each Zariski model of a function field is a subset of a complete Zariski model.

The theorem has several proofs. Nagata proved it in 1962 and 1963. Deligne gave a proof with blowups, and Conrad wrote it out. Lütkebohmert gave a proof in rigid geometry. Vojta gave a short proof of the general relative form for Noetherian schemes, in P. Vojta, Nagata's embedding theorem, arXiv:0706.1907 (2007). We follow the proof of Vojta. We rewrite each step in the language of Zariski models, because the Lean work uses this language (Definition 12.2.14).

The model language makes the proof shorter. A Zariski model is a finite set of finitely generated subalgebras of the function field $K$. An open subscheme is a smaller Zariski model with the same local rings. Separatedness is the separation condition of Definition 12.2.14, so we never glue schemes and never check that a glued scheme is separated. Properness over $k$ is completeness, so the valuative criterion is the definition. A blowup is a finite set of charts $C[I/g]$. So the proof needs no coherent sheaf, no Proj construction and no extension theorem for coherent sheaves. It needs commutative algebra and the theorem of Chevalley on the existence of valuations.

### The idea of the proof

Let $\mathcal{X} = \{A_1, \dots, A_n\}$ be a Zariski model. A single chart is easy to compactify. If $A = k[a_1, \dots, a_r]$, then the closure of $\operatorname{Spec} A$ in $\mathbb{P}^r_k$ under $(1 : a_1 : \dots : a_r)$ is a complete model that contains $A$ as a chart. In model language this is the projective closure $\mathcal{P}(T)$ of the set $T = \{1, a_1, \dots, a_r\}$ (Lemma 12.15.11). The difficulty is to put the charts together. The model $\mathcal{P}(T)$ and the model $\mathcal{X}$ need not glue: their union need not satisfy the separation condition. Example 12.15.12 shows this for the affine plane minus a point. The closure of one chart contracts a curve of $\mathcal{X}$ to a point.

The proof has four steps.

1. A blowup of $\mathcal{P}(T)$ away from $A$ makes the identity of $K$ a quasi-domination $\mathcal{P}(T)' \dashrightarrow \mathcal{X}$ (Definition 12.15.3). This is the theorem of Deligne (Theorem 12.15.19). Its proof uses two tools: a blowup that separates closed sets (Lemma 12.15.18), and the pole lemma (Lemma 12.15.16). For each chart $A_i$ this gives a complete model $\mathcal{Y}_i$ that contains $A_i$ with its local rings and quasi-dominates $\mathcal{X}$ (Corollary 12.15.20).
2. Two models that both contain a model $\mathcal{U}$ with its local rings glue after blowups away from $\mathcal{U}$ (Proposition 12.15.22). The glued model contains the valuations with a center on either model.
3. Let $F_i$ be the set of the valuations with a center on $\mathcal{X}$ but not on $A_i$. Remove the closure of $F_i$ from $\mathcal{Y}_i$ and add $\mathcal{X}$. The result is a model $\mathcal{M}_i$ that contains $\mathcal{X}$ with its local rings (Lemma 12.15.27). If the closures of the $F_i$ have no common point, then each valuation has a center on some $\mathcal{M}_i$.
4. The closures can meet (Example 12.15.26). A further blowup of each $\mathcal{Y}_i$ separates them (Lemma 12.15.25). Then Step 2 glues the models $\mathcal{M}_i$ into a complete model that contains $\mathcal{X}$ with its local rings. A last union puts the charts of $\mathcal{X}$ in (Corollary 12.15.5).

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

Lean: part 2 is `Singularity.T8Reductions.HasLocalRingsIn`, part 3 is `Singularity.T8FundamentalRoute.CenterSpecializes`, part 4 is `Singularity.T8Nagata.IsInClosure` (file `Singularity/Valuation/T8NagataClosed.lean`), and part 5 is `Singularity.ModelDominates`.

The local ring in part 1 does not depend on $C$. If $C, C' \in \mathcal{X}$ both lie in $\mathcal{O}_\nu$, then $C \subseteq C'_\nu$ by the separation condition, so $C_\nu \subseteq C'_\nu$ by fact 2 of the conventions, and by symmetry $C_\nu = C'_\nu$. Each chart $A$ of a model $\mathcal{X}$ gives an open submodel $\{A\} \sqsubseteq \mathcal{X}$, because $\mathcal{O}_{\mathcal{X},\nu} = A_\nu$ for each $\nu$ with $A \subseteq \mathcal{O}_\nu$.

By Proposition 12.14.3 a model $\mathcal{X}$ glues to a variety $X_{\mathcal{X}}$, and the center of $\nu$ on $X_{\mathcal{X}}$ is the point with local ring $\mathcal{O}_{\mathcal{X},\nu}$. Each point is a center (Volume 3, Theorem 1.3.2). By Lemma 12.14.4, $\nu$ specializes $\mu$ on $\mathcal{X}$ if and only if the center of $\nu$ lies in the closure of the center of $\mu$. So $\operatorname{cl}_{\mathcal{X}}(P)$ is the set of the valuations whose center lies in the closure of the set of the centers of $P$. By Proposition 12.14.5, $\mathcal{U} \sqsubseteq \mathcal{X}$ means that $X_{\mathcal{U}}$ is an open subscheme of $X_{\mathcal{X}}$. We do not use these facts in the proofs. We use them only to read the statements.

**Lemma 12.15.2 (specialization).** Let $\mathcal{X}$ be a model.

1. Let $\nu, \mu \in \operatorname{ZR}_{\mathcal{X}}$ and let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Then $\nu$ specializes $\mu$ on $\mathcal{X}$ if and only if $C \subseteq \mathcal{O}_\mu$ and $P_\mu(C) \subseteq P_\nu(C)$.
2. Specialization on $\mathcal{X}$ is reflexive and transitive. For $P, Q \subseteq \operatorname{ZR}(K/k)$ we have $P \cap \operatorname{ZR}_{\mathcal{X}} \subseteq \operatorname{cl}_{\mathcal{X}}(P)$, $\operatorname{cl}_{\mathcal{X}}(\operatorname{cl}_{\mathcal{X}}(P)) = \operatorname{cl}_{\mathcal{X}}(P)$, and $\operatorname{cl}_{\mathcal{X}}(P \cup Q) = \operatorname{cl}_{\mathcal{X}}(P) \cup \operatorname{cl}_{\mathcal{X}}(Q)$.
3. Let $\mathcal{U} \sqsubseteq \mathcal{X}$. If $\nu \in \operatorname{ZR}_{\mathcal{U}}$ specializes $\mu$ on $\mathcal{X}$, then $\mu \in \operatorname{ZR}_{\mathcal{U}}$. For $\nu, \mu \in \operatorname{ZR}_{\mathcal{U}}$, $\nu$ specializes $\mu$ on $\mathcal{U}$ if and only if it does on $\mathcal{X}$. So $\operatorname{cl}_{\mathcal{U}}(P) = \operatorname{cl}_{\mathcal{X}}(P) \cap \operatorname{ZR}_{\mathcal{U}}$ for each $P \subseteq \operatorname{ZR}_{\mathcal{U}}$.
4. Let $\mathcal{X}'$ dominate $\mathcal{X}$. Then $\operatorname{ZR}_{\mathcal{X}'} \subseteq \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{X}',\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{X}'}$. If $\nu$ specializes $\mu$ on $\mathcal{X}'$, then $\nu$ specializes $\mu$ on $\mathcal{X}$. So $\operatorname{cl}_{\mathcal{X}'}(P) \subseteq \operatorname{cl}_{\mathcal{X}}(P)$ for each $P \subseteq \operatorname{ZR}_{\mathcal{X}'}$. If $\mathcal{X}''$ dominates $\mathcal{X}'$, then $\mathcal{X}''$ dominates $\mathcal{X}$.

Lean: in the namespace `Singularity.T8Nagata`. Part 1 is `centerSpecializes_iff_valuation` (file `Singularity/Valuation/T8NagataClosed.lean`). Part 2 is `centerSpecializes_self` and `CenterSpecializes.trans` (file `T8NagataPieces.lean`). Part 3 is `centerSpecializes_of_hasLocalRingsIn` and `centerSpecializes_iff_of_hasLocalRingsIn` (file `T8NagataGeneric.lean`) and `hasCenterOn_of_centerSpecializes` (file `T8NagataSeparate.lean`). Part 4 is `CenterSpecializes.of_modelDominates` (file `T8NagataPieces.lean`) and `isInClosure_of_modelDominates` (file `T8NagataClosed.lean`). The rules for closures in part 2 are not separate Lean statements. The Lean proof uses them in the form `IsInClosure`.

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

Lean: these are in `Singularity/Valuation/T8NagataQdom.lean` (pull request #857). Part 1 is `Singularity.T8Nagata.quasiDominates_of_modelDominates`, the first sentence of part 2 is `QuasiDominates.of_hasLocalRingsIn`, the second sentence of part 2 follows at once from the definition (its Lean lemma was unused and was removed in tamnd/singularity-lean#3072), part 3 is `QuasiDominates.of_modelDominates_left`, and part 4 is `quasiDominates_of_hasLocalRingsIn`. Part 5 is Lemma 2.7 of Vojta:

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

Lean: part 1 is `Singularity.T8Join.isModel_join`, `Singularity.T8Join.hasCenterOn_join_iff`, `Singularity.T8Join.modelDominates_join_left` and `Singularity.T8Join.modelDominates_join_right` (Proposition 12.2.19). Part 3 is `Singularity.T8Nagata.hasLocalRingsIn_join_of_quasiDominates`, in the file `Singularity/Valuation/T8NagataIdealOps.lean`. Its proof uses the local rings of part 2.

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

Lean: in the namespace `Singularity.T8Nagata`. Parts 1 and 3 are `IsIdealSheaf` and `spanAt` (file `Singularity/Valuation/T8NagataBlowup.lean`), and the condition of part 3 at a chart is `Singularity.T8CompactnessIdeal.IsPrincipalAtCenter`. Part 2 is `IsInZeroLocus` (file `T8NagataClosed.lean`). Part 5 is `isIdealSheaf_union` and `isIdealSheaf_mul` (file `T8NagataIdealOps.lean`). Part 4 enters the Lean proof through `IsAdmissibleBlowup` (Definition 12.15.8).

The stalk does not depend on $C$, by the condition in part 1. The condition in part 2 does not depend on $C$ either, because $\mathfrak{m}_\nu$ is an $\mathcal{O}_{\mathcal{X},\nu}$-module. Part 3 does not depend on $C$: it holds if and only if $I_\nu = gR$ for some $g \in K$, where $R = \mathcal{O}_{\mathcal{X},\nu}$. Indeed, let $I_\nu = gR$ with $g \in K$, and let $C' \in \mathcal{X}$ with $C' \subseteq \mathcal{O}_\nu$. Then $g \ne 0$, because $I(C')$ has a nonzero element. We have $g = \sum_j r_j h_j$ with $r_j \in R$ and $h_j \in I(C')$. Each $h_j$ lies in $gR$, so $h_j/g \in R$, and $1 = \sum_j r_j (h_j/g)$. The ring $R$ is local, so some $h_j/g$ is a unit of $R$. Then $I(C') \subseteq gR = h_jR$. This is the argument of Lemma 12.14.8. If $I$ is integral and $\nu \notin Z(I)$, then some element of $I(C)$ is a unit of $R$, so $I_\nu = R$, and $I$ is principal at $\nu$.

The stalk of a sum is the sum of the stalks, and the stalk of a product is the product of the stalks. So a sum and a product of ideal sheaves are ideal sheaves, and they are integral if the summands or the factors are. A product of two $\mathcal{U}$-admissible ideal sheaves is $\mathcal{U}$-admissible, because $(gR)(hR) = ghR$. We also have $Z(I_1 + \dots + I_n) = Z(I_1) \cap \dots \cap Z(I_n)$.

**Definition 12.15.8 (blowups and towers).** Let $I$ be an ideal sheaf on a model $\mathcal{X}$. For $C \in \mathcal{X}$ and $g \in I(C)$ with $g \ne 0$ we write $C[I(C)/g]$ for the ring generated by $C$ and the quotients $h/g$ with $h \in I(C)$. The *blowup* of $\mathcal{X}$ along $I$ is the set of charts

$$\operatorname{Bl}_I \mathcal{X} = \{C[I(C)/g] : C \in \mathcal{X},\ g \in I(C),\ g \ne 0\}.$$

Let $\mathcal{U} \sqsubseteq \mathcal{X}$. A $\mathcal{U}$-*admissible tower* over $\mathcal{X}$ is a model $\mathcal{X}_r$ with a chain $\mathcal{X} = \mathcal{X}_0, \mathcal{X}_1, \dots, \mathcal{X}_r$ such that $\mathcal{X}_{i+1} = \operatorname{Bl}_{I_i} \mathcal{X}_i$ for a $\mathcal{U}$-admissible ideal sheaf $I_i$ on $\mathcal{X}_i$. Here $\mathcal{U} \sqsubseteq \mathcal{X}_i$ for each $i$, by Proposition 12.15.9, part 5, and induction.

Lean: the blowup is `Singularity.T8Nagata.blowupModel` (file `Singularity/Valuation/T8NagataBlowup.lean`). A $\mathcal{U}$-admissible tower is `Singularity.T8Nagata.IsAdmissibleBlowup U X X'` (file `T8NagataIdealOps.lean`).

The chart $C[I(C)/g]$ is the affine chart $g \ne 0$ of the blowup of $\operatorname{Spec} C$ along the ideal $I(C)C$. Vojta composes blowups into one blowup (Vojta, Proposition 1.5). With towers we do not need this.

**Proposition 12.15.9 (blowups).** Let $I$ be an ideal sheaf on a model $\mathcal{X}$, and put $\mathcal{X}' = \operatorname{Bl}_I \mathcal{X}$.

1. Let $C \in \mathcal{X}$ and $g \in I(C)$ with $g \ne 0$. Then $C[I(C)/g] \subseteq \mathcal{O}_\nu$ if and only if $C \subseteq \mathcal{O}_\nu$ and $\nu(g) \le \nu(h)$ for each $h \in I(C)$.
2. $\mathcal{X}'$ is a model, $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}}$, and $\mathcal{X}'$ dominates $\mathcal{X}$.
3. Let $\nu \in \operatorname{ZR}_{\mathcal{X}}$, let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$, and let $g \in I(C)$ have the least value $\nu(g)$ in $I(C)$. Then $\mathcal{O}_{\mathcal{X}',\nu} = (\mathcal{O}_{\mathcal{X},\nu}[I(C)/g])_\nu$.
4. If $I$ is principal at $\nu$, then $\mathcal{O}_{\mathcal{X}',\nu} = \mathcal{O}_{\mathcal{X},\nu}$.
5. Let $\mathcal{U} \sqsubseteq \mathcal{X}$. If $I$ is principal at each $\nu \in \operatorname{ZR}_{\mathcal{U}}$, then $\mathcal{U} \sqsubseteq \mathcal{X}'$.
6. Let $\mathcal{U} \sqsubseteq \mathcal{X}$ and let $\mathcal{X}'$ be a $\mathcal{U}$-admissible tower over $\mathcal{X}$. Then $\mathcal{X}'$ is a model, $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}}$, $\mathcal{X}'$ dominates $\mathcal{X}$, and $\mathcal{U} \sqsubseteq \mathcal{X}'$. A $\mathcal{U}$-admissible tower over $\mathcal{X}'$ is a $\mathcal{U}$-admissible tower over $\mathcal{X}$. If $\mathcal{X}$ is complete, then $\mathcal{X}'$ is complete.

Lean: in the namespace `Singularity.T8Nagata`, file `Singularity/Valuation/T8NagataBlowup.lean`. Part 1 is `hasCenterOn_blowupModel_iff`, part 2 is `isModel_blowupModel` and `isProperBirational_blowupModel`, parts 3 and 4 are `centerLocalRing_blowupModel` and `centerLocalRing_blowupModel_eq_of_min`, and part 5 is `hasLocalRingsIn_blowupModel`. Part 6 is `IsAdmissibleBlowup.isModel`, `IsAdmissibleBlowup.isProperBirational`, `IsAdmissibleBlowup.hasLocalRingsIn` and `IsAdmissibleBlowup.trans`, in the file `T8NagataIdealOps.lean`.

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

Lean: part 1 is `Singularity.T8Nagata.modelDominates_blowupModel_mul` (file `Singularity/Valuation/T8NagataIdealOps.lean`), and part 2 is `Singularity.T8Nagata.exists_not_isInClosure_blowupModel_sup` (file `T8NagataClosed.lean`).

Status: proved here. Part 1 is Lemma 1.4 of Vojta, and part 2 is his Lemma 1.1 [Har, Chapter II, Exercise 7.12].

*Proof.* Part 1. Let $E = C[(IJ)(C)/(ab)]$ be a chart of $\operatorname{Bl}_{IJ} \mathcal{X}$, with $a \in I(C)$ and $b \in J(C)$, and let $E \subseteq \mathcal{O}_\nu$. By Proposition 12.15.9, part 1, $ab$ has the least value in $(IJ)(C)$. Then $a$ has the least value in $I(C)$: if $\nu(a') < \nu(a)$ for some $a' \in I(C)$, then $\nu(a'b) < \nu(ab)$. For $a' \in I(C)$ we have $a'/a = a'b/(ab) \in E$. So the chart $C[I(C)/a]$ of $\operatorname{Bl}_I \mathcal{X}$ lies in $E \subseteq E_\nu$.

Part 2. Let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Choose $g$ with the least value in the finite set $\Sigma(C) = I_1(C) \cup \dots \cup I_n(C)$ among its nonzero elements, and let $i$ be an index with $g \in I_i(C)$. Put $E = C[\Sigma(C)/g]$. Then $E \subseteq \mathcal{O}_\nu$ by Proposition 12.15.9, part 1. Assume that $\nu$ specializes some $\mu \in Z(I_i) \setminus Z(\Sigma)$ on $\mathcal{X}'$. By Lemma 12.15.2, part 1, $E \subseteq \mathcal{O}_\mu$, so $C \subseteq \mathcal{O}_\mu$. Since $\mu \notin Z(\Sigma)$, some $h \in \Sigma(C)$ has $\mu(h) \le 0$. Since $h/g \in E \subseteq \mathcal{O}_\mu$, we get $\mu(g) \le \mu(h) \le 0$. But $\mu \in Z(I_i)$ and $g \in I_i(C)$, so $\mu(g) > 0$. This is a contradiction. $\square$

In scheme language, part 2 says that after the blowup along the sum, the strict transforms of the zero loci have no common point. The strict transform of $V(I_i)$ is the closure of $V(I_i) \setminus V(\Sigma)$. The proof is the usual one: on the chart where $g \in I_i$ divides all generators of the sum, the strict transform of $V(I_i)$ is empty.

### A single chart, and why the closure is not enough

**Lemma 12.15.11 (the projective closure).** Let $T \subseteq K$ be a finite set with $1 \in T$, such that $k[T]$ is a chart. Put

$$\mathcal{P}(T) = \{k[T/t] : t \in T,\ t \ne 0\}, \qquad k[T/t] = k[s/t : s \in T].$$

Then $\mathcal{P}(T)$ is a complete model, and $k[T] = k[T/1]$ is one of its charts.

Lean: the model $\mathcal{P}(T)$ is `Singularity.T8Completion.projModel`, and `Singularity.T8Completion.isModel_projModel` and `Singularity.T8Completion.hasCenterOn_projModel` say that it is a complete model. The file `Singularity/Valuation/T8NagataBlowup.lean` also proves `Singularity.T8Nagata.modelDominates_blowupModel_projModel`, which is Lemma 2.3 of Vojta.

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

### Closed sets and their ideals

The proof removes closed sets and blows up along closed sets. So we need ideal sheaves whose zero loci are given closed sets, and models whose points are the complement of a zero locus. The closed sets that occur are closures of finitely many valuations.

**Lemma 12.15.13 (the ideal of a closure, and the complement).** Let $\mathcal{X}$ be a model.

1. Let $\Phi \subseteq \operatorname{ZR}_{\mathcal{X}}$ be a finite set of nontrivial valuations. For $C \in \mathcal{X}$ let $I_\Phi(C)$ be a finite set of generators of the ideal $\mathfrak{p}_\Phi(C) = \bigcap \{P_\mu(C) : \mu \in \Phi,\ C \subseteq \mathcal{O}_\mu\}$ of $C$, which is $C$ if no $\mu \in \Phi$ contains $C$. Then $I_\Phi$ is an integral ideal sheaf on $\mathcal{X}$, with stalk $I_{\Phi,\nu} = \bigcap \{\mathfrak{m}_\mu \cap \mathcal{O}_{\mathcal{X},\nu} : \mu \in \Phi,\ \nu \text{ specializes } \mu \text{ on } \mathcal{X}\}$, and $Z(I_\Phi) = \operatorname{cl}_{\mathcal{X}}(\Phi)$.
2. Let $I$ be an integral ideal sheaf on $\mathcal{X}$, and put $\mathcal{X}^\circ = \{C[1/g] : C \in \mathcal{X},\ g \in I(C),\ g \ne 0\}$. Then $\mathcal{X}^\circ$ is a model, $\mathcal{X}^\circ \sqsubseteq \mathcal{X}$, and $\operatorname{ZR}_{\mathcal{X}^\circ} = \operatorname{ZR}_{\mathcal{X}} \setminus Z(I)$. We call $\mathcal{X}^\circ$ the *complement* of $Z(I)$ in $\mathcal{X}$.

Lean: in the namespace `Singularity.T8Nagata`, file `Singularity/Valuation/T8NagataClosed.lean`. Part 1 is `exists_idealOfClosure`, and part 2 is `exists_complementModel_zeroLocus`.

Status: proved here.

*Proof.* Part 1. Each $P_\mu(C)$ in the intersection is nonzero by fact 5 of the conventions, and $C$ is a domain, so $\mathfrak{p}_\Phi(C)$ contains the nonzero product of these primes. So $I_\Phi(C)$ has a nonzero element, and $I_\Phi(C) \subseteq C$. Let $\nu$ contain $C$, put $P = P_\nu(C)$ and $R = C_\nu = C_P$. Localization commutes with finite intersections, so $\mathfrak{p}_\Phi(C) R$ is the intersection of the ideals $P_\mu(C) R$. If $P_\mu(C) \not\subseteq P$, then $P_\mu(C) R = R$. If $P_\mu(C) \subseteq P$, then $\nu$ specializes $\mu$ by Lemma 12.15.2, part 1, so $R \subseteq C_\mu \subseteq \mathcal{O}_\mu$. Then $\mathfrak{m}_\mu \cap R$ is a prime of $R = C_P$ that lies over $P_\mu(C)$, so it is $P_\mu(C)R$ [AM69, Proposition 3.11]. Conversely, if $\nu$ specializes $\mu \in \Phi$, then $C \subseteq \mathcal{O}_\mu$ and $P_\mu(C) \subseteq P$. This gives the formula for the stalk. The stalk depends only on $R = \mathcal{O}_{\mathcal{X},\nu}$ and on the set of the $\mu \in \Phi$ that $\nu$ specializes on $\mathcal{X}$. So $I_\Phi(C)R = I_\Phi(C')R$ for each $C' \in \mathcal{X}$ with $C' \subseteq \mathcal{O}_\nu$, and $I_\Phi$ is an ideal sheaf. If $\nu$ specializes some $\mu \in \Phi$, then the stalk lies in the proper ideal $\mathfrak{m}_\mu \cap R$ of the local ring $R$, hence in $\mathfrak{m}_\nu$, and $\nu \in Z(I_\Phi)$. If not, then the stalk is $R$, and $\nu \notin Z(I_\Phi)$.

Part 2. Let $C \in \mathcal{X}$ and $g \in I(C)$ with $g \ne 0$. The ring $C[1/g]$ is a chart. A valuation $\nu$ contains $C[1/g]$ if and only if $C \subseteq \mathcal{O}_\nu$ and $\nu(g) = 0$, because $g \in C$. In this case $P_\nu(C[1/g]) = P_\nu(C)C[1/g]$ and $C[1/g]_\nu = C_\nu$. So each local ring of $\mathcal{X}^\circ$ is a local ring of $\mathcal{X}$ at the same valuation. This gives the separation condition: if $C[1/g]$ and $C'[1/g']$ lie in $\mathcal{O}_\nu$, then $C[1/g] \subseteq C_\nu = C'_\nu = C'[1/g']_\nu$. The set $\mathcal{X}^\circ$ is finite and nonempty, so it is a model, and $\mathcal{X}^\circ \sqsubseteq \mathcal{X}$. Finally, $\nu$ has a center on $\mathcal{X}^\circ$ if and only if some $C \in \mathcal{X}$ lies in $\mathcal{O}_\nu$ and some $g \in I(C)$ has $\nu(g) = 0$, that is, if and only if $\nu \in \operatorname{ZR}_{\mathcal{X}} \setminus Z(I)$. $\square$

In scheme language, $I_\Phi$ is the ideal sheaf of the reduced closed subscheme whose underlying set is the closure of the centers of the valuations in $\Phi$. The model $\mathcal{X}^\circ$ is the open subscheme $X \setminus V(I)$, covered by the affine sets $D(g)$.

To use part 1, we must know that the closed sets of the proof are closures of finitely many valuations. In scheme language, each closed set has finitely many generic points, because the scheme is Noetherian. In model language we prove this with the minimal primes of an ideal of each chart.

For a chart $C$ and $b \in K$, the *ideal of denominators* is $d_C(b) = \{c \in C : cb \in C\}$. It is a nonzero ideal of $C$, because $b$ is a quotient of two elements of $C$. For a prime $P$ of $C$ we have $b \in C_P$ if and only if $d_C(b) \not\subseteq P$. For a finite set $B = \{b_1, \dots, b_r\} \subseteq K$ put $d_C(B) = d_C(b_1) \cdots d_C(b_r)$. Then $B \subseteq C_P$ if and only if $d_C(B) \not\subseteq P$, and $d_C(B) \ne 0$. If $B$ generates a $k$-algebra $D$, then $D \subseteq C_P$ if and only if $d_C(B) \not\subseteq P$.

**Lemma 12.15.14 (finitely many generic points).** Let $\mathcal{X}$ be a model, and let $Z \subseteq \operatorname{ZR}_{\mathcal{X}}$. Assume that for each $C \in \mathcal{X}$ there is a nonzero ideal $\mathfrak{a}_C$ of $C$ such that a valuation $\nu$ with $C \subseteq \mathcal{O}_\nu$ lies in $Z$ if and only if $\mathfrak{a}_C \subseteq P_\nu(C)$. Then there is a finite set $\Phi \subseteq Z$ of nontrivial valuations with $Z = \operatorname{cl}_{\mathcal{X}}(\Phi)$. So $Z = Z(I_\Phi)$ (Lemma 12.15.13).

Lean: `Singularity.T8Nagata.exists_generic_ideal`, in the file `Singularity/Valuation/T8NagataGeneric.lean`. It is the form for one chart and one ideal, which is the first step of the proof.

Status: proved here.

*Proof.* Let $C \in \mathcal{X}$. The ring $C$ is Noetherian, so the ideal $\mathfrak{a}_C$ has finitely many minimal primes $Q_1, \dots, Q_s$. Each $Q_l$ contains $\mathfrak{a}_C \ne 0$, so $Q_l \ne 0$. By the theorem of Chevalley there is a valuation $\mu_l$ with $C \subseteq \mathcal{O}_{\mu_l}$ and $P_{\mu_l}(C) = Q_l$. It is nontrivial, and it lies in $Z$, because $\mathfrak{a}_C \subseteq Q_l$. Let $\Phi$ be the set of the $\mu_l$ for all charts $C$. It is finite.

First, $Z$ is closed. Let $\nu \in \operatorname{ZR}_{\mathcal{X}}$ specialize $\mu \in Z$, and let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. By Lemma 12.15.2, part 1, $C \subseteq \mathcal{O}_\mu$ and $P_\mu(C) \subseteq P_\nu(C)$. Since $\mu \in Z$, $\mathfrak{a}_C \subseteq P_\mu(C) \subseteq P_\nu(C)$, so $\nu \in Z$. So $\operatorname{cl}_{\mathcal{X}}(\Phi) \subseteq Z$. Conversely, let $\nu \in Z$, and let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Then $\mathfrak{a}_C \subseteq P_\nu(C)$, so $P_\nu(C)$ contains a minimal prime $Q_l = P_{\mu_l}(C)$ of $\mathfrak{a}_C$. By Lemma 12.15.2, part 1, $\nu$ specializes $\mu_l$. $\square$

**Corollary 12.15.15 (three closed sets).**

1. *The bad locus of a chart.* Let $\mathcal{U}$ be a model and let $B$ be a chart such that $B \subseteq D_\nu$ for each $D \in \mathcal{U}$ and each $\nu$ with $B, D \subseteq \mathcal{O}_\nu$. Let $\beta_{\mathcal{U}}(B)$ be the set of the $\nu \in \operatorname{ZR}_{\mathcal{U}}$ with $B \not\subseteq \mathcal{O}_\nu$. Then $\beta_{\mathcal{U}}(B) = \operatorname{cl}_{\mathcal{U}}(\Phi)$ for a finite set $\Phi \subseteq \beta_{\mathcal{U}}(B)$ of nontrivial valuations. The hypothesis holds if $\mathcal{U} \sqsubseteq \mathcal{Y}$ for a model $\mathcal{Y}$ with $B \in \mathcal{Y}$.
2. *The complement of an open submodel.* Let $\mathcal{U} \sqsubseteq \mathcal{X}$. Then $\operatorname{ZR}_{\mathcal{X}} \setminus \operatorname{ZR}_{\mathcal{U}} = \operatorname{cl}_{\mathcal{X}}(\Psi)$ for a finite set $\Psi \subseteq \operatorname{ZR}_{\mathcal{X}} \setminus \operatorname{ZR}_{\mathcal{U}}$ of nontrivial valuations.
3. *The closure of a bad locus in a model that quasi-dominates.* Let $A \in \mathcal{X}$, put $F = \beta_{\mathcal{X}}(A)$, and let $\mathcal{V} \dashrightarrow \mathcal{X}$. Then $\operatorname{cl}_{\mathcal{V}}(F) \cap \operatorname{ZR}_{\mathcal{X}} = F \cap \operatorname{ZR}_{\mathcal{V}}$, and $\operatorname{cl}_{\mathcal{V}}(F) = \operatorname{cl}_{\mathcal{V}}(\Phi)$ for a finite set $\Phi \subseteq F \cap \operatorname{ZR}_{\mathcal{V}}$ of nontrivial valuations.

Lean: in the namespace `Singularity.T8Nagata`. Part 1 is `badLocus`, `not_forall_mem_iff_le_commonDenIdeal` and `exists_generic_badLocus` (file `Singularity/Valuation/T8NagataGeneric.lean`). Part 3 is `exists_generic_isInClosure_badLocus` (file `T8NagataPieces.lean`).

Status: proved here.

*Proof.* Part 1. Let $D \in \mathcal{U}$ and let $\nu$ contain $D$. If $B \subseteq \mathcal{O}_\nu$, then $B \subseteq D_\nu$ by the hypothesis. Conversely, $D_\nu \subseteq \mathcal{O}_\nu$. So $B \subseteq \mathcal{O}_\nu$ if and only if $B \subseteq D_\nu$, that is, if and only if $d_D(S) \not\subseteq P_\nu(D)$, where $S$ is a finite set of generators of $B$. Lemma 12.15.14 with $\mathfrak{a}_D = d_D(S)$ gives the claim. If $\mathcal{U} \sqsubseteq \mathcal{Y}$ and $B \in \mathcal{Y}$, and if $B, D \subseteq \mathcal{O}_\nu$, then $B \subseteq \mathcal{O}_{\mathcal{Y},\nu} = \mathcal{O}_{\mathcal{U},\nu} = D_\nu$.

Part 2. Let $C \in \mathcal{X}$ and let $\nu$ contain $C$. If $\nu \in \operatorname{ZR}_{\mathcal{U}}$, then $C_\nu = \mathcal{O}_{\mathcal{X},\nu} = \mathcal{O}_{\mathcal{U},\nu} = D_\nu$ for some $D \in \mathcal{U}$, so $D \subseteq C_\nu$. Conversely, if $D \subseteq C_\nu$ for some $D \in \mathcal{U}$, then $D \subseteq \mathcal{O}_\nu$. So $\nu \notin \operatorname{ZR}_{\mathcal{U}}$ if and only if $d_C(S_D) \subseteq P_\nu(C)$ for each $D \in \mathcal{U}$, where $S_D$ is a finite set of generators of $D$. This holds if and only if $\mathfrak{a}_C = \sum_{D \in \mathcal{U}} d_C(S_D) \subseteq P_\nu(C)$. The ideal $\mathfrak{a}_C$ is nonzero, and Lemma 12.15.14 gives the claim.

Part 3. The first claim. Let $\nu \in \operatorname{cl}_{\mathcal{V}}(F) \cap \operatorname{ZR}_{\mathcal{X}}$, so $\nu$ specializes some $\mu \in F$ on $\mathcal{V}$. Assume that $A \subseteq \mathcal{O}_\nu$. Then $A \subseteq \mathcal{O}_{\mathcal{X},\nu} \subseteq \mathcal{O}_{\mathcal{V},\nu} \subseteq \mathcal{O}_{\mathcal{V},\mu} \subseteq \mathcal{O}_\mu$, which contradicts $\mu \in F$. So $\nu \in F$. The other inclusion is clear. The second claim. Let $\mathcal{J} = J(\mathcal{V}, \mathcal{X})$ be the join. By Lemma 12.15.6, $\operatorname{ZR}_{\mathcal{J}} = \operatorname{ZR}_{\mathcal{V}} \cap \operatorname{ZR}_{\mathcal{X}}$ and $\mathcal{J} \sqsubseteq \mathcal{V}$. The chart $A$ satisfies the hypothesis of part 1 for $\mathcal{J}$. Indeed, let $VC \in \mathcal{J}$ with $V \in \mathcal{V}$ and $C \in \mathcal{X}$, and let $A, VC \subseteq \mathcal{O}_\nu$. Then $A \subseteq C_\nu \subseteq (VC)_\nu$ by the separation condition of $\mathcal{X}$. Part 1 gives a finite set $\Phi$ of nontrivial valuations with $\beta_{\mathcal{J}}(A) = \operatorname{cl}_{\mathcal{J}}(\Phi)$. Here $\beta_{\mathcal{J}}(A) = F \cap \operatorname{ZR}_{\mathcal{V}}$. By Lemma 12.15.2, part 3, $\operatorname{cl}_{\mathcal{J}}(\Phi) \subseteq \operatorname{cl}_{\mathcal{V}}(\Phi)$. So $F \cap \operatorname{ZR}_{\mathcal{V}} \subseteq \operatorname{cl}_{\mathcal{V}}(\Phi)$, and $\Phi \subseteq F$. Lemma 12.15.2, part 2, gives $\operatorname{cl}_{\mathcal{V}}(F) = \operatorname{cl}_{\mathcal{V}}(\Phi)$. $\square$

Part 3 is the model form of a simple fact. In scheme language, $\mathcal{V} \dashrightarrow \mathcal{X}$ gives a morphism to $X$ from the open subset of $V$ where both models have centers. The set $F \cap \operatorname{ZR}_{\mathcal{V}}$ is the preimage of a closed set, so it is closed in this open subset, and its closure in $V$ meets the open subset in itself. We prove it directly from the inclusion of local rings.

### The pole lemma and the pullback of an ideal sheaf

**Lemma 12.15.16 (the pole lemma).** Let $E$ be a Noetherian domain, let $\mathfrak{a}$ be an ideal of $E$, and let $s \in \operatorname{Frac} E$. Assume that $s \in E_Q$ for each prime $Q$ of $E$ with $\mathfrak{a} \not\subseteq Q$. Then there is $N \ge 0$ with $\mathfrak{a}^N s \subseteq E$.

Lean: `Singularity.T8Nagata.exists_pow_mul_mem`, in the file `Singularity/Valuation/T8NagataTwist.lean`. It is the form for an ideal sheaf on a model, and the file uses it to build the ideal sheaf `twistIdeal` of the proof of Theorem 12.15.19.

Status: proved here.

*Proof.* Let $\mathfrak{d} = \{e \in E : es \in E\}$, an ideal of $E$. Let $Q$ be a prime with $\mathfrak{a} \not\subseteq Q$. Then $s = e/t$ with $e \in E$ and $t \in E \setminus Q$, so $t \in \mathfrak{d} \setminus Q$. So each prime that contains $\mathfrak{d}$ contains $\mathfrak{a}$, and $\mathfrak{a} \subseteq \sqrt{\mathfrak{d}}$. Since $E$ is Noetherian, $\mathfrak{d}$ contains a power of its radical [AM69, Proposition 7.14]. So $\mathfrak{a}^N \subseteq \mathfrak{d}$ for some $N$. $\square$

The lemma says that a rational function whose poles lie in $V(\mathfrak{a})$ becomes regular after multiplication by a power of $\mathfrak{a}$. This is the algebra behind [Har, Chapter II, Lemma 5.3]. The theorem of Deligne uses it twice. Vojta uses instead the extension of coherent sheaves from an open subscheme (Vojta, Lemma 1.2) and the projective completions of his Lemma 2.3.

The next lemma moves an ideal sheaf from one model to another along a quasi-domination. In scheme language it pulls back an ideal sheaf along the map $W \dashrightarrow X$ on the domain of definition, and then extends it to $W$. The extension of an ideal sheaf from an open subscheme is Lemma 1.2 of Vojta.

**Lemma 12.15.17 (the pullback of an ideal sheaf).** Let $\mathcal{N}$ and $\mathcal{P}$ be models with $\mathcal{N} \dashrightarrow \mathcal{P}$, and let $I$ be an integral ideal sheaf on $\mathcal{P}$. For $C \in \mathcal{N}$ let $I^{\mathcal{N}}(C)$ be a finite set of generators of the ideal

$$\mathfrak{j}(C) = C \cap \bigcap_{D \in \mathcal{P}} I(D) \cdot CD$$

of $C$, where $I(D) \cdot CD$ is the ideal of the ring $CD$ that $I(D)$ generates.

1. $I^{\mathcal{N}}$ is an integral ideal sheaf on $\mathcal{N}$. For $\nu \in \operatorname{ZR}_{\mathcal{N}}$, with $R = \mathcal{O}_{\mathcal{N},\nu}$, its stalk is $R \cap \bigcap_{D \in \mathcal{P}} I(D) \cdot R[D]$.
2. For $\nu \in \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}$ the stalk is $I_\nu \mathcal{O}_{\mathcal{N},\nu}$.
3. Let $\mathcal{U}$ be a model with $\mathcal{U} \sqsubseteq \mathcal{N}$ and $\mathcal{U} \sqsubseteq \mathcal{P}$. If $I$ is $\mathcal{U}$-admissible, then so is $I^{\mathcal{N}}$.

Lean: in the namespace `Singularity.T8Nagata`. The pullback is `pullbackIdeal`, with `isIdealSheaf_pullbackIdeal`, `spanAt_pullbackIdeal` and `isPrincipalAtCenter_pullbackIdeal` (file `Singularity/Valuation/T8NagataIdealOps.lean`). The extension from an open submodel is `exists_extension_idealSheaf` and `exists_extension_idealSheaf_frac` (file `T8NagataExtend.lean`), which is Lemma 1.2 of Vojta.

Status: proved here. If $\mathcal{P} \sqsubseteq \mathcal{N}$, then $\mathcal{N} \dashrightarrow \mathcal{P}$ by Lemma 12.15.4, part 4, and $I^{\mathcal{N}}$ extends $I$ from the open submodel $\mathcal{P}$ to $\mathcal{N}$ with the same stalks on $\operatorname{ZR}_{\mathcal{P}}$. This is Lemma 1.2 of Vojta.

*Proof.* Part 1. First, $\mathfrak{j}(C) \ne 0$. For each $D \in \mathcal{P}$ choose $h_D \in I(D)$ with $h_D \ne 0$, and write $h_D = a_D / b_D$ with $a_D, b_D \in C$. Then $a_D = b_D h_D$ lies in $C$ and in the ideal $I(D) \cdot CD$. The product $\prod_D a_D$ is a nonzero element of $\mathfrak{j}(C)$. Now let $\nu$ contain $C$, put $P = P_\nu(C)$ and $R = C_P$. Localization at $P$ commutes with the finite intersection, and the localization of $I(D) \cdot CD$ at $P$ is $I(D) \cdot R[D]$. So $\mathfrak{j}(C) R = R \cap \bigcap_D I(D) \cdot R[D]$. This depends only on $R = \mathcal{O}_{\mathcal{N},\nu}$, so $I^{\mathcal{N}}$ is an ideal sheaf, and it is integral.

Part 2. Let $\nu \in \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}$ and $R = \mathcal{O}_{\mathcal{N},\nu}$. Let $D \in \mathcal{P}$. If $D \subseteq \mathcal{O}_\nu$, then $D \subseteq \mathcal{O}_{\mathcal{P},\nu} \subseteq R$ by the quasi-domination. So $R[D] = R$ and $I(D) \cdot R[D] = I(D) R = I_\nu R$, which lies in $R$ because $I(D) \subseteq D \subseteq R$. It remains to show $I_\nu R \subseteq I(D) \cdot R[D]$ for each $D \in \mathcal{P}$ with $D \not\subseteq \mathcal{O}_\nu$. Fix such a $D$, put $T = R[D]$, and fix $D' \in \mathcal{P}$ with $D' \subseteq \mathcal{O}_\nu$, so that $I_\nu R = I(D') R$. An element of $T$ lies in the ideal $I(D)T$ if it lies in $I(D) T_{\mathfrak{n}}$ for each maximal ideal $\mathfrak{n}$ of $T$. Let $\mathfrak{n}$ be a maximal ideal of $T$, and let $\omega$ be a valuation that dominates $T_{\mathfrak{n}}$ (Chevalley). Then $D \subseteq T \subseteq \mathcal{O}_\omega$ and $D' \subseteq R \subseteq \mathcal{O}_\omega$. So $\omega$ has a center on $\mathcal{P}$ on both charts $D$ and $D'$, and the ideal sheaf condition gives $I(D') \subseteq I(D) D_\omega$. Here $D_\omega \subseteq T_{\mathfrak{n}}$, because $P_\omega(D) = \mathfrak{n} \cap D$. So $I(D')R \subseteq I(D) T_{\mathfrak{n}}$. This holds for each $\mathfrak{n}$, so $I(D')R \subseteq I(D) T$.

Part 3. The ideal sheaf $I^{\mathcal{N}}$ is integral. Let $\nu \in \operatorname{ZR}_{\mathcal{U}}$. Then $\nu \in \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}$, and $I_\nu = g\,\mathcal{O}_{\mathcal{P},\nu}$ for some $g$. By part 2 the stalk of $I^{\mathcal{N}}$ at $\nu$ is $g\,\mathcal{O}_{\mathcal{N},\nu}$. So $I^{\mathcal{N}}$ is principal at $\nu$, by the remark after Definition 12.15.7. $\square$

The proof does not need the stalks of $I^{\mathcal{N}}$ outside $\operatorname{ZR}_{\mathcal{P}}$. They can be smaller than $\mathcal{O}_{\mathcal{N},\nu}$: if $I$ vanishes near the boundary of $\mathcal{P}$ in $\mathcal{N}$, then so does each extension. The proof uses two facts of commutative algebra, that localization commutes with finite intersections and that membership in an ideal is a local property. It needs no power of an ideal and no Noetherian hypothesis.

### Separating closed sets by a blowup

The next lemma is the key tool of the proof. Let $\mathcal{U} \sqsubseteq \mathcal{X}$, let $\Phi$ be a finite set of valuations with a center on $\mathcal{U}$, and let $\mathcal{Z}$ be a finite set of charts. Assume that inside $\mathcal{U}$ no valuation with a center on $\mathcal{Z}$ lies in the closure of $\Phi$. Outside $\mathcal{U}$ this can fail: the closure of $\Phi$ in $\mathcal{X}$ can be larger than its closure in $\mathcal{U}$, and it can meet the charts of $\mathcal{Z}$ there. A blowup away from $\mathcal{U}$ removes the meeting. In Example 12.15.12, take $\mathcal{U} = \{A_1\}$, $\mathcal{X} = \mathcal{P}(T_1)$, $\Phi = \{\nu_1\}$ with $\nu_1$ the valuation of the line $y = 0$ of $\operatorname{Spec} A_1$, and $\mathcal{Z} = \{A_2\}$. Here $\nu_1(y) = 1$ and $\nu_1(x) = 0$, so $A_2 \not\subseteq \mathcal{O}_{\nu_1}$. The closure of $\Phi$ in $\mathcal{P}(T_1)$ is the closure of the curve $y = 0$. It passes through the point $(0 : 0 : 0 : 1)$, which is the center of $\operatorname{ord}_x$, a valuation with a center on $A_2$. After the blowup of this point the closure of $\Phi$ and the chart $A_2$ no longer meet.

**Lemma 12.15.18 (separation by a blowup).** Let $\mathcal{U} \sqsubseteq \mathcal{X}$, let $\mathcal{Z}$ be a finite set of charts, and let $\Phi \subseteq \operatorname{ZR}_{\mathcal{U}}$ be a finite set of nontrivial valuations. Assume that no valuation in $\operatorname{cl}_{\mathcal{U}}(\Phi)$ contains a chart of $\mathcal{Z}$. Then there is a $\mathcal{U}$-admissible ideal sheaf $\mathfrak{a}$ on $\mathcal{X}$ such that no valuation in $\operatorname{cl}_{\operatorname{Bl}_{\mathfrak{a}} \mathcal{X}}(\Phi)$ contains a chart of $\mathcal{Z}$. Also $\mathfrak{a}_\nu = \mathcal{O}_{\mathcal{X},\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{U}}$.

Lean: `Singularity.T8Nagata.exists_separatingIdeal`, in the file `Singularity/Valuation/T8NagataSeparate.lean`. It is Lemma 1.7 of Vojta.

Status: proved here. It is the case of Lemma 1.7 of Vojta that the proof needs.

*Proof.* Let $f = I_\Phi$ be the ideal sheaf of Lemma 12.15.13 on $\mathcal{X}$, so that $Z(f) = \operatorname{cl}_{\mathcal{X}}(\Phi)$, and write $\mathfrak{f}(C)$ for the ideal of $C$ that $f(C)$ generates. For $C \in \mathcal{X}$ let $\mathfrak{a}(C)$ be a finite set of generators, with $f(C) \subseteq \mathfrak{a}(C)$, of the ideal

$$C \cap \bigcap_{D \in \mathcal{Z}} \mathfrak{f}(C) \cdot CD.$$

This ideal contains $\mathfrak{f}(C)$, so such a set exists.

*Step 1: $\mathfrak{a}$ is an integral ideal sheaf.* It is integral, and $\mathfrak{a}(C)$ has a nonzero element, because $f(C)$ has one. Let $\nu$ contain $C$, and put $R = C_\nu$. As in the proof of Lemma 12.15.17, part 1, localization gives $\mathfrak{a}(C) R = R \cap \bigcap_{D \in \mathcal{Z}} f_\nu \cdot R[D]$, where $f_\nu = f(C)R$ is the stalk of $f$. This depends only on $R = \mathcal{O}_{\mathcal{X},\nu}$. So $\mathfrak{a}$ is an ideal sheaf.

*Step 2: $\mathfrak{a}_\nu = R$ for $\nu \in \operatorname{ZR}_{\mathcal{U}}$.* Let $\nu \in \operatorname{ZR}_{\mathcal{U}}$, $R = \mathcal{O}_{\mathcal{X},\nu}$ and $D \in \mathcal{Z}$. We show $1 \in f_\nu \cdot R[D]$. If not, then $f_\nu \cdot R[D]$ lies in a maximal ideal $\mathfrak{n}$ of $T = R[D]$. Let $\omega$ be a valuation that dominates $T_{\mathfrak{n}}$. Then $R \subseteq \mathcal{O}_\omega$ and $\mathfrak{m}_\omega \cap R$ is a prime of $R$. Let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$. Then $C \subseteq \mathcal{O}_\omega$ and $P_\omega(C) = \mathfrak{m}_\omega \cap C \subseteq \mathfrak{m}_\nu \cap C = P_\nu(C)$, so $\nu$ specializes $\omega$ on $\mathcal{X}$ by Lemma 12.15.2, part 1. By part 3 of that lemma, $\omega \in \operatorname{ZR}_{\mathcal{U}}$. Also $f(C) \subseteq \mathfrak{n} \subseteq \mathfrak{m}_\omega$, so $\omega \in Z(f) = \operatorname{cl}_{\mathcal{X}}(\Phi)$. By Lemma 12.15.2, part 3, $\omega \in \operatorname{cl}_{\mathcal{U}}(\Phi)$. But $D \subseteq T \subseteq \mathcal{O}_\omega$, and this contradicts the hypothesis. So $\mathfrak{a}_\nu = R$, and $\mathfrak{a}$ is principal at $\nu$. With Step 1, $\mathfrak{a}$ is $\mathcal{U}$-admissible.

*Step 3: the blowup separates.* Put $\mathcal{X}' = \operatorname{Bl}_{\mathfrak{a}} \mathcal{X}$. Let $\nu$ contain a chart $D \in \mathcal{Z}$, and assume that $\nu$ specializes some $\mu \in \Phi$ on $\mathcal{X}'$. Let $C \in \mathcal{X}$ with $C \subseteq \mathcal{O}_\nu$, let $x \in \mathfrak{a}(C)$ have the least value $\nu(x)$, and put $E = C[\mathfrak{a}(C)/x]$. Then $E \subseteq \mathcal{O}_\nu$, and by Lemma 12.15.2, part 1, $E \subseteq \mathcal{O}_\mu$ and $P_\mu(E) \subseteq P_\nu(E)$. Since $\mu \in \operatorname{ZR}_{\mathcal{U}}$ and $C \subseteq \mathcal{O}_\mu$, Step 2 gives $\mathfrak{a}(C) C_\mu = C_\mu$, so some $a \in \mathfrak{a}(C)$ has $\mu(a) = 0$. Since $\mathfrak{a}(C)/x \subseteq E \subseteq \mathcal{O}_\mu$, we have $0 \le \mu(x) \le \mu(a) = 0$, so $\mu(x) = 0$. Now $x$ lies in the ideal $\mathfrak{f}(C) \cdot CD$, so $x = \sum_i b_i f_i$ with $b_i \in CD$ and $f_i \in f(C)$. Divide by $x$:

$$1 = \sum_i b_i \cdot \frac{f_i}{x}.$$

Each $f_i$ lies in $\mathfrak{a}(C)$, so $f_i/x \in E$. Since $\mu \in \Phi$ and $C \subseteq \mathcal{O}_\mu$, we have $f(C) \subseteq P_\mu(C)$, so $\mu(f_i) > 0$ and $\mu(f_i/x) > 0$. So $f_i/x \in P_\mu(E) \subseteq P_\nu(E) \subseteq \mathfrak{m}_\nu$. Also $b_i \in CD \subseteq \mathcal{O}_\nu$, because $C$ and $D$ lie in $\mathcal{O}_\nu$. So the right side lies in $\mathfrak{m}_\nu$, a contradiction. $\square$

The ideal $\mathfrak{a}(C)$ consists of the functions on $C$ that lie in the ideal of the closure of $\Phi$ wherever a chart of $\mathcal{Z}$ is defined. Step 2 says that this condition is empty on $\mathcal{U}$, where the closure of $\Phi$ and the charts of $\mathcal{Z}$ do not meet. Step 3 is the computation of Vojta in the chart where $x$ divides the generators.

### The theorem of Deligne

We now prove the first main step. Let $\mathcal{U}$ be open in two models $\mathcal{X}$ and $\mathcal{Y}$. In scheme language, the identity of $U$ is a rational map $X \dashrightarrow Y$. In general it is not a quasi-domination. In Example 12.15.12 the identity of $\mathcal{U} = \{A_1\}$ is not a quasi-domination $\mathcal{P}(T_1) \dashrightarrow \mathcal{X}$, because $A_2 \not\subseteq \mathcal{O}_{\mathcal{P}(T_1), \operatorname{ord}_x}$. The theorem of Deligne says that a blowup of $\mathcal{X}$ away from $\mathcal{U}$ makes it one.

The proof has two steps. Let $B$ be a chart of $\mathcal{Y}$. The bad locus $\beta_{\mathcal{U}}(B)$ is the set of the valuations with a center on $\mathcal{U}$ but not on $B$. First, a blowup separates the closure of the bad locus from the valuations that contain $B$ (Lemma 12.15.18). After this, a valuation $\nu$ that contains $B$ lies outside the closure of the bad locus. Second, the pole lemma gives an ideal sheaf whose blowup puts the generators of $B$ into the local ring at each such $\nu$.

**Theorem 12.15.19 (Deligne).** Let $\mathcal{X}$, $\mathcal{Y}$ and $\mathcal{U}$ be models with $\mathcal{U} \sqsubseteq \mathcal{X}$ and $\mathcal{U} \sqsubseteq \mathcal{Y}$. Then there is a $\mathcal{U}$-admissible tower $\mathcal{X}_2$ over $\mathcal{X}$ with $\mathcal{X}_2 \dashrightarrow \mathcal{Y}$.

Lean: `Singularity.T8Nagata.exists_admissible_quasiDominates`, in the file `Singularity/Valuation/T8NagataDeligne.lean`.

Status: proved here. This is the case of Theorem 2.4 of Vojta in which the map from $U$ to $Y$ is an open immersion. The proof below differs from the proof of Vojta. It uses the pole lemma in place of the projective completions of Lemma 2.3 of Vojta and the graphs.

*Proof.* Let $\mathcal{Y} = \{B_1, \dots, B_m\}$, and for each $j$ let $S_j$ be a finite set of generators of the $k$-algebra $B_j$. We first reduce the claim to the charts of $\mathcal{Y}$. Let $\mathcal{X}'$ be a model that dominates $\mathcal{X}$, and assume:

$$(\ast)\quad \text{for each } j \text{ and each } \nu \in \operatorname{ZR}_{\mathcal{X}'} \text{ with } B_j \subseteq \mathcal{O}_\nu, \text{ we have } S_j \subseteq \mathcal{O}_{\mathcal{X}',\nu}.$$

Then $\mathcal{X}' \dashrightarrow \mathcal{Y}$. Indeed, let $\nu \in \operatorname{ZR}_{\mathcal{X}'} \cap \operatorname{ZR}_{\mathcal{Y}}$, choose $j$ with $B_j \subseteq \mathcal{O}_\nu$, and put $R = \mathcal{O}_{\mathcal{X}',\nu}$. Then $B_j = k[S_j] \subseteq R$. Each element of $B_j \setminus P_\nu(B_j)$ is a unit of $\mathcal{O}_\nu$ that lies in $R$. The ring $R$ is local with maximal ideal $\mathfrak{m}_\nu \cap R$, so the element is a unit of $R$. So $\mathcal{O}_{\mathcal{Y},\nu} = (B_j)_\nu \subseteq R$.

*Step 1: separation.* Fix $j$. The chart $B_j$ satisfies the hypothesis of Corollary 12.15.15, part 1, for $\mathcal{U}$, because $\mathcal{U} \sqsubseteq \mathcal{Y}$ and $B_j \in \mathcal{Y}$. So there is a finite set $\Phi_j$ of nontrivial valuations with $\beta_{\mathcal{U}}(B_j) = \operatorname{cl}_{\mathcal{U}}(\Phi_j)$. By definition no valuation in $\beta_{\mathcal{U}}(B_j)$ contains $B_j$. Lemma 12.15.18, with $\mathcal{Z} = \{B_j\}$, gives a $\mathcal{U}$-admissible ideal sheaf $\mathfrak{a}_j$ on $\mathcal{X}$ such that no valuation in $\operatorname{cl}_{\operatorname{Bl}_{\mathfrak{a}_j} \mathcal{X}}(\Phi_j)$ contains $B_j$. Let $\mathfrak{a} = \mathfrak{a}_1 \cdots \mathfrak{a}_m$, and put $\mathcal{X}_1 = \operatorname{Bl}_{\mathfrak{a}} \mathcal{X}$. The product of integral ideal sheaves is integral. If $\mathfrak{a}_i(C) \subseteq g_i \mathcal{O}_{\mathcal{X},\nu}$ with $g_i \in \mathfrak{a}_i(C)$ for each $i$, then $\mathfrak{a}(C) \subseteq g_1 \cdots g_m \mathcal{O}_{\mathcal{X},\nu}$. So $\mathfrak{a}$ is $\mathcal{U}$-admissible. By Lemma 12.15.10, part 1, $\mathcal{X}_1$ dominates $\operatorname{Bl}_{\mathfrak{a}_j} \mathcal{X}$, so Lemma 12.15.2, part 4, gives:

$$\text{(1)}\quad \text{no valuation in } \operatorname{cl}_{\mathcal{X}_1}(\Phi_j) \text{ contains } B_j.$$

By Proposition 12.15.9, part 6, $\mathcal{U} \sqsubseteq \mathcal{X}_1$ and $\operatorname{ZR}_{\mathcal{X}_1} = \operatorname{ZR}_{\mathcal{X}}$.

*Step 2: the first use of the pole lemma.* Let $J_j = I_{\Phi_j}$ be the ideal sheaf of Lemma 12.15.13 on $\mathcal{X}_1$, so that $Z(J_j) = \operatorname{cl}_{\mathcal{X}_1}(\Phi_j)$. For a finite set $F \subseteq K$ and $N \ge 0$ we write $F^N$ for the set of the products of $N$ elements of $F$, with $F^0 = \{1\}$. Let $C \in \mathcal{X}_1$, $D \in \mathcal{U}$ and $s \in S_j$. We claim that there is $N$ with $J_j(C)^N s \subseteq CD$. The ring $CD$ is a finitely generated $k$-algebra, so it is Noetherian. By the pole lemma, applied to $E = CD$ and to the ideal $\mathfrak{a}$ of $CD$ that $J_j(C)$ generates, it is enough to show $s \in (CD)_Q$ for each prime $Q$ of $CD$ with $J_j(C) \not\subseteq Q$. Let $\mu$ be a valuation that dominates $(CD)_Q$. Then $C, D \subseteq \mathcal{O}_\mu$, so $\mu \in \operatorname{ZR}_{\mathcal{U}}$. Also $J_j(C) \not\subseteq \mathfrak{m}_\mu$, so $\mu \notin Z(J_j) = \operatorname{cl}_{\mathcal{X}_1}(\Phi_j)$. By Lemma 12.15.2, part 3, $\mu \notin \operatorname{cl}_{\mathcal{U}}(\Phi_j) = \beta_{\mathcal{U}}(B_j)$. So $B_j \subseteq \mathcal{O}_\mu$, and by the hypothesis of Corollary 12.15.15, part 1, $B_j \subseteq D_\mu \subseteq (CD)_\mu = (CD)_Q$. This proves the claim. Since $J_j(C) \subseteq C \subseteq CD$, a larger exponent also works. There are finitely many $C$, $D$ and $s$, so there is one $N_j$ with $J_j(C)^{N_j} S_j \subseteq CD$ for each $C \in \mathcal{X}_1$ and each $D \in \mathcal{U}$. Put

$$T_j(C) = \{1\} \cup J_j(C)^{N_j} S_j.$$

Let $\nu \in \operatorname{ZR}_{\mathcal{U}}$, and let $C \in \mathcal{X}_1$ and $D \in \mathcal{U}$ lie in $\mathcal{O}_\nu$. Then $D \subseteq \mathcal{O}_{\mathcal{U},\nu} = \mathcal{O}_{\mathcal{X}_1,\nu} = C_\nu$, so $CD \subseteq C_\nu$. So:

$$\text{(2)}\quad T_j(C) \subseteq C_\nu \text{ for each } \nu \in \operatorname{ZR}_{\mathcal{U}} \text{ with } C \subseteq \mathcal{O}_\nu.$$

*Step 3: the second use of the pole lemma.* By Corollary 12.15.15, part 2, there is a finite set $\Psi$ of nontrivial valuations with $\operatorname{ZR}_{\mathcal{X}_1} \setminus \operatorname{ZR}_{\mathcal{U}} = \operatorname{cl}_{\mathcal{X}_1}(\Psi)$. If $\Psi$ is empty, then $\mathcal{U}$ has the same valuations as $\mathcal{X}_1$, and we put $L(C) = \{1\}$. If not, let $L = I_\Psi$ on $\mathcal{X}_1$. In both cases $L$ is an integral ideal sheaf with $Z(L) = \operatorname{ZR}_{\mathcal{X}_1} \setminus \operatorname{ZR}_{\mathcal{U}}$. Let $C \in \mathcal{X}_1$ and $t \in T_j(C)$. Let $Q$ be a prime of $C$ with $L(C) \not\subseteq Q$, and let $\mu$ dominate $C_Q$. Then $\mu \notin Z(L)$, so $\mu \in \operatorname{ZR}_{\mathcal{U}}$, and (2) gives $t \in C_\mu = C_Q$. The pole lemma, applied to $E = C$, gives $L(C)^M t \subseteq C$ for some $M$. Again there is one $M_j$ that works for each $C$ and each $t$. Put

$$K_j(C) = L(C)^{M_j} \, T_j(C) = \{l t : l \in L(C)^{M_j},\ t \in T_j(C)\}.$$

Then $K_j(C)$ is a finite subset of $C$. It contains $L(C)^{M_j}$, because $1 \in T_j(C)$, so it has a nonzero element. For $\nu \in \operatorname{ZR}_{\mathcal{X}_1}$ with $C \subseteq \mathcal{O}_\nu$, and $R = C_\nu$, the module $K_j(C) R$ is $L_\nu^{M_j} (R + J_{j,\nu}^{N_j} S_j R)$, where $L_\nu$ and $J_{j,\nu}$ are the stalks. It depends only on $R$. So $K_j$ is an integral ideal sheaf on $\mathcal{X}_1$. Let $\nu \in \operatorname{ZR}_{\mathcal{U}}$. Then $\nu \notin Z(L)$, so $L_\nu = R$, and $T_j(C) R = R$ by (2), because $1 \in T_j(C)$. So the stalk of $K_j$ at $\nu$ is $R$, and $K_j$ is principal at $\nu$. So $K_j$ is $\mathcal{U}$-admissible. Let $K = K_1 \cdots K_m$, which is $\mathcal{U}$-admissible as in Step 1, and put $\mathcal{X}_2 = \operatorname{Bl}_K \mathcal{X}_1$. Then $\mathcal{X}_2$ is a $\mathcal{U}$-admissible tower over $\mathcal{X}$.

*Step 4: the check of $(\ast)$.* Fix $j$, and let $\nu \in \operatorname{ZR}_{\mathcal{X}_2} = \operatorname{ZR}_{\mathcal{X}_1}$ with $B_j \subseteq \mathcal{O}_\nu$. Put $\mathcal{X}' = \operatorname{Bl}_{K_j} \mathcal{X}_1$. By Lemma 12.15.10, part 1, and Lemma 12.15.2, part 4, $\mathcal{O}_{\mathcal{X}',\nu} \subseteq \mathcal{O}_{\mathcal{X}_2,\nu}$. So it is enough to show $S_j \subseteq \mathcal{O}_{\mathcal{X}',\nu}$. Let $C \in \mathcal{X}_1$ with $C \subseteq \mathcal{O}_\nu$. By (1), $\nu \notin \operatorname{cl}_{\mathcal{X}_1}(\Phi_j) = Z(J_j)$, so there is $g \in J_j(C)$ with $\nu(g) = 0$. Each element of $T_j(C)$ has a value $\ge 0$, because $J_j(C) \subseteq C \subseteq \mathcal{O}_\nu$ and $S_j \subseteq B_j \subseteq \mathcal{O}_\nu$. The element $1 \in T_j(C)$ has the value $0$. Let $l_0 \in L(C)^{M_j}$ have the least value in $L(C)^{M_j}$. Then $l_0 = l_0 \cdot 1$ has the least value in $K_j(C)$. Put $E = C[K_j(C)/l_0]$, a chart of $\mathcal{X}'$ in $\mathcal{O}_\nu$, so that $\mathcal{O}_{\mathcal{X}',\nu} = E_\nu$. Let $s \in S_j$. Then $g^{N_j} s \in T_j(C)$, so $l_0 g^{N_j} s \in K_j(C)$, and

$$g^{N_j} s = \frac{l_0 \, g^{N_j} s}{l_0} \in E.$$

The element $g \in C \subseteq E$ has $\nu(g) = 0$, so it is a unit of $E_\nu$. So $s \in E_\nu = \mathcal{O}_{\mathcal{X}',\nu}$. This proves $(\ast)$ for $\mathcal{X}_2$, and so $\mathcal{X}_2 \dashrightarrow \mathcal{Y}$. $\square$

The ideal $K_j$ has a clear meaning. On $\mathcal{U}$ the generators of $B_j$ are regular away from the bad locus, so a power of $J_j$ clears their poles there (Step 2). Away from $\mathcal{U}$ we know nothing, so a power of $L$ clears all the remaining poles (Step 3). At a valuation that contains $B_j$, the blowup along $K_j$ divides by an element of $L^{M_j}$ of least value. This element is a common factor of $K_j(C)$, and what remains is $g^{N_j} s$ with $g$ a unit.

In scheme language the theorem says the following. Let $U$ be open and dense in $X$ and in $Y$. Then there is a blowup $X_2 \to X$ with center away from $U$, such that the identity of $U$ extends to a morphism from an open subset of $X_2$ to $Y$ with closed graph.

**Corollary 12.15.20 (Chow).** Let $\mathcal{X}$ be a model and let $A \in \mathcal{X}$. Then there is a complete model $\mathcal{Y}$ with $\{A\} \sqsubseteq \mathcal{Y}$ and $\mathcal{Y} \dashrightarrow \mathcal{X}$.

Lean: `Singularity.T8Nagata.exists_complete_chart_quasiDominates`, in the file `Singularity/Valuation/T8NagataGlue.lean`.

Status: proved here. This is the case of Corollary 2.5 of Vojta that the proof needs.

*Proof.* Let $T$ be a finite set of generators of $A$, together with $1$. By Lemma 12.15.11, $\mathcal{P}(T)$ is a complete model, and it contains the chart $k[T/1] = A$. So $\{A\} \sqsubseteq \mathcal{P}(T)$. Also $\{A\} \sqsubseteq \mathcal{X}$, because $A \in \mathcal{X}$. Theorem 12.15.19, applied to $\mathcal{P}(T)$, $\mathcal{X}$ and $\mathcal{U} = \{A\}$, gives an $\{A\}$-admissible tower $\mathcal{Y}$ over $\mathcal{P}(T)$ with $\mathcal{Y} \dashrightarrow \mathcal{X}$. By Proposition 12.15.9, part 6, $\mathcal{Y}$ is complete and $\{A\} \sqsubseteq \mathcal{Y}$. $\square$

In scheme language, $Y$ is a blowup of the projective closure of $\operatorname{Spec} A$. It is projective and it contains $\operatorname{Spec} A$ as an open set. The map $Y \dashrightarrow X$ is a morphism on an open set $V \subseteq Y$, with closed graph. In Example 12.15.12 the model $\mathcal{Y}$ is the blowup of the quadric cone at the vertex $(0 : 0 : 0 : 1)$.

### Gluing two models along a common open model

Let $\mathcal{U}$ be open in $\mathcal{X}_1$ and in $\mathcal{X}_2$. In scheme language we want to glue $X_1$ and $X_2$ along $U$, and more: along the largest open sets where the identity of $U$ extends to an isomorphism. The union $\mathcal{X}_1 \cup \mathcal{X}_2$ is a model only if the two models have the same local ring at each common valuation (Lemma 12.15.4, part 5). In general this fails. Let $\mathcal{X}_1 = \mathcal{P}(\{1, x, y\})$ be the projective plane, and let $\mathcal{X}_2$ be its blowup at the origin. Both contain $\mathcal{U} = \{k[x, y, 1/x], k[x, y, 1/y]\}$ as an open model. The valuation $\nu_0$ of Example 12.15.12 has the local ring $k[x, y]_{(x, y)}$ on $\mathcal{X}_1$ and the local ring of a point of the exceptional line on $\mathcal{X}_2$. These are different, so $\mathcal{X}_1 \cup \mathcal{X}_2$ is not a model. A blowup of $\mathcal{X}_1$ at the origin repairs this. In general we blow up both models, and the theorem of Deligne tells us how.

To blow up a model along the tower of another model, we pull the ideals back.

**Lemma 12.15.21 (lifting a tower).** Let $\mathcal{N}$, $\mathcal{P}$ and $\mathcal{U}$ be models with $\mathcal{U} \sqsubseteq \mathcal{N}$, $\mathcal{U} \sqsubseteq \mathcal{P}$ and $\mathcal{N} \dashrightarrow \mathcal{P}$. Let $\mathcal{P}'$ be a $\mathcal{U}$-admissible tower over $\mathcal{P}$. Then there is a $\mathcal{U}$-admissible tower $\mathcal{N}'$ over $\mathcal{N}$ with $\mathcal{N}' \dashrightarrow \mathcal{P}'$ and

$$\mathcal{O}_{\mathcal{N}',\nu} = (\mathcal{O}_{\mathcal{N},\nu} \, \mathcal{O}_{\mathcal{P}',\nu})_\nu \quad \text{for each } \nu \in \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}.$$

Lean: `Singularity.T8Nagata.exists_lift_admissible`, in the file `Singularity/Valuation/T8NagataGlue.lean`.

Status: proved here.

*Proof.* First a remark on blowups. Let $R \subseteq \mathcal{O}_\nu$ be a subring, and let $F$ and $G$ be finite subsets of $\mathcal{O}_\nu$ with $FR = GR$, each with a nonzero element. Let $f \in F$ and $g \in G$ have the least values in $F$ and in $G$. Then $(R[F/f])_\nu = (R[G/g])_\nu$. Indeed, each element of $FR$ has a value $\ge \nu(f)$, and each element of $GR$ has a value $\ge \nu(g)$, so $\nu(f) = \nu(g)$. Put $A = R[F/f]$ and $B = R[G/g]$, two subrings of $\mathcal{O}_\nu$. The element $f/g$ lies in $B$, because $f \in GR$, and $\nu(f/g) = 0$. So $f/g$ is a unit of $B_\nu$, and $F/f = (F/g)(g/f) \subseteq B_\nu$. So $A \subseteq B_\nu$. By symmetry $B \subseteq A_\nu$. Then $B \subseteq AB \subseteq B_\nu$, and fact 2 of the conventions gives $(AB)_\nu = B_\nu$. By symmetry $(AB)_\nu = A_\nu$.

We use induction on the length of the tower. If the length is $0$, put $\mathcal{N}' = \mathcal{N}$. Then the formula holds, because $\mathcal{O}_{\mathcal{P},\nu} \subseteq \mathcal{O}_{\mathcal{N},\nu}$. Now let $\mathcal{P}'$ be a $\mathcal{U}$-admissible tower of length $n \ge 1$. It is $\operatorname{Bl}_I \mathcal{P}_1$, where $\mathcal{P}_1$ is a tower of length $n - 1$ over $\mathcal{P}$ and $I$ is a $\mathcal{U}$-admissible ideal sheaf on $\mathcal{P}_1$. By induction there is a $\mathcal{U}$-admissible tower $\mathcal{N}_1$ over $\mathcal{N}$ with $\mathcal{N}_1 \dashrightarrow \mathcal{P}_1$ and with the formula for $\mathcal{N}_1$ and $\mathcal{P}_1$. By Proposition 12.15.9, part 6, $\mathcal{U} \sqsubseteq \mathcal{N}_1$ and $\mathcal{U} \sqsubseteq \mathcal{P}_1$. By Lemma 12.15.17, part 3, the pullback $I^{\mathcal{N}_1}$ is $\mathcal{U}$-admissible. Put $\mathcal{N}' = \operatorname{Bl}_{I^{\mathcal{N}_1}} \mathcal{N}_1$. It is a $\mathcal{U}$-admissible tower over $\mathcal{N}$.

Let $\nu \in \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}$, which is also $\operatorname{ZR}_{\mathcal{N}_1} \cap \operatorname{ZR}_{\mathcal{P}_1}$. Put $R = \mathcal{O}_{\mathcal{N}_1,\nu}$ and $Q = \mathcal{O}_{\mathcal{P}_1,\nu}$, so that $Q \subseteq R$. Let $D \in \mathcal{P}_1$ and $C \in \mathcal{N}_1$ lie in $\mathcal{O}_\nu$, let $h \in I(D)$ have the least value in $I(D)$, and let $x \in I^{\mathcal{N}_1}(C)$ have the least value in $I^{\mathcal{N}_1}(C)$. By Lemma 12.15.17, part 2, $I^{\mathcal{N}_1}(C) R = I(D) R$. By Proposition 12.15.9, part 3, and by the remark above:

$$\mathcal{O}_{\mathcal{N}',\nu} = (R[I^{\mathcal{N}_1}(C)/x])_\nu = (R[I(D)/h])_\nu = (R \cdot Q[I(D)/h])_\nu.$$

Also $\mathcal{O}_{\mathcal{P}',\nu} = (Q[I(D)/h])_\nu$ by Proposition 12.15.9, part 3. Fact 3 of the conventions gives $\mathcal{O}_{\mathcal{N}',\nu} = (R \, \mathcal{O}_{\mathcal{P}',\nu})_\nu$. By induction $R = (\mathcal{O}_{\mathcal{N},\nu} Q)_\nu$. Fact 3 again gives $\mathcal{O}_{\mathcal{N}',\nu} = (\mathcal{O}_{\mathcal{N},\nu} \, Q \, \mathcal{O}_{\mathcal{P}',\nu})_\nu$. Finally $Q \subseteq \mathcal{O}_{\mathcal{P}',\nu}$, because $\mathcal{P}'$ dominates $\mathcal{P}_1$ (Lemma 12.15.2, part 4). This gives the formula. It shows $\mathcal{O}_{\mathcal{P}',\nu} \subseteq \mathcal{O}_{\mathcal{N}',\nu}$, and $\operatorname{ZR}_{\mathcal{N}'} \cap \operatorname{ZR}_{\mathcal{P}'} = \operatorname{ZR}_{\mathcal{N}} \cap \operatorname{ZR}_{\mathcal{P}}$, so $\mathcal{N}' \dashrightarrow \mathcal{P}'$. $\square$

**Proposition 12.15.22 (gluing two models).** Let $\mathcal{U}$, $\mathcal{X}_1$ and $\mathcal{X}_2$ be models with $\mathcal{U} \sqsubseteq \mathcal{X}_1$ and $\mathcal{U} \sqsubseteq \mathcal{X}_2$. Then there is a model $\mathcal{X}$ with $\mathcal{U} \sqsubseteq \mathcal{X}$ and $\operatorname{ZR}_{\mathcal{X}} = \operatorname{ZR}_{\mathcal{X}_1} \cup \operatorname{ZR}_{\mathcal{X}_2}$.

Lean: `Singularity.T8Nagata.exists_glue_two`, in the file `Singularity/Valuation/T8NagataGlue.lean`.

Status: proved here. This is the model form of Proposition 2.8 of Vojta and of Lemma 2.7 of Vojta.

*Proof.* We follow Vojta.

1. By Theorem 12.15.19 there is a $\mathcal{U}$-admissible tower $\mathcal{X}_1'$ over $\mathcal{X}_1$ with $\mathcal{X}_1' \dashrightarrow \mathcal{X}_2$, and a $\mathcal{U}$-admissible tower $\mathcal{X}_2'$ over $\mathcal{X}_2$ with $\mathcal{X}_2' \dashrightarrow \mathcal{X}_1$.
2. Apply Lemma 12.15.21 to $\mathcal{N} = \mathcal{X}_1'$, $\mathcal{P} = \mathcal{X}_2$ and the tower $\mathcal{X}_2'$ over $\mathcal{X}_2$. This gives a $\mathcal{U}$-admissible tower $\mathcal{X}_1''$ over $\mathcal{X}_1'$.
3. Apply Lemma 12.15.21 to $\mathcal{N} = \mathcal{X}_2'$, $\mathcal{P} = \mathcal{X}_1$ and the tower $\mathcal{X}_1'$ over $\mathcal{X}_1$. This gives a $\mathcal{U}$-admissible tower $\mathcal{X}_2''$ over $\mathcal{X}_2'$.

The hypotheses of Lemma 12.15.21 hold by Step 1 and by Proposition 12.15.9, part 6. Towers do not change the set $\operatorname{ZR}$. Let $\nu \in \operatorname{ZR}_{\mathcal{X}_1} \cap \operatorname{ZR}_{\mathcal{X}_2}$, and let $a' = \mathcal{O}_{\mathcal{X}_1',\nu}$ and $b' = \mathcal{O}_{\mathcal{X}_2',\nu}$. Steps 2 and 3 give

$$\mathcal{O}_{\mathcal{X}_1'',\nu} = (a' b')_\nu = \mathcal{O}_{\mathcal{X}_2'',\nu}.$$

So $\mathcal{X}_1'' \dashrightarrow \mathcal{X}_2''$ and $\mathcal{X}_2'' \dashrightarrow \mathcal{X}_1''$. By Lemma 12.15.4, part 5, $\mathcal{X} = \mathcal{X}_1'' \cup \mathcal{X}_2''$ is a model with $\operatorname{ZR}_{\mathcal{X}} = \operatorname{ZR}_{\mathcal{X}_1} \cup \operatorname{ZR}_{\mathcal{X}_2}$ and $\mathcal{X}_1'' \sqsubseteq \mathcal{X}$. Also $\mathcal{U} \sqsubseteq \mathcal{X}_1''$. The relation $\sqsubseteq$ is transitive, so $\mathcal{U} \sqsubseteq \mathcal{X}$. $\square$

In scheme language, $X_1''$ and $X_2''$ have the same local ring at each common point. So the identity of $U$ extends to an isomorphism between two open subsets, and $X$ is the scheme glued along it. Its separatedness is the separation condition of the model $\mathcal{X}$. Vojta proves it with the closed graphs of the two quasi-dominations (Vojta, Lemma 2.7).

**Corollary 12.15.23 (gluing finitely many models).** Let $\mathcal{U}$ be a model, and let $\mathcal{X}_1, \dots, \mathcal{X}_n$ be models with $n \ge 1$ and $\mathcal{U} \sqsubseteq \mathcal{X}_i$ for each $i$. Then there is a model $\mathcal{X}$ with $\mathcal{U} \sqsubseteq \mathcal{X}$ and $\operatorname{ZR}_{\mathcal{X}} = \operatorname{ZR}_{\mathcal{X}_1} \cup \dots \cup \operatorname{ZR}_{\mathcal{X}_n}$.

Lean: `Singularity.T8Nagata.exists_glue`, in the file `Singularity/Valuation/T8NagataGlue.lean`.

Status: proved here.

*Proof.* Induction on $n$. For $n = 1$ take $\mathcal{X} = \mathcal{X}_1$. For $n \ge 2$, the induction hypothesis gives a model $\mathcal{X}'$ with $\mathcal{U} \sqsubseteq \mathcal{X}'$ and $\operatorname{ZR}_{\mathcal{X}'} = \operatorname{ZR}_{\mathcal{X}_1} \cup \dots \cup \operatorname{ZR}_{\mathcal{X}_{n-1}}$. Proposition 12.15.22, applied to $\mathcal{X}'$ and $\mathcal{X}_n$, gives $\mathcal{X}$. $\square$

### Separating the bad loci

Let $\mathcal{X} = \{A_1, \dots, A_n\}$. For each $i$, Corollary 12.15.20 gives a complete model $\mathcal{Y}_i$ with $\{A_i\} \sqsubseteq \mathcal{Y}_i$ and $\mathcal{Y}_i \dashrightarrow \mathcal{X}$. Let $F_i = \beta_{\mathcal{X}}(A_i)$ be the set of the valuations with a center on $\mathcal{X}$ but not on $A_i$. Each valuation with a center on $\mathcal{X}$ contains some $A_i$, so the sets $F_i$ have no common element. We want to remove the closure of $F_i$ from $\mathcal{Y}_i$ and glue the rest with $\mathcal{X}$ (Lemma 12.15.27). The pieces cover all valuations only if the closures $\operatorname{cl}_{\mathcal{Y}_i}(F_i)$ have no common element. This can fail (Example 12.15.26). The next two lemmas repair it with blowups of the $\mathcal{Y}_i$ away from $A_i$.

The first lemma compares two closures of one bad locus. Let $\mathcal{W}$ be a complete model. If the closure of $F$ in $\mathcal{W}$ is small, then a blowup of $\mathcal{Y}$ makes the closure of $F$ in $\mathcal{Y}$ at least as small.

**Lemma 12.15.24 (shrinking a closure).** Let $\mathcal{X}$ be a model, let $A \in \mathcal{X}$, and put $F = \beta_{\mathcal{X}}(A)$. Let $\mathcal{Y}$ be a model with $\{A\} \sqsubseteq \mathcal{Y}$ and $\mathcal{Y} \dashrightarrow \mathcal{X}$, and let $\mathcal{W}$ be a complete model with $\mathcal{W} \dashrightarrow \mathcal{X}$. Then there is an $\{A\}$-admissible ideal sheaf $\mathfrak{a}$ on $\mathcal{Y}$ with

$$\operatorname{cl}_{\operatorname{Bl}_{\mathfrak{a}} \mathcal{Y}}(F) \subseteq \operatorname{cl}_{\mathcal{W}}(F).$$

Lean: `Singularity.T8Nagata.exists_admissibleBlowup_not_isInClosure`, in the file `Singularity/Valuation/T8NagataSeparated.lean`. It is the form of Lemma 3.2 of Vojta: a model $\mathcal{Z}$ takes the place of $\mathcal{W}$, and no valuation with a center on $\mathcal{Z}$ is in the closure after the blowup.

Status: proved here. It is the model form of Lemma 3.2 of Vojta.

*Proof.* Let $\mathcal{U} = J(\mathcal{Y}, \mathcal{X})$. By Lemma 12.15.6, $\mathcal{U} \sqsubseteq \mathcal{Y}$ and $\operatorname{ZR}_{\mathcal{U}} = \operatorname{ZR}_{\mathcal{Y}} \cap \operatorname{ZR}_{\mathcal{X}}$. Also $\{A\} \sqsubseteq \mathcal{U}$: a valuation that contains $A$ has a center on $\mathcal{X}$ and on $\mathcal{Y}$, and $\mathcal{O}_{\mathcal{U},\nu} = \mathcal{O}_{\mathcal{Y},\nu} = A_\nu$. So each $\mathcal{U}$-admissible ideal sheaf is $\{A\}$-admissible.

By Corollary 12.15.15, part 3, applied to $\mathcal{V} = \mathcal{Y}$, there is a finite set $\Phi \subseteq F \cap \operatorname{ZR}_{\mathcal{Y}}$ of nontrivial valuations with $\operatorname{cl}_{\mathcal{Y}}(F) = \operatorname{cl}_{\mathcal{Y}}(\Phi)$, and $\operatorname{cl}_{\mathcal{Y}}(F) \cap \operatorname{ZR}_{\mathcal{X}} = F \cap \operatorname{ZR}_{\mathcal{Y}}$. Here $\Phi \subseteq \operatorname{ZR}_{\mathcal{U}}$, and Lemma 12.15.2, part 3, gives

$$\text{(1)}\quad \operatorname{cl}_{\mathcal{U}}(\Phi) = \operatorname{cl}_{\mathcal{Y}}(F) \cap \operatorname{ZR}_{\mathcal{U}} = F \cap \operatorname{ZR}_{\mathcal{Y}}.$$

By the same corollary, applied to $\mathcal{V} = \mathcal{W}$, there is a finite set $\Phi'$ of nontrivial valuations with $\operatorname{cl}_{\mathcal{W}}(F) = \operatorname{cl}_{\mathcal{W}}(\Phi')$. Let $\mathcal{Z}$ be the complement of $Z(I_{\Phi'}) = \operatorname{cl}_{\mathcal{W}}(F)$ in $\mathcal{W}$ (Lemma 12.15.13). Since $\mathcal{W}$ is complete, a valuation contains a chart of $\mathcal{Z}$ if and only if it lies outside $\operatorname{cl}_{\mathcal{W}}(F)$. By (1), $\operatorname{cl}_{\mathcal{U}}(\Phi) \subseteq F \subseteq \operatorname{cl}_{\mathcal{W}}(F)$, so no valuation in $\operatorname{cl}_{\mathcal{U}}(\Phi)$ contains a chart of $\mathcal{Z}$. Lemma 12.15.18, applied to $\mathcal{U} \sqsubseteq \mathcal{Y}$, $\mathcal{Z}$ and $\Phi$, gives a $\mathcal{U}$-admissible ideal sheaf $\mathfrak{a}$ on $\mathcal{Y}$ such that no valuation in $\operatorname{cl}_{\mathcal{Y}'}(\Phi)$ contains a chart of $\mathcal{Z}$, where $\mathcal{Y}' = \operatorname{Bl}_{\mathfrak{a}} \mathcal{Y}$. So $\operatorname{cl}_{\mathcal{Y}'}(\Phi) \subseteq \operatorname{cl}_{\mathcal{W}}(F)$.

It remains to show $\operatorname{cl}_{\mathcal{Y}'}(F) \subseteq \operatorname{cl}_{\mathcal{Y}'}(\Phi)$. By Proposition 12.15.9, parts 2 and 5, $\operatorname{ZR}_{\mathcal{Y}'} = \operatorname{ZR}_{\mathcal{Y}}$ and $\mathcal{U} \sqsubseteq \mathcal{Y}'$. Each element of $F \cap \operatorname{ZR}_{\mathcal{Y}'}$ lies in $\operatorname{ZR}_{\mathcal{U}}$, and by (1) and Lemma 12.15.2, part 3, it lies in $\operatorname{cl}_{\mathcal{U}}(\Phi) \subseteq \operatorname{cl}_{\mathcal{Y}'}(\Phi)$. Lemma 12.15.2, part 2, gives $\operatorname{cl}_{\mathcal{Y}'}(F) \subseteq \operatorname{cl}_{\mathcal{Y}'}(\Phi)$. $\square$

**Lemma 12.15.25 (the closures have no common point).** Let $\mathcal{X} = \{A_1, \dots, A_n\}$ be a model, and put $F_i = \beta_{\mathcal{X}}(A_i)$. For each $i$ let $\mathcal{Y}_i$ be a complete model with $\{A_i\} \sqsubseteq \mathcal{Y}_i$ and $\mathcal{Y}_i \dashrightarrow \mathcal{X}$. Then for each $i$ there is an $\{A_i\}$-admissible ideal sheaf $\mathfrak{a}_i$ on $\mathcal{Y}_i$ such that, with $\mathcal{Y}_i' = \operatorname{Bl}_{\mathfrak{a}_i} \mathcal{Y}_i$,

$$\bigcap_{i=1}^n \operatorname{cl}_{\mathcal{Y}_i'}(F_i) = \emptyset.$$

Lean: in the namespace `Singularity.T8Nagata`, file `Singularity/Valuation/T8NagataSeparated.lean`. The form of Lemma 3.3 of Vojta is `exists_model_not_isInClosure_badLocus`. It gives one complete model $\mathcal{W}$ such that each valuation has a center on $\mathcal{W}$ outside the closure of some $F_i$. Then `exists_admissible_cover` and `exists_pieces_cover` give the form that the proof of Theorem 12.15.28 uses.

Status: proved here. It is the model form of Lemma 3.3 of Vojta.

*Proof.* Let $\mathcal{X}^* = J(\mathcal{Y}_1, \dots, \mathcal{Y}_n)$. It is a complete model that dominates each $\mathcal{Y}_i$ (Lemma 12.15.6), so $\mathcal{X}^* \dashrightarrow \mathcal{X}$ by Lemma 12.15.4, part 3. Put $Z_i = \operatorname{cl}_{\mathcal{X}^*}(F_i)$. By Corollary 12.15.15, part 3, there is a finite set $\Phi_i$ of nontrivial valuations with $Z_i = \operatorname{cl}_{\mathcal{X}^*}(\Phi_i)$, and $Z_i \cap \operatorname{ZR}_{\mathcal{X}} = F_i$. Let $I_i = I_{\Phi_i}$ on $\mathcal{X}^*$, so that $Z(I_i) = Z_i$ (Lemma 12.15.13). Let $\Sigma = I_1 + \dots + I_n$. A valuation lies in $Z(\Sigma)$ if and only if it lies in each $Z(I_i)$, so $Z(\Sigma) = Z_1 \cap \dots \cap Z_n$. This set does not meet $\operatorname{ZR}_{\mathcal{X}}$, because $Z(\Sigma) \cap \operatorname{ZR}_{\mathcal{X}} = F_1 \cap \dots \cap F_n = \emptyset$. So $F_i \subseteq Z_i \setminus Z(\Sigma)$.

Let $\mathcal{X}^{**} = \operatorname{Bl}_\Sigma \mathcal{X}^*$. It is complete, it dominates $\mathcal{X}^*$, and so $\mathcal{X}^{**} \dashrightarrow \mathcal{X}$ (Lemma 12.15.4, part 3). By Lemma 12.15.10, part 2, and Lemma 12.15.2, part 2,

$$\bigcap_{i=1}^n \operatorname{cl}_{\mathcal{X}^{**}}(F_i) \subseteq \bigcap_{i=1}^n \operatorname{cl}_{\mathcal{X}^{**}}(Z(I_i) \setminus Z(\Sigma)) = \emptyset.$$

For each $i$, Lemma 12.15.24, applied to $A_i$, $\mathcal{Y}_i$ and $\mathcal{W} = \mathcal{X}^{**}$, gives an $\{A_i\}$-admissible $\mathfrak{a}_i$ with $\operatorname{cl}_{\mathcal{Y}_i'}(F_i) \subseteq \operatorname{cl}_{\mathcal{X}^{**}}(F_i)$. So the intersection of the sets $\operatorname{cl}_{\mathcal{Y}_i'}(F_i)$ is empty. $\square$

In scheme language, $X^*$ is the closure of the diagonal image of the common open set in the product of the $Y_i$. The sets $Z_i$ meet only outside $X$, but they can meet. The blowup along the sum of their ideals makes their strict transforms disjoint, and Lemma 12.15.24 carries this back to each $Y_i$.

**Example 12.15.26 (two closures that meet).** Let $\mathcal{X} = \{A_1, A_2\}$ be the model of Example 12.15.12, with $A_1 = k[x, y, 1/x]$ and $A_2 = k[x, y, 1/y]$. Let $\mathcal{P}^2 = \mathcal{P}(\{1, x, y\}) = \{k[x, y], k[1/x, y/x], k[1/y, x/y]\}$, the projective plane. A valuation with a center on $\mathcal{X}$ contains $k[x, y]$, and $x$ or $y$ is a unit of its local ring, so $k[x, y]_\nu = (A_1)_\nu$ or $k[x, y]_\nu = (A_2)_\nu$. So $\mathcal{X} \sqsubseteq \mathcal{P}^2$. Take $\mathcal{Y}_1 = \mathcal{Y}_2 = \mathcal{P}^2$. Then $\{A_i\} \sqsubseteq \mathcal{Y}_i$ and $\mathcal{Y}_i \dashrightarrow \mathcal{X}$, as in Lemma 12.15.25.

The bad locus $F_1 = \beta_{\mathcal{X}}(A_1)$ is the set of the $\nu$ with $\nu(x) > 0 = \nu(y)$. Its closure in $\mathcal{P}^2$ is the closure of the valuation $\mu_1 = \operatorname{ord}_x$, the set of the valuations whose center lies on the line $x = 0$. In the same way, $\operatorname{cl}_{\mathcal{P}^2}(F_2)$ is the closure of $\mu_2 = \operatorname{ord}_y$. The two lines meet at the origin. The valuation $\nu_0$ of Example 12.15.12 has the center $(x, y)$ on $k[x, y]$, and $P_{\mu_1}(k[x, y]) = (x)$ and $P_{\mu_2}(k[x, y]) = (y)$ lie in $(x, y)$. So $\nu_0$ lies in both closures. It has no center on $\mathcal{X}$. So $\nu_0$ has a center on neither of the pieces $\mathcal{X} \cup (\mathcal{Y}_i \setminus \operatorname{cl}(F_i))$ of Lemma 12.15.27, and their gluing is not complete.

In the proof of Lemma 12.15.25, the model $\mathcal{X}^*$ has the local rings of $\mathcal{P}^2$, the sets $Z_1$ and $Z_2$ are the two lines, and $Z(\Sigma)$ is the origin. Blow up the origin. The blowup $\mathcal{Y}' = \operatorname{Bl}_{(x, y)} \mathcal{P}^2$ has the charts $k[x, y/x]$, $k[y, x/y]$, $k[1/x, y/x]$ and $k[1/y, x/y]$. Each chart contains $y/x$ or $x/y$. Now $\mu_1(y/x) = -1$ and $\mu_2(x/y) = -1$. So no chart of $\mathcal{Y}'$ lies in both $\mathcal{O}_{\mu_1}$ and $\mathcal{O}_{\mu_2}$. By Lemma 12.15.2, part 1, no valuation specializes both $\mu_1$ and $\mu_2$ on $\mathcal{Y}'$, and the two closures are disjoint. For example, $\nu_0$ has the center $(x)$ on $k[x, y/x]$, a point of the exceptional line. The chart $k[x, y/x]$ does not lie in $\mathcal{O}_{\mu_1}$, and $P_{\mu_2}(k[x, y/x]) = (y/x) \not\subseteq (x)$. So $\nu_0$ lies in neither closure.

### The pieces and the theorem

**Lemma 12.15.27 (the pieces).** Let $\mathcal{X}$ be a model, let $A \in \mathcal{X}$, and put $F = \beta_{\mathcal{X}}(A)$. Let $\mathcal{Y}$ be a model with $\{A\} \sqsubseteq \mathcal{Y}$ and $\mathcal{Y} \dashrightarrow \mathcal{X}$. Then there is a model $\mathcal{M}$ with $\mathcal{X} \sqsubseteq \mathcal{M}$ and

$$\operatorname{ZR}_{\mathcal{M}} = \operatorname{ZR}_{\mathcal{X}} \cup (\operatorname{ZR}_{\mathcal{Y}} \setminus \operatorname{cl}_{\mathcal{Y}}(F)).$$

Lean: `Singularity.T8Nagata.exists_piece`, with `exists_complementModel_isInClosure_badLocus` and `quasiDominates_complementModel`, in the file `Singularity/Valuation/T8NagataPieces.lean`.

Status: proved here.

*Proof.* By Corollary 12.15.15, part 3, applied to $\mathcal{V} = \mathcal{Y}$, there is a finite set $\Phi$ of nontrivial valuations with $\operatorname{cl}_{\mathcal{Y}}(F) = \operatorname{cl}_{\mathcal{Y}}(\Phi)$. Let $\mathcal{Y}^\circ$ be the complement of $Z(I_\Phi) = \operatorname{cl}_{\mathcal{Y}}(F)$ in $\mathcal{Y}$ (Lemma 12.15.13). Then $\mathcal{Y}^\circ \sqsubseteq \mathcal{Y}$ and $\operatorname{ZR}_{\mathcal{Y}^\circ} = \operatorname{ZR}_{\mathcal{Y}} \setminus \operatorname{cl}_{\mathcal{Y}}(F)$. By Lemma 12.15.4, part 2, $\mathcal{Y}^\circ \dashrightarrow \mathcal{X}$. We show $\mathcal{X} \dashrightarrow \mathcal{Y}^\circ$. Let $\nu \in \operatorname{ZR}_{\mathcal{X}} \cap \operatorname{ZR}_{\mathcal{Y}^\circ}$. Then $\nu \notin \operatorname{cl}_{\mathcal{Y}}(F)$, so $\nu \notin F$, and $A \subseteq \mathcal{O}_\nu$. So $\mathcal{O}_{\mathcal{X},\nu} = A_\nu = \mathcal{O}_{\mathcal{Y},\nu} = \mathcal{O}_{\mathcal{Y}^\circ,\nu}$, because $\{A\} \sqsubseteq \mathcal{Y}$ and $\mathcal{Y}^\circ \sqsubseteq \mathcal{Y}$. Lemma 12.15.4, part 5, shows that $\mathcal{M} = \mathcal{X} \cup \mathcal{Y}^\circ$ is a model with the stated set $\operatorname{ZR}$ and with $\mathcal{X} \sqsubseteq \mathcal{M}$. $\square$

In scheme language, $M$ is $X$ glued with $Y \setminus \overline{F}$ along the open set where both contain $\operatorname{Spec} A$. The quasi-domination $Y \dashrightarrow X$ is an isomorphism over $\operatorname{Spec} A$, and the closure of $F$ removes the points of $Y$ that lie over $X \setminus \operatorname{Spec} A$.

**Theorem 12.15.28 (the compactification theorem of Nagata).** Let $\mathcal{X}$ be a model of $K/k$. Then there is a complete model $\bar{\mathcal{X}}$ with $\mathcal{X} \subseteq \bar{\mathcal{X}}$ and $\mathcal{X} \sqsubseteq \bar{\mathcal{X}}$.

Lean: `Singularity.T8Nagata.nagataCompactification : Singularity.T8Completion.NagataCompactification k K`, in the file `Singularity/Valuation/T8NagataMain.lean` (tamnd/singularity-lean#938). It has no hypothesis on $k$ or $K$. The same file proves `Singularity.T8Nagata.nagataCompactification_of_glue`, which takes Corollary 2.5 and Proposition 2.8 of Vojta as hypotheses, in the forms of Corollaries 12.15.20 and 12.15.23.

Status: proved here. It is the theorem of Nagata for varieties over a field, in the language of models, and the case of Theorem 4.1 of Vojta over $S = \operatorname{Spec} k$ for integral schemes.

*Proof.* Let $\mathcal{X} = \{A_1, \dots, A_n\}$ and $F_i = \beta_{\mathcal{X}}(A_i)$.

1. By Corollary 12.15.20, for each $i$ there is a complete model $\mathcal{Y}_i$ with $\{A_i\} \sqsubseteq \mathcal{Y}_i$ and $\mathcal{Y}_i \dashrightarrow \mathcal{X}$.
2. By Lemma 12.15.25 there are $\{A_i\}$-admissible blowups $\mathcal{Y}_i'$ of $\mathcal{Y}_i$ with $\bigcap_i \operatorname{cl}_{\mathcal{Y}_i'}(F_i) = \emptyset$. Each $\mathcal{Y}_i'$ is complete, $\{A_i\} \sqsubseteq \mathcal{Y}_i'$ (Proposition 12.15.9, part 6), and $\mathcal{Y}_i' \dashrightarrow \mathcal{X}$ (Lemma 12.15.4, part 3).
3. By Lemma 12.15.27, for each $i$ there is a model $\mathcal{M}_i$ with $\mathcal{X} \sqsubseteq \mathcal{M}_i$ and $\operatorname{ZR}_{\mathcal{M}_i} \supseteq \operatorname{ZR}(K/k) \setminus \operatorname{cl}_{\mathcal{Y}_i'}(F_i)$.
4. By Corollary 12.15.23, applied to $\mathcal{U} = \mathcal{X}$ and the models $\mathcal{M}_i$, there is a model $\mathcal{M}$ with $\mathcal{X} \sqsubseteq \mathcal{M}$ and $\operatorname{ZR}_{\mathcal{M}} = \bigcup_i \operatorname{ZR}_{\mathcal{M}_i}$. This set contains $\operatorname{ZR}(K/k) \setminus \bigcap_i \operatorname{cl}_{\mathcal{Y}_i'}(F_i) = \operatorname{ZR}(K/k)$. So $\mathcal{M}$ is complete.
5. By Corollary 12.15.5, $\bar{\mathcal{X}} = \mathcal{X} \cup \mathcal{M}$ is a complete model with $\mathcal{X} \subseteq \bar{\mathcal{X}}$ and $\mathcal{X} \sqsubseteq \bar{\mathcal{X}}$. $\square$

The proof of Vojta starts with a cover of $X$ by dense open affine sets that are quasi-projective (Vojta, Lemma 3.1). In model language the charts $A_i$ are this cover, and each chart is affine and dense, so this step is empty. Vojta proves properness with the valuative criterion. In model language this is step 4: each valuation has a center on some piece.

**Remark 12.15.29 (what each step needs).** The proof uses three facts from outside this section.

1. *Noetherian rings.* Each chart is a finitely generated $k$-algebra, so it is Noetherian, and so is the compositum of two charts. The proof uses two facts on Noetherian rings: an ideal has finitely many minimal primes (Lemma 12.15.14), and an ideal contains a power of its radical (Lemma 12.15.16). These are the only places where finite generation enters, beyond the finiteness of the sets of generators.
2. *The theorem of Chevalley.* Each prime of a subring of $K$ that contains $k$ is the center of a valuation. Lemmas 12.15.14, 12.15.17 and 12.15.18 and Theorem 12.15.19 use it to turn a prime ideal into a valuation.
3. *Localization.* Localization commutes with finite intersections, and membership in a submodule is a local property (Lemmas 12.15.13, 12.15.17 and 12.15.18).

The proof needs no Proj construction, no coherent sheaf, no extension theorem for coherent sheaves and no gluing of schemes. It does not use that $k$ is perfect or algebraically closed, and it does not use the dimension of $K$. A blowup in this section is a finite set of charts $C[I(C)/g]$, and Proposition 12.15.9 shows that it is a model. The separation condition replaces the separatedness of each scheme in the proof of Vojta.

**Remark 12.15.30 (the Lean proof).** The Lean proof of box E9n has fourteen files. File L1 is `Singularity/Valuation/T8NagataQdom.lean` (pull request #857), and it proves Lemma 12.15.4 and Corollary 12.15.5. Files L2 to L13 are `T8NagataBlowup`, `T8NagataIdealOps`, `T8NagataClosed`, `T8NagataGeneric`, `T8NagataTwist`, `T8NagataExtend`, `T8NagataSeparate`, `T8NagataDeligne`, `T8NagataGlue`, `T8NagataSeparated`, `T8NagataPieces` and `T8NagataMain`, in `Singularity/Valuation/`. They prove the other statements of this section, as their Lean lines say. The last file, L14, is `Singularity/Valuation/T8BridgeNagataFree.lean`. It removes the hypothesis `NagataCompactificationFour p` from the Lean theorems of Section 12.14. For example, `Singularity.T8BridgeNagataFree.weakPrincipalizationModelBridge` replaces `Singularity.T8Bridge.weakPrincipalizationModelBridge_of_nagata`, and `Singularity.T8BridgeNagataFree.completeNormalCompletion` proves `CompleteNormalCompletion`. Files L13 and L14 are tamnd/singularity-lean#938. So the Lean assembly of Target T8 in `Singularity.T8BridgeNagataFree.patchFour_of_kernelsProj_allFields` has the two open kernels K1 and K2 as its only hypotheses. These are the old Lean forms of K1 and K2, which Section 12.9 compares with the kernels of this chapter. The faithful Lean forms are in `Singularity/Valuation/T8KernelsQP.lean` (Section 12.7).

### Exercises

1. In Example 12.15.12, show that $\beta_{\mathcal{X}}(A_1) = \operatorname{cl}_{\mathcal{X}}(\{\operatorname{ord}_x\})$ and $\beta_{\mathcal{X}}(A_2) = \operatorname{cl}_{\mathcal{X}}(\{\operatorname{ord}_y\})$. Compute the ideals of denominators $d_{A_2}(1/x)$ and $d_{A_1}(1/y)$ of Corollary 12.15.15, part 1. Show that $\nu_0$ lies in $\operatorname{cl}_{\mathcal{P}(T_1)}(\beta_{\mathcal{X}}(A_1))$. Hint: on $\mathcal{P}(T_1)$, both $\nu_0$ and $\operatorname{ord}_x$ have their centers on the chart $k[x, xy]$.
2. Let $E = k[x, y]$. For $\mathfrak{a} = (x)$ and $s = y/x^2$, check the hypothesis of Lemma 12.15.16 and find the least $N$ with $\mathfrak{a}^N s \subseteq E$. For $\mathfrak{a} = (x, y)$, show that each $s$ that satisfies the hypothesis lies in $E$, so that $N = 0$. Hint: for the second part, the primes of height 1 of $E$ do not contain $(x, y)$, and [Mat, Theorem 11.5].
3. Show that the hypothesis of Lemma 12.15.18 is necessary. Let $\nu \in \operatorname{cl}_{\mathcal{U}}(\Phi)$ contain a chart $D \in \mathcal{Z}$. Show that $\nu \in \operatorname{cl}_{\mathcal{X}'}(\Phi)$ for each $\mathcal{U}$-admissible tower $\mathcal{X}'$ over $\mathcal{X}$. Hint: Proposition 12.15.9, part 6, and Lemma 12.15.2, part 3.
4. Show that Theorem 12.15.19 needs the hypothesis $\mathcal{U} \sqsubseteq \mathcal{Y}$. Let $K = k(t)$, $\mathcal{U} = \mathcal{X} = \{k[t^2, t^3]\}$ and $\mathcal{Y} = \{k[t]\}$. Show that $\mathcal{U}$ is not open in $\mathcal{Y}$, and that no $\mathcal{U}$-admissible tower over $\mathcal{X}$ quasi-dominates $\mathcal{Y}$. Hint: a $\mathcal{U}$-admissible tower keeps the local ring of $k[t^2, t^3]$ at $\operatorname{ord}_t$, and this ring does not contain $t$.
5. Let $\mathcal{X}_1 = \mathcal{P}^2$ and let $\mathcal{X}_2 = \operatorname{Bl}_{(x, y)} \mathcal{P}^2$, as in Example 12.15.26, and let $\mathcal{U} = \{k[x, y, 1/x], k[x, y, 1/y]\}$. Show that $\mathcal{X}_2 \dashrightarrow \mathcal{X}_1$ and that $\mathcal{X}_1 \dashrightarrow \mathcal{X}_2$ fails. Show that $\mathcal{X}_2$ is a model as in Proposition 12.15.22 for $\mathcal{X}_1$ and $\mathcal{X}_2$. Hint: Lemma 12.15.4, part 1, and the valuation $\nu_0$.
6. In Lemma 12.15.21, let $\mathcal{N} = \mathcal{P}$. Show that the formula gives $\mathcal{O}_{\mathcal{N}',\nu} = \mathcal{O}_{\mathcal{P}',\nu}$ for each $\nu \in \operatorname{ZR}_{\mathcal{P}}$, so that $\mathcal{N}'$ and $\mathcal{P}'$ have the same local rings. Hint: Lemma 12.15.2, part 4, for $\mathcal{P}'$ over $\mathcal{P}$.
7. Let $K = k(x, y)$ and $\mathcal{X} = \{k[x, y, 1/x], k[x, y, 1/y], k[x, y, 1/(x + y - 1)]\}$. Show that $\mathcal{X}$ is a model with the same valuations and the same local rings as $\{k[x, y]\}$. Find a complete model that contains $\mathcal{X}$. Hint: the lines $x = 0$, $y = 0$ and $x + y = 1$ have no common point. Use $\mathcal{P}^2$ and Corollary 12.15.5.

### What this section does not prove

- It does not prove the relative form of the theorem of Nagata over a Noetherian base [Stacks, Tag 0F41], and it does not prove the statements of Vojta on schematic density. Section 12.14 derives the relative form for models from Theorem 12.15.28, in the paragraph after the proof of Proposition 12.14.11.
- It does not prove the theorem of Chevalley (Volume 3, Theorem 1.3.2) or the facts of [AM69] that it quotes.
- It does not give a projective compactification. A complete variety need not be projective, so Theorem 12.15.28 cannot give one in general.
- It does not prove the dictionary between models and varieties. It uses Propositions 12.14.3 and 12.14.5 only to read the statements in scheme language.

### Status

- Definitions 12.15.1, 12.15.3, 12.15.7 and 12.15.8 are definitions.
- Lemmas 12.15.2, 12.15.4, 12.15.6, 12.15.10, 12.15.11, 12.15.13, 12.15.14, 12.15.16, 12.15.17, 12.15.18, 12.15.21, 12.15.24, 12.15.25 and 12.15.27, Corollaries 12.15.5, 12.15.15, 12.15.20 and 12.15.23, Propositions 12.15.9 and 12.15.22, and Theorems 12.15.19 and 12.15.28 are proved here, given the theorem of Chevalley and the results of [AM69] and [Har] quoted in the proofs.
- Examples 12.15.12 and 12.15.26 are proved here.
- Theorem 12.15.28 is a known theorem, due to Nagata. The proof follows the proof of Vojta. The main changes are the model language and the use of the pole lemma in Theorem 12.15.19 in place of projective completions. We do not claim that they are new.
- In Lean, all the statements of this section with a Lean line are proved, with no sorry and no axiom. Lemma 12.15.4 and Corollary 12.15.5 are in file L1, `Singularity/Valuation/T8NagataQdom.lean` (pull request #857). Lemma 12.15.6, part 1, and parts 2, 3 and 5 of Definition 12.15.1 were in Lean before. Theorem 12.15.28 is `Singularity.T8Nagata.nagataCompactification`, with no hypothesis (tamnd/singularity-lean#938). The file `Singularity/Valuation/T8BridgeNagataFree.lean` removes `Singularity.T8Completion.NagataCompactification` as a named hypothesis from the Lean assembly of Target T8.

### Notes and references

The compactification theorem is due to Nagata, Imbedding of an abstract variety in a complete variety, J. Math. Kyoto Univ. 2 (1962), and A generalization of the imbedding problem of an abstract variety in a complete variety, J. Math. Kyoto Univ. 3 (1963). Deligne wrote notes with a proof by blowups, and B. Conrad wrote them out in Deligne's notes on Nagata compactifications, J. Ramanujan Math. Soc. 22 (2007). W. Lütkebohmert gave a proof in rigid geometry, On compactification of schemes, Manuscripta Math. 80 (1993). We follow P. Vojta, Nagata's embedding theorem, arXiv:0706.1907 (2007), which is based on the notes of Deligne. These sources are not in the list of sources of the handbook. We refer to Vojta by the numbers of his statements, for example (Vojta, Theorem 2.4). The models of Zariski are sets of local rings [ZS2, Chapter VI, Section 17].

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra (1969). Used: Corollary 3.4 (localization commutes with finite intersections), Proposition 3.8 (a local property), Proposition 3.11 (the primes of a localization), Theorem 7.13 and Proposition 4.6 (finitely many minimal primes), Proposition 7.14 (an ideal contains a power of its radical).
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Exercise 7.12 (strict transforms after a blowup along a sum), for Lemma 12.15.10, and Lemma 5.3 (sections with poles), for comparison with Lemma 12.15.16.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 11.5 (a normal Noetherian domain is the intersection of its localizations at the primes of height 1), in Exercise 2.
- [Stacks] The Stacks project. Used: Tag 0F41 (the compactification theorem of Nagata, relative form), for comparison.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II. Used: Chapter VI, Section 17 (models as sets of local rings), for comparison.
