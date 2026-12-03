---
title: Models, centers and joins
nodes: [SG000000C1, SG0000001J]
sources: [Har, ZS2, Zar40, Mat, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Models, centers and joins

This section sets up the global objects of Target T8. It defines models, centers and birational morphisms, and it proves that a center is unique on a separated model and exists on a proper model. It describes a birational morphism by the domination of local rings, and it compares models with the finite sets of affine charts of Zariski that the Lean work uses. Then it defines the join of two models, and it proves that the fundamental locus of a rational map from a normal model to a proper model has codimension at least 2. The valuative criteria of separatedness and properness are cited from Hartshorne. Each other step is proved here.

In this section $k$ is a field and $F/k$ is a function field. A valuation of $F/k$ is a valuation ring $\mathcal{O}_\nu$ of $F$ with $k \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu$ is its maximal ideal. We use one fact from Volume 3, Theorem 1.3.2 (Chevalley): each local subring $R$ of $F$ is dominated by a valuation ring of $F$. If $k \subseteq R$, this valuation ring is a valuation of $F/k$.

### Models and centers

**Definition 12.2.1 (models and birational morphisms).** A *model* of $F/k$ is an integral scheme $X$, separated and of finite type over $k$, together with an isomorphism of $k$-algebras from its function field $k(X)$ onto $F$. We identify $k(X)$ with $F$. Then each local ring $\mathcal{O}_{X,x}$ is a subring of $F$, and so is the ring of sections over each nonempty open set. An *affine model* of $F/k$ is a $k$-subalgebra $A \subseteq F$ of finite type with fraction field $F$. Then $\operatorname{Spec} A$ is a model of $F/k$. A *birational morphism* $f \colon Y \to X$ of models of $F/k$ is a morphism of $k$-schemes that maps the generic point of $Y$ to the generic point of $X$ and induces the identity of $F$.

A nonempty open subscheme of a model is a model. If $U = \operatorname{Spec} A$ is a nonempty affine open subset of a model $X$, then $A = \mathcal{O}_X(U)$ is an affine model, and for $x \in U$ with prime $P \subseteq A$ we have $\mathcal{O}_{X,x} = A_P$ inside $F$.

Let $f \colon Y \to X$ be a birational morphism and let $y \in Y$. The map of stalks $\mathcal{O}_{X, f(y)} \to \mathcal{O}_{Y, y}$, followed by the inclusion $\mathcal{O}_{Y,y} \subseteq F$, is the map to the stalk at the generic point, which is the inclusion $\mathcal{O}_{X,f(y)} \subseteq F$. So $\mathcal{O}_{X,f(y)} \subseteq \mathcal{O}_{Y,y}$, and the map of stalks is this inclusion. It is a local homomorphism, so $\mathfrak{m}_{Y,y} \cap \mathcal{O}_{X,f(y)} = \mathfrak{m}_{X,f(y)}$: the ring $\mathcal{O}_{Y,y}$ *dominates* $\mathcal{O}_{X,f(y)}$. Domination is transitive: if $R_3$ dominates $R_2$ and $R_2$ dominates $R_1$, then $\mathfrak{m}_3 \cap R_1 = \mathfrak{m}_3 \cap R_2 \cap R_1 = \mathfrak{m}_2 \cap R_1 = \mathfrak{m}_1$.

**Definition 12.2.2 (centers).** Let $X$ be a model of $F/k$ and let $\nu$ be a valuation of $F/k$. A point $x \in X$ is a *center* of $\nu$ on $X$ if $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$. We write $\operatorname{ZR}(F/k)$ for the set of the valuations of $F/k$, and $\operatorname{ZR}_X \subseteq \operatorname{ZR}(F/k)$ for the set of the valuations with a center on $X$.

The definition makes sense for an integral scheme of finite type over $k$ that is not separated, and Example 12.2.6 and Theorem 12.2.10 use it in this form. If $U$ is an open set of $X$ and $x \in U$, then $x$ is a center on $U$ if and only if it is a center on $X$, because $\mathcal{O}_{U,x} = \mathcal{O}_{X,x}$.

**Lemma 12.2.3 (centers on an affine model).** Let $A$ be an affine model of $F/k$ and let $\nu$ be a valuation of $F/k$. Then $\nu$ has a center on $\operatorname{Spec} A$ if and only if $A \subseteq \mathcal{O}_\nu$. In this case the center is unique, it is the prime $P = \mathfrak{m}_\nu \cap A$, and $A_P \subseteq \mathcal{O}_\nu$.

Lean: `Singularity.exists_center_iff`.

*Proof.* If $\nu$ has a center $Q$, then $A \subseteq A_Q \subseteq \mathcal{O}_\nu$. Conversely, let $A \subseteq \mathcal{O}_\nu$. The ideal $P = \mathfrak{m}_\nu \cap A$ is prime. Each $s \in A \setminus P$ is not in $\mathfrak{m}_\nu$, so it is a unit of $\mathcal{O}_\nu$, and $A_P \subseteq \mathcal{O}_\nu$. We have $P A_P \subseteq \mathfrak{m}_\nu$. Let $a/s \in A_P \cap \mathfrak{m}_\nu$ with $a \in A$ and $s \in A \setminus P$. Then $a = (a/s) s \in \mathfrak{m}_\nu \cap A = P$, so $a/s \in P A_P$. So $\mathfrak{m}_\nu \cap A_P = P A_P$, and $P$ is a center. If $Q$ is a center, then $\mathfrak{m}_\nu \cap A = (\mathfrak{m}_\nu \cap A_Q) \cap A = Q A_Q \cap A = Q$. So $Q = P$. $\square$

**Lemma 12.2.4 (two affine charts).** Let $X$ be a model of $F/k$, and let $U = \operatorname{Spec} A$ and $W = \operatorname{Spec} B$ be nonempty affine open subsets of $X$. Then $U \cap W$ is affine, and $U \cap W = \operatorname{Spec}(AB)$, where $AB \subseteq F$ is the subring generated by $A$ and $B$.

Lean: this statement is not in Lean.

*Proof.* Let $\Delta \colon X \to X \times_k X$ be the diagonal. It is a closed immersion, because $X$ is separated over $k$. As open subschemes, $U \cap W = \Delta^{-1}(U \times_k W)$, so $\Delta$ restricts to a closed immersion $U \cap W \to U \times_k W = \operatorname{Spec}(A \otimes_k B)$. So $U \cap W = \operatorname{Spec} C$, and $A \otimes_k B \to C$ is surjective. The set $U \cap W$ is open and nonempty, because $X$ is irreducible. So $C$ is a domain with $C \subseteq F$. The map $A \otimes_k B \to C$ is $a \otimes b \mapsto ab$, because the maps $A \to C$ and $B \to C$ are restrictions of sections, and the restriction maps of an integral scheme are compatible with the inclusions into $F$. The image of this map is $AB$, so $C = AB$. $\square$

**Proposition 12.2.5 (uniqueness of the center).** Let $X$ be a model of $F/k$ and let $\nu$ be a valuation of $F/k$. Then $\nu$ has at most one center on $X$.

Lean: `Singularity.Scheme.eq_of_isCenter`.

*Proof.* Let $x$ and $y$ be centers of $\nu$ on $X$. Choose affine open sets $U = \operatorname{Spec} A$ with $x \in U$ and $W = \operatorname{Spec} B$ with $y \in W$. Then $A \subseteq \mathcal{O}_{X,x} \subseteq \mathcal{O}_\nu$ and $B \subseteq \mathcal{O}_\nu$, so $AB \subseteq \mathcal{O}_\nu$. By Lemma 12.2.4 and Lemma 12.2.3, $\nu$ has a center $z$ on $U \cap W = \operatorname{Spec}(AB)$. Then $z$ and $x$ are centers of $\nu$ on $U$, and $U$ is affine, so $z = x$ by Lemma 12.2.3. In the same way $z = y$. So $x = y$. $\square$

**Example 12.2.6 (the doubled line).** Let $X$ be the affine line with the origin doubled: two copies of $\operatorname{Spec} k[t]$ glued along the open set $t \ne 0$ by the identity. It is integral and of finite type over $k$, with function field $k(t)$, and it is not separated. Let $\nu$ be the valuation with ring $k[t]_{(t)}$. The two origins $0_1$ and $0_2$ have the local ring $k[t]_{(t)}$, so both are centers of $\nu$. The proof of Proposition 12.2.5 fails at Lemma 12.2.4: the intersection of the two charts is $\operatorname{Spec} k[t, t^{-1}]$, while the ring generated by the two charts is $k[t]$.

### The valuative criteria and the existence of centers

**Theorem 12.2.7 (the valuative criteria).** Let $f \colon X \to Y$ be a morphism of finite type of schemes, with $X$ Noetherian. Let $R$ be a valuation ring with fraction field $K$, let $j \colon \operatorname{Spec} K \to \operatorname{Spec} R$ be the inclusion, and consider the commutative squares with $u \colon \operatorname{Spec} K \to X$, $v \colon \operatorname{Spec} R \to Y$ and $f \circ u = v \circ j$.

1. $f$ is separated if and only if, for each such $R$ and each such square, there is at most one morphism $h \colon \operatorname{Spec} R \to X$ with $h \circ j = u$ and $f \circ h = v$.
2. $f$ is proper if and only if, for each such $R$ and each such square, there is exactly one such $h$.

Lean: this theorem is not proved in this project.

Status: cited. [Har, Chapter II, Theorems 4.3 and 4.7].

We use the criteria through a dictionary between centers and morphisms. Let $X$ be a model of $F/k$, let $g \colon \operatorname{Spec} F \to X$ be the inclusion of the generic point, and let $\nu$ be a valuation of $F/k$. Let $h \colon \operatorname{Spec} \mathcal{O}_\nu \to X$ be a morphism of $k$-schemes with $h \circ j = g$. The only open set of $\operatorname{Spec} \mathcal{O}_\nu$ that contains the closed point is the whole space, so $h$ maps into each affine open $U = \operatorname{Spec} A$ that contains the image $x$ of the closed point. On $U$ the morphism $h$ is given by a ring map $A \to \mathcal{O}_\nu$, and $h \circ j = g$ says that $A \to \mathcal{O}_\nu \subseteq F$ is the inclusion. So $A \subseteq \mathcal{O}_\nu$, and $x = \mathfrak{m}_\nu \cap A$ is the center of $\nu$ on $U$, hence on $X$ (Lemma 12.2.3). Conversely, let $x$ be a center of $\nu$, and let $U = \operatorname{Spec} A$ be an affine open set with $x \in U$. Then $A \subseteq \mathcal{O}_\nu$, and the inclusion gives a morphism $h$ with $h \circ j = g$ that maps the closed point to $x$. Two such morphisms both map into $U$ and are both given by the inclusion $A \subseteq \mathcal{O}_\nu$, so they are equal. So:

*Dictionary.* The map $h \mapsto h(\text{closed point})$ is a bijection from the set of the $k$-morphisms $h \colon \operatorname{Spec} \mathcal{O}_\nu \to X$ with $h \circ j = g$ onto the set of the centers of $\nu$ on $X$.

The dictionary does not use that $X$ is separated.

**Proposition 12.2.8 (centers on proper models).** Let $\nu$ be a valuation of $F/k$.

1. Let $X$ be a model of $F/k$ that is proper over $k$. Then $\nu$ has exactly one center on $X$. So $\operatorname{ZR}_X = \operatorname{ZR}(F/k)$.
2. Let $f \colon X' \to X$ be a birational morphism of models. If $x'$ is a center of $\nu$ on $X'$, then $f(x')$ is the center of $\nu$ on $X$. So $\operatorname{ZR}_{X'} \subseteq \operatorname{ZR}_X$.
3. If in part 2 the morphism $f$ is proper, then $\operatorname{ZR}_{X'} = \operatorname{ZR}_X$.

Lean: part 1 is `Singularity.Scheme.existsUnique_isCenter`. Part 2, for the Zariski models of Definition 12.2.14, is `Singularity.T8Models.centerLocalRing_subset_of_modelDominates` and `Singularity.T8Models.hasCenterOn_of_modelDominates`.

*Proof.* Part 1. The valuation ring $\mathcal{O}_\nu$ contains $k$, so there is a morphism $v \colon \operatorname{Spec} \mathcal{O}_\nu \to \operatorname{Spec} k$, and $g \colon \operatorname{Spec} F \to X$ gives a commutative square for $X \to \operatorname{Spec} k$. The scheme $X$ is Noetherian and $X \to \operatorname{Spec} k$ is proper, so by Theorem 12.2.7 there is a morphism $h \colon \operatorname{Spec} \mathcal{O}_\nu \to X$ over $k$ with $h \circ j = g$. By the dictionary, $\nu$ has a center on $X$. It is unique by Proposition 12.2.5.

Part 2. The ring $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X',x'}$, and $\mathcal{O}_{X',x'}$ dominates $\mathcal{O}_{X,f(x')}$ (Definition 12.2.1). Domination is transitive, so $f(x')$ is a center of $\nu$ on $X$. It is the only center by Proposition 12.2.5.

Part 3. Let $x$ be the center of $\nu$ on $X$, and let $h \colon \operatorname{Spec} \mathcal{O}_\nu \to X$ be the morphism of the dictionary. Let $g' \colon \operatorname{Spec} F \to X'$ be the inclusion of the generic point. Then $f \circ g' = g = h \circ j$, because $f$ is birational. The scheme $X'$ is Noetherian and $f$ is proper, so by Theorem 12.2.7 there is $h' \colon \operatorname{Spec} \mathcal{O}_\nu \to X'$ with $h' \circ j = g'$ and $f \circ h' = h$. By the dictionary, $h'$ maps the closed point to a center of $\nu$ on $X'$. So $\operatorname{ZR}_X \subseteq \operatorname{ZR}_{X'}$, and part 2 gives the other inclusion. $\square$

**Example 12.2.9 (the valuation at infinity).** Let $F = k(t)$ and let $\nu$ be the valuation with ring $k[t^{-1}]_{(t^{-1})}$. Then $t \notin \mathcal{O}_\nu$, so $\nu$ has no center on $\mathbb{A}^1_k = \operatorname{Spec} k[t]$ (Lemma 12.2.3). On $\mathbb{P}^1_k$ its center is the point at infinity, the prime $(t^{-1})$ of the chart $\operatorname{Spec} k[t^{-1}]$. So $\mathbb{A}^1_k$ is not proper over $k$, by Proposition 12.2.8, part 1.

**Theorem 12.2.10 (separated and proper models by centers).** Let $X$ be an integral scheme of finite type over $k$ with function field $F$.

1. If $X$ is separated over $k$, then each valuation of $F/k$ has at most one center on $X$. If $X$ is proper over $k$, then each valuation of $F/k$ has exactly one center on $X$.
2. If each valuation of $F/k$ has at most one center on $X$, then $X$ is separated over $k$. If each valuation of $F/k$ has exactly one center on $X$, then $X$ is proper over $k$.

Lean: this statement is not in Lean.

Status: part 1 is proved here. Part 2 is cited: [Har, Chapter II, Exercise 4.5(c)], an exercise in Hartshorne. We did not write out its proof, and we use part 2 only in Proposition 12.2.15, part 3.

*Proof of part 1.* This is Proposition 12.2.5 and Proposition 12.2.8, part 1. $\square$

### Birational morphisms as domination

**Lemma 12.2.11 (agreement).** Let $Y$ and $X$ be models of $F/k$, and let $f, g \colon Y \to X$ be birational morphisms. Then $f = g$.

Lean: this statement is not in Lean.

*Proof.* Let $U = \operatorname{Spec} A$ be a nonempty affine open subset of $X$. The open set $f^{-1}(U) \cap g^{-1}(U)$ contains the generic point of $Y$, so it contains a nonempty affine open set $V = \operatorname{Spec} D$. On $V$ the morphisms $f$ and $g$ are given by ring maps $A \to D$. Followed by the injective map $D \subseteq F$, both maps are the inclusion $A \subseteq F$, because $f$ and $g$ are birational. So the two ring maps are equal, and $f|_V = g|_V$.

Now consider $(f, g) \colon Y \to X \times_k X$, and let $Z = (f, g)^{-1}(\Delta)$, the preimage of the diagonal. Since $X$ is separated, $\Delta$ is a closed subscheme, so $Z$ is a closed subscheme of $Y$, with an ideal sheaf $\mathcal{J}$. A morphism $T \to Y$ factors through $Z$ if and only if its composites with $f$ and $g$ are equal. So the inclusion $V \to Y$ factors through $Z$, and $\mathcal{J}|_V = 0$. Let $s$ be a section of $\mathcal{J}$ over an open set $W$. Its image in the stalk at the generic point $\eta$ of $Y$ is $0$, because $\eta \in V$. The map $\mathcal{O}_Y(W) \to \mathcal{O}_{Y,\eta} = F$ is injective, because $Y$ is integral. So $s = 0$. Hence $\mathcal{J} = 0$, $Z = Y$, and $f = g$. $\square$

**Lemma 12.2.12 (extension near a point).** Let $B$ be an affine model of $F/k$, let $Q$ be a prime of $B$, and let $A \subseteq B_Q$ be an affine model. Then there is $s \in B \setminus Q$ with $A \subseteq B_s$. The inclusion $A \subseteq B_s$ gives a birational morphism $D(s) \to \operatorname{Spec} A$ from an open neighborhood of $Q$ in $\operatorname{Spec} B$.

Lean: this statement is not in Lean.

*Proof.* Let $c_1, \dots, c_m$ generate $A$ over $k$. Write $c_i = b_i / s_i$ with $b_i \in B$ and $s_i \in B \setminus Q$, and put $s = s_1 \cdots s_m$. Then $s \notin Q$, and $c_i = b_i \prod_{j \ne i} s_j / s \in B_s$. So $A \subseteq B_s$. The ring $B_s$ is an affine model, $\operatorname{Spec} B_s = D(s)$, and the morphism given by the inclusion maps the generic point to the generic point and induces the identity of $F$. $\square$

**Proposition 12.2.13 (birational morphisms are domination).** Let $Y$ and $X$ be models of $F/k$.

1. There is a birational morphism $f \colon Y \to X$ if and only if, for each $y \in Y$, there is $x \in X$ such that $\mathcal{O}_{Y,y}$ dominates $\mathcal{O}_{X,x}$.
2. In this case $f$ is unique, and $f(y)$ is the only point $x$ with this property. If $\nu$ is a valuation of $F/k$ with center $y$ on $Y$, then the center of $\nu$ on $X$ is $f(y)$.

Lean: the set form is `Singularity.ModelDominates`. This statement is not in Lean.

*Proof.* Let $y \in Y$. First we show that there is at most one $x \in X$ such that $\mathcal{O}_{Y,y}$ dominates $\mathcal{O}_{X,x}$. By Volume 3, Theorem 1.3.2, a valuation ring $\mathcal{O}_\nu$ of $F$ dominates $\mathcal{O}_{Y,y}$, and it contains $k$. If $\mathcal{O}_{Y,y}$ dominates $\mathcal{O}_{X,x}$ and $\mathcal{O}_{X,x'}$, then $\mathcal{O}_\nu$ dominates both, by transitivity. So $x$ and $x'$ are centers of $\nu$ on $X$, and $x = x'$ by Proposition 12.2.5.

If $f$ is a birational morphism, then $\mathcal{O}_{Y,y}$ dominates $\mathcal{O}_{X,f(y)}$ (Definition 12.2.1). This proves one direction of part 1, and that $f(y)$ is the only point with the property.

Conversely, assume the condition. Let $y \in Y$, and let $x$ be the point with $\mathcal{O}_{Y,y}$ dominating $\mathcal{O}_{X,x}$. Choose affine open sets $\operatorname{Spec} A \ni x$ of $X$ and $\operatorname{Spec} B \ni y$ of $Y$, and let $Q \subseteq B$ be the prime of $y$. Then $A \subseteq \mathcal{O}_{X,x} \subseteq \mathcal{O}_{Y,y} = B_Q$. Lemma 12.2.12 gives an open neighborhood $Y_y = D(s)$ of $y$ and a birational morphism $f_y \colon Y_y \to \operatorname{Spec} A \subseteq X$. The open sets $Y_y$ cover $Y$. On $Y_y \cap Y_{y'}$, which is a model, $f_y$ and $f_{y'}$ are birational morphisms to $X$, so they are equal by Lemma 12.2.11. So the morphisms $f_y$ glue to a birational morphism $f \colon Y \to X$. This proves part 1.

Part 2. The uniqueness of $f$ is Lemma 12.2.11. The first claim on $f(y)$ was proved above. If $\nu$ has center $y$ on $Y$, then $\mathcal{O}_\nu$ dominates $\mathcal{O}_{Y,y}$, which dominates $\mathcal{O}_{X,f(y)}$. So $f(y)$ is the center of $\nu$ on $X$. $\square$

### Zariski models

Zariski defined a model of a function field as a set of local rings [Zar40], [ZS2, Chapter VI, Section 17]. The Lean work uses a form of his definition by finite sets of affine charts, in the files `Singularity/Statements/Fundamental.lean` and `Singularity/Valuation/T8Statements.lean`. We compare it with Definition 12.2.1.

For an affine model $A$ and a valuation $\nu$ with $A \subseteq \mathcal{O}_\nu$, we write $A_\nu = A_{\mathfrak{m}_\nu \cap A}$, the local ring of the center of $\nu$ on $\operatorname{Spec} A$ (Lemma 12.2.3). The Lean name of this ring is `Singularity.centerLocalRing`.

**Definition 12.2.14 (Zariski models).** A *Zariski model* of $F/k$ is a finite set $M$ of affine models of $F/k$ with this *separation condition*: if $A, A' \in M$ and $\nu$ is a valuation of $F/k$ with $A \subseteq \mathcal{O}_\nu$ and $A' \subseteq \mathcal{O}_\nu$, then $A \subseteq A'_\nu$. The *points* of $M$ are the local rings $A_P$ with $A \in M$ and $P$ a prime of $A$. A valuation $\nu$ has a *center* on $M$ if $\mathcal{O}_\nu$ contains some $A \in M$. The model $M$ is *complete* if each valuation of $F/k$ has a center on $M$, and *normal* if each $A \in M$ is integrally closed. A valuation $\nu$ has a *regular center* on $M$ if $A_\nu$ is a regular local ring for some $A \in M$ with $A \subseteq \mathcal{O}_\nu$.

Under the separation condition, the ring $A_\nu$ does not depend on the chart: if $A, A' \in M$ both lie in $\mathcal{O}_\nu$, then $A_\nu = A'_\nu$. Indeed, $A \subseteq A'_\nu$. An element $s \in A \setminus \mathfrak{m}_\nu$ lies in $A'_\nu$ and not in $\mathfrak{m}_\nu \cap A'_\nu$, which is the maximal ideal of $A'_\nu$ (Lemma 12.2.3). So $s$ is a unit of $A'_\nu$, and $A_\nu \subseteq A'_\nu$. By symmetry the two rings are equal.

Lean: `Singularity.T8Models.centerLocalRing_eq_of_isModel`, for the models `Singularity.T8Statements.IsModel`, which are also asked to be nonempty.

**Proposition 12.2.15 (models and Zariski models).** Let $X$ be a model of $F/k$, let $U_i = \operatorname{Spec} A_i$, for $i = 1, \dots, m$, be nonempty affine open sets that cover $X$, and let $M = \{A_1, \dots, A_m\}$.

1. $M$ is a Zariski model.
2. The map $x \mapsto \mathcal{O}_{X,x}$ is a bijection from $X$ onto the set of the points of $M$.
3. $\operatorname{ZR}_X$ is the set of the valuations with a center on $M$, and $X$ is proper over $k$ if and only if $M$ is complete.
4. $X$ is normal if and only if $M$ is normal.
5. A valuation has a regular center on $X$ if and only if it has a regular center on $M$.

Lean: the complete normal form is `Singularity.IsCompleteNormalModel`, and part 5 is `Singularity.HasRegularCenterOn`. The file `Singularity/Valuation/T8SchemeCharts.lean` (pull request #833) proves the parts that the bridge of Section 12.14 needs. There $X$ is an integral scheme over $k$, with its function field identified with $F$. Part 1 is `Singularity.T8SchemeCharts.isModel_schemeModel_of_isFiniteAffineCover`, for $X$ separated and locally of finite type over $k$. For part 2, `localRings_schemeModel` says that the points of $M$ are the local rings of $X$, and `stalkSubalgebra_injective` says that two distinct points of $X$ have distinct local rings. For part 3, `isCompleteModel_schemeModel_of_isProper` says that $M$ is complete if $X$ is proper over $k$. For part 4, `isNormalModel_schemeModel` says that $M$ is normal if $X$ is normal. For part 5, `isRegularModel_schemeModel` says that $M$ is regular if $X$ is regular. The other directions and the first claim of part 3 are not in Lean.

Status: proved here, except that part 3 uses Theorem 12.2.10, part 2, which is cited, for the direction from complete to proper.

*Proof.* Part 1. Let $\nu$ be a valuation with $A_i, A_j \subseteq \mathcal{O}_\nu$. By Lemma 12.2.3, $\nu$ has a center $x_i \in U_i$ and a center $x_j \in U_j$, and both are centers on $X$. By Proposition 12.2.5, $x_i = x_j = x$. So $(A_i)_\nu = \mathcal{O}_{X,x} = (A_j)_\nu$, and $A_i \subseteq (A_j)_\nu$.

Part 2. The points of $M$ are the rings $(A_i)_P = \mathcal{O}_{X,x}$ for $x \in U_i$ with prime $P$, so the map is surjective. Let $\mathcal{O}_{X,x} = \mathcal{O}_{X,y}$. A valuation of $F/k$ dominates this ring (Volume 3, Theorem 1.3.2), so $x$ and $y$ are centers of it, and $x = y$ by Proposition 12.2.5.

Part 3. A valuation has a center on $X$ if and only if it has a center on some $U_i$, that is, if and only if $A_i \subseteq \mathcal{O}_\nu$ for some $i$ (Lemma 12.2.3). If $X$ is proper, Proposition 12.2.8 shows that $M$ is complete. If $M$ is complete, each valuation has a center on $X$, and exactly one by Proposition 12.2.5, so $X$ is proper by Theorem 12.2.10, part 2.

Part 4. $X$ is normal if and only if each $A_i$ is integrally closed, because normality is a local property [AM69, Proposition 5.13] and the localizations of an integrally closed domain are integrally closed [AM69, Proposition 5.12].

Part 5. If $x$ is the center of $\nu$ on $X$ and $x \in U_i$, then $\mathcal{O}_{X,x} = (A_i)_\nu$. $\square$

Each Zariski model arises in this way from a model, unique up to a unique isomorphism over $F$: one glues the schemes $\operatorname{Spec} A$ for $A \in M$. We do not use this direction, and we cite it: [ZS2, Chapter VI, Section 17]. The separation condition is what makes the glued scheme separated.

**Example 12.2.16 (the projective line).** Let $F = k(x)$ and $M = \{k[x], k[x^{-1}]\}$. If both charts lie in $\mathcal{O}_\nu$, then $x$ and $x^{-1}$ lie in $\mathcal{O}_\nu$, so $x$ is a unit of $\mathcal{O}_\nu$. Then $x \notin \mathfrak{m}_\nu \cap k[x]$, so $x^{-1} \in k[x]_\nu$, and $k[x^{-1}] \subseteq k[x]_\nu$. So the separation condition holds. For each $\nu$, either $x \in \mathcal{O}_\nu$ or $x^{-1} \in \mathcal{O}_\nu$, so $M$ is complete. Both charts are principal ideal domains, so $M$ is normal. This is the Zariski model of $\mathbb{P}^1_k$.

**Remark 12.2.17 (the Lean definitions).** `Singularity.IsCompleteNormalModel` asks that $M$ is finite, that each member is an integrally closed affine model, that $M$ is complete, and the separation condition of Definition 12.2.14. `Singularity.ModelDominates W M` asks that for each chart $B \in W$ and each $\nu$ with $B \subseteq \mathcal{O}_\nu$, some chart of $M$ lies in $B_\nu$. Each point $B_Q$ of $W$ is $B_\nu$ for some $\nu$ (Volume 3, Theorem 1.3.2), and if $A \subseteq B_Q$, then $B_Q$ dominates $A_{P}$ with $P = \mathfrak{m}_{B_Q} \cap A$. So, by Proposition 12.2.13, `ModelDominates W M` says that there is a birational morphism from the model of $W$ to the model of $M$. The set form loses the schemes that are not separated: the two charts of the doubled line of Example 12.2.6 are the same subring $k[t]$ of $k(t)$, so they give the Zariski model $\{k[t]\}$, which is the affine line.

### The join

**Definition 12.2.18 (the join).** Let $X_1$ and $X_2$ be models of $F/k$. Let $S$ be either $\operatorname{Spec} k$ or a model of $F/k$ with birational morphisms $g_i \colon X_i \to S$. The inclusions of the generic points give a morphism $\operatorname{Spec} F \to X_1 \times_S X_2$, because $g_1$ and $g_2$ induce the identity of $F$. Let $\eta$ be its image. The *join* of $X_1$ and $X_2$ over $S$ is the closure $J$ of $\eta$ in $X_1 \times_S X_2$, with the reduced structure, together with the two projections $p_i \colon J \to X_i$.

**Proposition 12.2.19 (properties of the join).** In Definition 12.2.18:

1. $J$ is a model of $F/k$, and $p_1$ and $p_2$ are birational morphisms.
2. Let $U_i = \operatorname{Spec} A_i$ be nonempty affine open subsets of $X_i$. Then $J \cap (U_1 \times_S U_2) = p_1^{-1}(U_1) \cap p_2^{-1}(U_2)$ is affine, and it is $\operatorname{Spec}(A_1 A_2)$. The projections are given by the inclusions $A_i \subseteq A_1 A_2$.
3. If $X_2 \to S$ is proper, then $p_1$ is proper. If $X_2 \to S$ is projective, then $p_1$ is projective.
4. $\operatorname{ZR}_J = \operatorname{ZR}_{X_1} \cap \operatorname{ZR}_{X_2}$. For $\nu \in \operatorname{ZR}_J$ the center of $\nu$ on $J$ maps to the center of $\nu$ on $X_i$ by $p_i$.

Lean: for the models of Zariski, the join is `Singularity.T8Join.join`. Its charts are the rings $A_1 A_2$ of part 2. Part 1 is `Singularity.T8Join.isModel_join`, `Singularity.T8Join.modelDominates_join_left` and `Singularity.T8Join.modelDominates_join_right`. Part 3 for proper morphisms is `Singularity.T8Join.isProperBirational_join_left` and `Singularity.T8Join.isProperBirational_join_right`. The first claim of part 4 is `Singularity.T8Join.hasCenterOn_join_iff`. These are proved (box B4 of tamnd/singularity-lean#686). The projective case of part 3 is not in Lean.

*Proof.* Part 2. The morphism $U_1 \times_S U_2 \to U_1 \times_k U_2$ is a base change of the diagonal $S \to S \times_k S$, which is a closed immersion because $S$ is separated. (If $S = \operatorname{Spec} k$, it is the identity.) So $U_1 \times_S U_2 = \operatorname{Spec} R$ with $R$ a quotient of $A_1 \otimes_k A_2$. The point $\eta$ lies in this open set, and it corresponds to the map $R \to F$ induced by $a_1 \otimes a_2 \mapsto a_1 a_2$. Its kernel $\mathfrak{q}$ is the prime of $\eta$, and its image is $A_1 A_2$. The closure of $\eta$ in $\operatorname{Spec} R$ with the reduced structure is $\operatorname{Spec}(R/\mathfrak{q}) = \operatorname{Spec}(A_1 A_2)$. The closure of a point, intersected with an open set that contains the point, is the closure in that open set, and the reduced structure is compatible with restriction to open sets. This gives part 2.

Part 1. The scheme $J$ is the closure of a point with the reduced structure, so it is integral. The morphism $X_1 \times_S X_2 \to X_1 \times_k X_2$ is a closed immersion, as in part 2, and $X_1 \times_k X_2$ is separated and of finite type over $k$. So $J$ is separated and of finite type over $k$. By part 2 the function field of $J$ is the fraction field of $A_1 A_2$, which is $F$, because $A_1 \subseteq A_1 A_2 \subseteq F$. The projections are given on these charts by the inclusions $A_i \subseteq A_1 A_2$, so they are birational.

Part 3. The projection $X_1 \times_S X_2 \to X_1$ is a base change of $X_2 \to S$, so it is proper, or projective, if $X_2 \to S$ is. The inclusion $J \to X_1 \times_S X_2$ is a closed immersion. A closed immersion followed by a proper morphism is proper. If $X_1 \times_S X_2$ is a closed subscheme of $\mathbb{P}^n_{X_1}$, then so is $J$, so $p_1$ is projective.

Part 4. By Proposition 12.2.13, part 2, if $\nu$ has a center $z$ on $J$, then $p_i(z)$ is its center on $X_i$. So $\operatorname{ZR}_J \subseteq \operatorname{ZR}_{X_1} \cap \operatorname{ZR}_{X_2}$. Conversely, let $\nu$ have centers $x_i \in U_i = \operatorname{Spec} A_i$. Then $A_1, A_2 \subseteq \mathcal{O}_\nu$, so $A_1 A_2 \subseteq \mathcal{O}_\nu$, and $\nu$ has a center on $\operatorname{Spec}(A_1 A_2) \subseteq J$ by Lemma 12.2.3 and part 2. $\square$

**Lemma 12.2.20 (the graph).** In Definition 12.2.18, assume that there is a birational morphism $f \colon X_1 \to X_2$ with $g_2 \circ f = g_1$. Then $p_1 \colon J \to X_1$ is an isomorphism, and its inverse is the graph $\Gamma_f = (\mathrm{id}, f) \colon X_1 \to X_1 \times_S X_2$.

Lean: this statement is not in Lean.

*Proof.* The graph $\Gamma_f$ is the base change of the diagonal $X_2 \to X_2 \times_S X_2$ by $f \times \mathrm{id} \colon X_1 \times_S X_2 \to X_2 \times_S X_2$. The diagonal is a closed immersion, because $X_2$ is separated over $k$ and hence over $S$. So $\Gamma_f$ is a closed immersion. Its image is irreducible and closed, and it contains $\Gamma_f(\eta_1) = \eta$, where $\eta_1$ is the generic point of $X_1$. Since $\Gamma_f$ is a homeomorphism onto its image, the image is the closure of $\eta$. The scheme $X_1$ is reduced, so the closed subscheme $\Gamma_f(X_1)$ is reduced. So $\Gamma_f(X_1) = J$ as closed subschemes, $\Gamma_f$ is an isomorphism from $X_1$ onto $J$, and $p_1 \circ \Gamma_f = \mathrm{id}$. $\square$

**Example 12.2.21 (the join of the two charts of the projective line).** Let $F = k(x)$, $X_1 = \operatorname{Spec} k[x]$, $X_2 = \operatorname{Spec} k[x^{-1}]$ and $S = \operatorname{Spec} k$. Write $X_1 \times_k X_2 = \operatorname{Spec} k[x, y]$, where $y$ is the coordinate of $X_2$. The map $k[x, y] \to F$ sends $y$ to $x^{-1}$. Its kernel is $(xy - 1)$, and its image is $k[x, x^{-1}]$. So the join is the hyperbola $xy = 1$, which is $\mathbb{G}_{m,k}$. In agreement with Proposition 12.2.19, part 4, its valuations are those with $x$ and $x^{-1}$ in $\mathcal{O}_\nu$, that is, with $\nu(x) = 0$.

**Example 12.2.22 (a join that is not regular over a regular point).** Let $F = k(x, y)$ and $S = \mathbb{A}^2_k$. Let $X_1 = \operatorname{Bl}_O S$ and $X_2 = \operatorname{Bl}_{(x, y^3)} S$, and let $J$ be their join over $S$. Take the chart $A_1 = k[y, r]$ of $X_1$, with $r = x/y$. It is a polynomial ring, so it is regular. Take the chart $A_2 = k[x, y, t]$ of $X_2$, with $t = y^3/x$. In $F$ we have $x = ry$ and $t = y^2/r$. So $A_1 A_2 = k[y, r, y^2/r]$. Put $a = r$, $b = y^2/r$ and $c = y$. Then $c^2 = ab$, and the map $k[a, b, c]/(c^2 - ab) \to A_1 A_2$ is surjective. Both rings are domains of dimension 2, so the kernel is a prime of height 0, and the map is an isomorphism. So the chart $\operatorname{Spec}(A_1 A_2)$ of $J$ is the quadric cone of Example 12.1.5, with one singular point $\gamma$, the origin. The point $\gamma$ maps to the origin of $\operatorname{Spec} k[y, r]$, which is a regular point of $X_1$. So $J$ is not regular over $\operatorname{Reg}(X_1)$. This is the local part of Example 2.9.13.

### The fundamental locus

Let $Y$ and $X$ be models of $F/k$. The identity of $F$ is a birational map $\varphi \colon Y \dashrightarrow X$. Its *domain of definition* is the set $\operatorname{dom}(\varphi)$ of the points $y \in Y$ such that $\mathcal{O}_{Y,y}$ dominates $\mathcal{O}_{X,x}$ for some $x \in X$. Its *fundamental locus* is $\Phi = Y \setminus \operatorname{dom}(\varphi)$.

**Lemma 12.2.23 (the domain of definition).** The set $\operatorname{dom}(\varphi)$ is open in $Y$ and contains the generic point. There is a unique birational morphism $\operatorname{dom}(\varphi) \to X$. If $V \subseteq Y$ is a nonempty open set with a birational morphism $V \to X$, then $V \subseteq \operatorname{dom}(\varphi)$. So $\Phi$ is the complement of the largest open set on which $\varphi$ is a morphism, as in Definition 3.24.10.

Lean: this statement is not in Lean. A related form for the models of Zariski is the named Prop `Singularity.T8Reductions.ModelRestriction`. Box E8 takes it as a hypothesis. Box E9 (tamnd/singularity-lean#761) proves it with no hypothesis, as `Singularity.T8Completion.modelRestriction`.

*Proof.* The local ring of $Y$ at the generic point is $F$, and it dominates $F = \mathcal{O}_{X,\xi}$, where $\xi$ is the generic point of $X$. Let $y \in \operatorname{dom}(\varphi)$, with $\mathcal{O}_{Y,y}$ dominating $\mathcal{O}_{X,x}$. As in the proof of Proposition 12.2.13, Lemma 12.2.12 gives an open neighborhood $D(s)$ of $y$ and a birational morphism $D(s) \to X$. For $y' \in D(s)$ the ring $\mathcal{O}_{Y,y'}$ dominates the local ring of $X$ at the image of $y'$ (Definition 12.2.1). So $D(s) \subseteq \operatorname{dom}(\varphi)$, and $\operatorname{dom}(\varphi)$ is open. It is a model, and each of its local rings dominates a local ring of $X$, so Proposition 12.2.13 gives the unique birational morphism. If $V$ has a birational morphism to $X$, each local ring of $V$ dominates a local ring of $X$ by Definition 12.2.1, so $V \subseteq \operatorname{dom}(\varphi)$. $\square$

**Theorem 12.2.24 (the fundamental locus has codimension at least 2).** Let $Y$ and $X$ be models of $F/k$, with $Y$ normal. Assume that $X$ is proper over $k$, or more generally that there are a model $S$ and birational morphisms $Y \to S$ and $X \to S$ with $X \to S$ proper. Let $\Phi$ be the fundamental locus of $\varphi \colon Y \dashrightarrow X$. Then $\dim \mathcal{O}_{Y,y} \ge 2$ for each $y \in \Phi$. So each irreducible component of $\Phi$ has dimension at most $\dim Y - 2$.

Node: SG000000C1 · Lean: `Singularity.T8FundamentalLocus.not_isInFundamentalLocus_of_ringKrullDim_le_one`

Lean: for the models of Zariski (box D1, tamnd/singularity-lean#756). The Lean file uses the names in the other order: the normal model $Y$ of the theorem is `X` in Lean, and the model $X$ of the theorem is `Y` in Lean. The Lean model `X` is normal: each chart is integrally closed. The Lean model `Y` is complete in the valuative sense, `Singularity.T8FundamentalLocus.IsCompleteModel`: each valuation of $K/k$ has a center on it, and it need not be normal. This takes the place of the hypothesis that $X$ is proper. The theorem `Singularity.T8FundamentalLocus.isDefinedAt_of_ringKrullDim_le_one` says that the birational map is defined at the center of each valuation whose local ring on `X` has dimension at most 1. The theorem on the Node line says that a point of `X` whose local ring has dimension at most 1 is not in the fundamental locus, `Singularity.T8FundamentalLocus.IsInFundamentalLocus`. The proof follows the proof below. Its key step, a Noetherian local domain of dimension at most 1 that is integrally closed is a valuation ring, is `Singularity.T8FundamentalLocus.valuationRing_of_ringKrullDim_le_one`. The last sentence of the theorem, on the dimension of the components of $\Phi$, is not in Lean.

Status: proved here. The statement is classical, and we do not claim that it is new.

*Proof.* Let $y \in Y$ with $\dim \mathcal{O}_{Y,y} \le 1$. If $\dim \mathcal{O}_{Y,y} = 0$, then $y$ is the generic point, and it is in $\operatorname{dom}(\varphi)$ by Lemma 12.2.23. Let $\dim \mathcal{O}_{Y,y} = 1$. The ring $\mathcal{O}_{Y,y}$ is a Noetherian local domain of dimension 1, and it is integrally closed, because $Y$ is normal. So it is a discrete valuation ring (Volume 1, Theorem 1.4.2; [AM69, Proposition 9.2]). It contains $k$, so it is the ring $\mathcal{O}_\nu$ of a valuation $\nu$ of $F/k$, and $y$ is the center of $\nu$ on $Y$.

If $X$ is proper over $k$, then $\nu$ has a center $x$ on $X$ by Proposition 12.2.8, part 1. In the general case, $\nu$ has a center on $S$ by Proposition 12.2.8, part 2, applied to $Y \to S$, and then a center $x$ on $X$ by Proposition 12.2.8, part 3, applied to the proper birational morphism $X \to S$. In both cases $\mathcal{O}_{Y,y} = \mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$, so $y \in \operatorname{dom}(\varphi)$.

So $\dim \mathcal{O}_{Y,y} \ge 2$ for $y \in \Phi$. The set $\Phi$ is closed by Lemma 12.2.23. If $y$ is the generic point of a component of $\Phi$, then $\dim \overline{\{y\}} + \dim \mathcal{O}_{Y,y} = \dim Y$, because $Y$ is an integral scheme of finite type over a field [Har, Chapter II, Exercise 3.20]. So $\dim \overline{\{y\}} \le \dim Y - 2$. $\square$

The proof uses only that the local rings of $Y$ of dimension 1 are discrete valuation rings (Exercise 4).

**Example 12.2.25 (both hypotheses are necessary).** (1) Properness. Let $Y = \mathbb{A}^1_k = \operatorname{Spec} k[t]$ and $X = \mathbb{G}_{m,k} = \operatorname{Spec} k[t, t^{-1}]$. Each local ring of $X$ contains $t^{-1}$, and $t^{-1} \notin \mathcal{O}_{Y,0} = k[t]_{(t)}$. So $0 \in \Phi$, and $\Phi = \{0\}$, a point of codimension 1 on the normal curve $Y$.

(2) Normality. Let $Y = \operatorname{Spec} k[t^2, t^3]$, the cuspidal cubic, with function field $k(t)$, and let $X = \mathbb{P}^1_k$, which is proper. Let $O$ be the origin of $Y$, with the local ring $R = k[t^2, t^3]_{(t^2, t^3)}$. Suppose that $R$ dominates $\mathcal{O}_{X,x}$. Then $x$ is not the generic point, because $R \ne F$. So $\mathcal{O}_{X,x}$ is a discrete valuation ring, a valuation ring of $F$. A local ring that dominates a valuation ring $V$ is equal to $V$: if $a \in R \setminus V$, then $a^{-1} \in \mathfrak{m}_V \subseteq \mathfrak{m}_R$, and $1 = a \cdot a^{-1} \in \mathfrak{m}_R$, which is false. (This is the maximality of valuation rings in Volume 3, Theorem 1.3.2.) So $R = \mathcal{O}_{X,x}$ is integrally closed. But $t = t^3/t^2$ lies in the fraction field of $R$, and it is a root of the monic polynomial $T^2 - t^2$ with coefficients in $R$. Also $t \notin R$: if $t = a/s$ with $a, s \in k[t^2, t^3]$ and $s(0) \ne 0$, then $a = ts$ has the coefficient $s(0) \ne 0$ at $t$, while each element of $k[t^2, t^3]$ has the coefficient $0$ at $t$. This is a contradiction. So $O \in \Phi$, a point of codimension 1.

**Example 12.2.26 (the bound is attained).** Let $Y = \mathbb{A}^4_k = \operatorname{Spec} k[x, y, z, w]$, let $L = V(x, y)$, a plane, and let $X = \operatorname{Bl}_L Y$. Take $S = Y$, with $X \to S$ the blowup, which is projective and birational. The blowup is an isomorphism over $Y \setminus L$, so $Y \setminus L \subseteq \operatorname{dom}(\varphi)$. Let $q \in L$ be a point, with prime $Q \supseteq (x, y)$ of $k[x, y, z, w]$, and suppose that $R = \mathcal{O}_{Y,q}$ dominates $\mathcal{O}_{X,x'}$. The ideal $(x, y)\mathcal{O}_X$ is invertible on the blowup, so $(x, y)\mathcal{O}_{X,x'} = g \mathcal{O}_{X,x'}$ for some $g$, and then $(x, y) R = g R$. The element $g$ lies in $(x, y) R \subseteq \mathfrak{m}_R$. The ring $R$ is regular, so it is factorial [Mat, Theorem 20.3]. The elements $x$ and $y$ are prime in $k[x, y, z, w]$ and lie in $Q$, so they are prime in $R$. They are not associate in $R$: if $x = u y$ with $u$ a unit, then $x s = y a$ with $a \in k[x,y,z,w]$ and $s \notin Q$, so $y \mid s$ and $s \in Q$, which is false. A prime factor of $g$ divides $x$ and $y$, so it is associate to both. This is a contradiction. So $\Phi = L$, which has dimension 2 and codimension 2.

### Exercises

1. Let $F = k(x, y)$, and let $\nu$ be the valuation of $F/k$ with $\nu(x) = 1$ and $\nu(y) = \sqrt 2$ that is monomial in $x$ and $y$. Find its center on $\mathbb{A}^2_k$ and on $\operatorname{Bl}_O \mathbb{A}^2_k$. Hint: on the chart $k[x, y/x]$ we have $\nu(y/x) = \sqrt 2 - 1 > 0$, so the center is the origin of this chart. Show that the center on each iterated blowup of the center is a closed point.
2. Show that the join of a model $X$ with itself over $k$ is isomorphic to $X$. Hint: Lemma 12.2.20 with $f = \mathrm{id}$.
3. Let $F = k(u, v)$, $X_1 = \operatorname{Spec} k[u, v]$ and $X_2 = \operatorname{Spec} k[u^{-1}, v^{-1}]$. Show that the join over $k$ is $\operatorname{Spec} k[u, u^{-1}, v, v^{-1}]$, and that its valuations are those with $\nu(u) = \nu(v) = 0$.
4. Show that Theorem 12.2.24 holds if $Y$ is only assumed to be regular in codimension 1, that is, if each local ring of $Y$ of dimension 1 is a discrete valuation ring.
5. Let $Y = \mathbb{A}^2_k$ and $X = \operatorname{Bl}_O \mathbb{A}^2_k$. Show that $\Phi = \{O\}$. Hint: follow Example 12.2.26 with $L = O$.
6. In Lemma 12.2.4, show that the hypothesis that $X$ is separated is necessary, with Example 12.2.6.

### What this section does not prove

- It does not prove the valuative criteria (Theorem 12.2.7) or the converse in Theorem 12.2.10, part 2. Both are cited.
- It does not prove that each Zariski model comes from a model by gluing. This is cited and not used.
- It does not prove that the join of two regular models is regular. This is false (Example 12.2.22).
- It does not prove that the fundamental locus has codimension at least 3, or any bound that depends on the singularities of $X$.

### Status

- Lemmas 12.2.3, 12.2.4, 12.2.11, 12.2.12, 12.2.20 and 12.2.23, Propositions 12.2.5, 12.2.8, 12.2.13, 12.2.15 and 12.2.19, and Theorem 12.2.24 are proved here, with Proposition 12.2.15, part 3, depending on the cited Theorem 12.2.10, part 2. These are classical facts, and we do not claim that they are new.
- Theorem 12.2.7 and Theorem 12.2.10, part 2, are cited.
- The Lean names on the Lean lines are statements of the Lean work. Section 12.9 (the formal proof) records which of them are proved on the branch `main` of the Lean work.

### Notes and references

The language of models and centers is that of Zariski [Zar40] and of Zariski and Samuel [ZS2, Chapter VI]. The scheme language follows [Har, Chapter II, Section 4].

- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Chapter II, Theorems 4.3 and 4.7 (the valuative criteria), Exercise 4.5(c) (the converse), and Exercise 3.20 (the dimension formula).
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra, Volume II, Van Nostrand 1960. Used: Chapter VI, Section 17, for models as sets of local rings and the gluing of a Zariski model. We did not check the section number against the book; the Lean file cites the same place.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Cited only for the history.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 20.3, a regular local ring is factorial.
- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley 1969. Used: Propositions 5.12, 5.13 and 9.2.
