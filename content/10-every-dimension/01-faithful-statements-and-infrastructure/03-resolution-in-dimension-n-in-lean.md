---
title: "Resolution in dimension n in Lean"
nodes: [SG00000001, SG00000002, SG00000004, SG00000005, SG00000006]
sources: [Mathlib, EGA4, EGA4-7, Stacks, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Resolution in dimension n in Lean

This section reads the Lean statement `Singularity.ResolutionInDim p n` line by line and proves that it is faithful to Definition 0.1.1, in the sense of Definition 1.1.1. The statement and its vocabulary are in the files `Singularity/Statements/Main.lean` and `Singularity/Statements/Basic.lean`. Both files are pinned by hash (Section 1.4).

### The vocabulary

**Definition 1.3.1 (the vocabulary of the main statement).** Let $X$ be a scheme.

1. The *regular locus* $\operatorname{Reg}(X)$ is the set of points $x$ such that $\mathcal{O}_{X, x}$ is a regular local ring.
2. $X$ is *regular* if each local ring of $X$ is a regular local ring.
3. A morphism $\pi \colon Y \to X$ is a *resolution* if $Y$ is regular, $\pi$ is proper, there is an open set $U$ of $X$ with $U = \operatorname{Reg}(X)$ such that $\pi^{-1}(U) \to U$ is an isomorphism, and $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$.
4. Let $k$ be a field and let $f \colon X \to \operatorname{Spec} k$. Then $(X, f)$ is a *variety* over $k$ if $X$ is reduced and $f$ is locally of finite type, quasi-compact and separated.

Status: a definition.

Node: SG00000004 · Lean: `Singularity.IsResolution`

Part 1 is `Singularity.regularLocus`, part 2 is `Singularity.IsRegularScheme`, and part 4 is the class `Singularity.IsVariety`, with the fields `reduced`, `finiteType`, `quasiCompact` and `separated`. In part 3 the structure `Singularity.IsResolution` has the fields `regular`, `proper`, `isIso_over` and `dense` in this order.

**Definition 1.3.2 (the main statement).** Let $p$ and $n$ be natural numbers. `ResolutionInDim p n` is the proposition

```lean
∀ (k : Type u) [Field k] [CharP k p] (X : Scheme.{u}) (f : X ⟶ Spec (.of k)) [IsVariety X f],
  topologicalKrullDim X ≤ n → ∃ (Y : Scheme.{u}) (π : Y ⟶ X), IsResolution π
```

Status: a definition, in Lean.

Node: SG00000006 · Lean: `Singularity.ResolutionInDim`

### The line by line reading

We go through the checklist of Section 1.1.

1. Ground field. The field $k$ is any field with `CharP k p`. For a prime $p$ this says that $k$ has characteristic $p$. No perfectness is assumed, and the docstring says so. This matches Definition 0.1.1, which allows each field of characteristic $p$.
2. Objects. A variety is a reduced scheme with a morphism to $\operatorname{Spec} k$ that is locally of finite type, quasi-compact and separated. Locally of finite type and quasi-compact is of finite type [Har, Exercise II.3.3]. So a variety is a reduced separated scheme of finite type over $k$, as in Section 0.1. It need not be irreducible, and it may be empty.
3. Dimension. The bound is on `topologicalKrullDim X`, the Krull dimension of the space of $X$. For a scheme of finite type over a field this is the usual dimension, the maximum over the irreducible components of the transcendence degree of the function field (Proposition 1.3.4). The bound is "at most $n$", as in Definition 0.1.1.
4. Quantifier order. The resolution $Y$ and $\pi$ come after $k$, $X$ and $f$, so they may depend on all of them. Nothing is uniform in $X$.
5. Universes. The field and the schemes live in one universe `u`. The statement for one `u` is about the fields of that universe. The target G0 has a universe parameter, and Theorem 0.3.2 holds for each `u`. Definition 0.1.1 has no universes. The reading is: G0 in Lean is the family of statements `G0.{u}`, one for each `u`, and Definition 0.1.1 is their conjunction. A transfer between universes is not needed, because every proof in this project is uniform in `u`.
6. Existence or data. The conclusion is `∃ Y π, IsResolution π`, a proposition. It asserts that a resolution exists. It gives no choice of resolution, and it asks for no functoriality.
7. Degenerate cases. The empty scheme is a variety of dimension $-\infty$, and the identity resolves it. For $n = 0$ the statement is Proposition 1.1.4, part 1. For $p$ not a prime and not 0, no field has `CharP k p`, so the statement is true and empty. The targets quantify over primes only, so this case does not enter.

Two points need an argument. The Lean definition of a resolution does not say "birational", and it says "the regular locus is open". Proposition 1.3.3 shows that for a variety these two differences vanish.

### The faithfulness theorem

**Proposition 1.3.3 (the Lean resolution is the resolution of Definition 0.1.1).** Let $X$ be a variety over a field $k$ and let $\pi \colon Y \to X$ be a morphism of schemes. Then $\pi$ satisfies `IsResolution π` if and only if $\pi$ is a resolution in the sense of Definition 0.1.1: $\pi$ is proper and birational, $Y$ is regular, $\pi$ is an isomorphism over $\operatorname{Reg}(X)$, and $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$.

Status: proved here, given the openness of the regular locus. The openness is proved in Lean (`Singularity.regularLocus_isOpen_of_field`, Release 0.10.32), and it also follows from [EGA4-7, Scholie 7.8.3], because a scheme of finite type over a field is excellent. The proposition itself is not a Lean theorem, because Definition 0.1.1 is not a Lean object.

Node: SG00000004 · Lean: `Singularity.IsResolution`

Here "birational" means: there is a dense open set $V$ of $X$ such that $\pi$ is an isomorphism over $V$ and $\pi^{-1}(V)$ is dense in $Y$. For reduced schemes with finitely many irreducible components this implies that $\pi$ is birational in the sense of [Stacks, Tag 01RO]: $\pi$ gives a bijection of the generic points of the irreducible components, and an isomorphism of the local rings at these points.

*Proof.* The regular locus of $X$ is open: $X$ is locally of finite type over a field. It is dense: the local ring at a generic point of $X$ is a reduced local ring of dimension 0, so it is a field, and a field is a regular local ring. So $\operatorname{Reg}(X)$ is a dense open set.

Assume `IsResolution π`. Then $Y$ is regular and $\pi$ is proper. The field `isIso_over` gives an open $U = \operatorname{Reg}(X)$ such that $\pi$ is an isomorphism over $U$, and the field `dense` says that $\pi^{-1}(U)$ is dense in $Y$. With $V = U$ this shows that $\pi$ is birational. So $\pi$ is a resolution in the sense of Definition 0.1.1.

Conversely, assume that $\pi$ is a resolution in the sense of Definition 0.1.1. Then $Y$ is regular and $\pi$ is proper. The set $U = \operatorname{Reg}(X)$ is open, and $\pi$ is an isomorphism over it, which is the field `isIso_over`. The field `dense` is the density condition of Definition 0.1.1. $\square$

The proof shows that "birational" in Definition 0.1.1 follows from the other conditions. The Lean definition omits it for this reason. For a scheme $X$ whose regular locus is not open, no morphism satisfies `IsResolution`, because the field `isIso_over` asks for an open set equal to $\operatorname{Reg}(X)$. This cannot happen for a variety, and it does not happen for a quasi-excellent scheme, where the regular locus is open by definition.

**Proposition 1.3.4 (dimension).** Let $X$ be an integral scheme that is locally of finite type over a field $k$, with function field $K(X)$. Then $\dim X = \operatorname{trdeg}_k K(X)$. For a variety $X$ with irreducible components $X_1, \dots, X_c$, $\dim X = \max_i \operatorname{trdeg}_k K(X_i)$.

Status: the first claim is proved in Lean, in Release 0.10.32. The second claim is elementary from the first: the dimension of a noetherian space is the maximum of the dimensions of its irreducible components.

Lean: `Singularity.topologicalKrullDim_eq_toENat_trdeg`, for an integral scheme $X$ locally of finite type over $k$.

*Proof.* In the affine case $X = \operatorname{Spec} B$ the first claim is [Har, Theorem I.1.8A], and the general case is [Har, Exercise II.3.20]. A chain of irreducible closed subsets of $X$ lies in one irreducible component, which gives the second claim. $\square$

**Theorem 1.3.5 (the faithfulness of `ResolutionInDim`).** Let $p$ be a prime and let $n \ge 0$. Then `ResolutionInDim.{u} p n` holds if and only if $\mathrm{Res}(p, n)$ of Definition 0.1.1 holds for the fields of the universe `u`.

Status: proved here, given Propositions 1.3.3 and 1.3.4 and the dictionary of Section 1.1. Not a Lean theorem (Definition 1.1.1).

Lean: `Singularity.ResolutionInDim`, the left side.

*Proof.* The two statements quantify over the same fields (item 1 of the reading) and the same varieties (item 2). The dimension bounds agree by Proposition 1.3.4 (item 3). For each such variety, the two conclusions ask for the same morphisms by Proposition 1.3.3. Both conclusions are existence statements, with the resolution after the data (items 4 and 6). $\square$

### What the statement does not ask

The statement asks for no condition on $Y$ beyond regularity. $Y$ is automatically of finite type and separated over $k$, because $\pi$ is proper and $X$ is of finite type and separated over $k$. $Y$ is reduced, because a regular local ring is a domain. The statement asks for no normal crossings, no projectivity of $\pi$, no sequence of blowups, and no compatibility with étale maps. These are the variants of Section 0.2, and the plan puts them in G1.2.

### Examples

**Example 1.3.6 (the cusp in Lean terms).** Let $k$ be a field of characteristic $p$, let $X = V(y^2 - x^3) \subseteq \mathbb{A}^2_k$, and let $\pi \colon \mathbb{A}^1_k \to X$ be $t \mapsto (t^2, t^3)$. Then $X$ is a variety of dimension 1, $\pi$ is finite, hence proper, and $\mathbb{A}^1_k$ is regular. Over $X \setminus \{0\}$ the map $\pi$ is an isomorphism, with inverse $(x, y) \mapsto y/x$. So $X \setminus \{0\}$ is regular. The origin is not a regular point, in each characteristic: the local ring there has dimension 1, and its maximal ideal needs two generators, because $y^2 - x^3$ lies in the square of $(x, y)$. So $\operatorname{Reg}(X) = X \setminus \{0\}$, which is open. Its preimage $\mathbb{A}^1_k \setminus \{0\}$ is dense. So `IsResolution π` holds, in each characteristic.

**Example 1.3.7 (a regular variety that is not smooth).** Let $k = \mathbb{F}_p(t)$ and $X = V(y^p - x^{p+1} - t)$, as in Example 0.2.8. Then $X$ is regular and not smooth over $k$. The Lean statement uses regularity, so the identity of $X$ is a resolution (Proposition 1.1.2). Suppose a statement asked for $Y$ smooth over $k$ in place of $Y$ regular. Since $\operatorname{Reg}(X) = X$, a resolution of $X$ is an isomorphism over all of $X$, so $Y \cong X$, which is not smooth. So that statement would be false already in dimension 1.

### Exercises

1. Do [Har, Exercise II.3.3, part (a)]: a morphism is of finite type if and only if it is locally of finite type and quasi-compact.
2. Let $X$ be a noetherian scheme whose regular locus is not open. Show that `IsResolution π` fails for each $\pi$. Why is this harmless for `ResolutionInDim`?
3. Show that the reduced subscheme $X$ of $\mathbb{A}^2_k$ with the two components $\{y = 0\}$ and $\{x = 0, y = 1\}$ has dimension 1 in the sense of `topologicalKrullDim`, and write a resolution.
4. In Example 1.3.7, compute the partial derivatives of $y^p - x^{p+1} - t$ over $k$, find a closed point of $X$ where both vanish, and show that $X$ is regular at this point. So the Jacobian criterion over $k$ does not detect regularity over a field that is not perfect.
5. (L) Prove in Lean that if `ResolutionInDim p n` holds, then each regular variety of dimension at most $n$ over a field of characteristic $p$ has a resolution. Why is this exercise trivial?

### Status

- Definitions 1.3.1 and 1.3.2 are definitions, in Lean, in Release 0.10.32 of tamnd/singularity-lean.
- Proposition 1.3.3 is proved here, given the openness of the regular locus, which is in Lean.
- Proposition 1.3.4 is in Lean for integral schemes. The step to varieties is elementary.
- Theorem 1.3.5 is proved here. It is a claim on paper by its nature.
- Examples 1.3.6 and 1.3.7 are elementary.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. Used: `IsRegularLocalRing`, `topologicalKrullDim`, `IsProper` and the morphism properties.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: the morphism properties.
- [EGA4-7] A. Grothendieck, Éléments de géométrie algébrique IV, Section 7, Publ. Math. IHÉS 24 (1965). Used: Scholie 7.8.3, the regular locus of a scheme of finite type over a field is open.
- [Stacks] The Stacks project. Used: Tag 01RO, birational morphisms.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Theorem I.1.8A and Exercise II.3.20, the dimension of an integral scheme of finite type over a field; Exercise II.3.3, finite type is locally of finite type and quasi-compact.

The reading follows project note 10, Sections 1.2 and 1.3. Appendix A of the plan becomes Chapter 13 of this volume, and Section 13.5 gives the general procedure that this section applies to one statement.
