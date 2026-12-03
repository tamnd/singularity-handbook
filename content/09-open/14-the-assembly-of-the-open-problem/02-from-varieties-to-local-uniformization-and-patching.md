---
title: From varieties to local uniformization and patching
nodes: [SG0000001Y, SG0000001J]
sources: [Har, Mat, Lip78, CP08, CP09, CP19, Zar44, Cut09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## From varieties to local uniformization and patching

This section proves the reductions between varieties and valuations that the proof of Target T0 uses. A variety reduces to its irreducible components. A resolution of an integral variety is a regular modification. Resolution in dimension $n$ gives local uniformization in each transcendence degree $m \le n$. So $\mathrm{Res}(p, n)$ is equivalent to the two layers of Definition 14.1.2 together. At the end the section compares Target T8, which asks for a regular modification of one integral variety, with the patching statement $\mathrm{P}(p)$, which asks for a resolution of each variety. Each step that is a theorem has a complete proof here or an exact reference.

### Setting

The setting is the one of Section 14.1. In addition, $k$ is a field and $F/k$ is a function field. For an integral scheme $X$ we write $k(X)$ for its function field, that is, the local ring at the generic point. For a scheme $X$ locally of finite type over $k$, the set $\operatorname{Reg} X$ is open (Theorem 12.3.6).

**Definition 14.2.1 (models, centers and regular modifications).** Let $F/k$ be a function field.

1. A *model* of $F/k$ is an integral scheme $X$, separated and of finite type over $k$, with an isomorphism of $k$-algebras from $k(X)$ onto $F$ (Definition 12.2.1). A morphism of models is *birational* if it commutes with these isomorphisms.
2. Let $\nu$ be a valuation of $F/k$ and $X$ a model. A point $x \in X$ is a *center* of $\nu$ on $X$ if $\mathcal{O}_\nu$ dominates $\mathcal{O}_{X,x}$ (Definition 12.2.2). The center is unique if it exists (Proposition 12.2.5), and it exists if $X$ is proper over $k$ (Proposition 12.2.8).
3. A *Zariski model* of $F/k$ is a finite set $M$ of affine models $A$ of $F/k$ with the separation condition of Definition 12.2.14. A model $X$ with an affine open cover $\operatorname{Spec} A_1, \dots, \operatorname{Spec} A_m$ gives the Zariski model $\{A_1, \dots, A_m\}$ (Proposition 12.2.15). The Lean statements of Chapter 12 use Zariski models.
4. A *regular modification* of an integral variety $X$ over $k$ is a proper birational morphism $X' \to X$, where $X'$ is a model of $k(X)/k$ and $X'$ is regular (Definition 12.4.1).

A resolution asks two more things than a regular modification: it is an isomorphism over $\operatorname{Reg} X$, and the inverse image of $\operatorname{Reg} X$ is dense. Example 14.2.9 shows that the first condition is a real condition.

### From varieties to integral varieties

**Proposition 14.2.2 (reduction to integral varieties).** Let $p$ be $0$ or a prime, and let $n \ge 0$. Assume that each integral variety of dimension at most $n$ over each field of characteristic $p$ has a resolution. Then $\mathrm{Res}(p, n)$ holds.

Node: SG0000001Y · Lean: `Singularity.Reduction.reductionToIntegral`

This is Theorem 1.3.1. The Lean statement is the proposition `Singularity.ReductionToIntegral`, and `Singularity.Reduction.reductionToIntegral` proves it.

Status: proved in this handbook (Section 1.3) and in Lean.

*Proof.* Let $X$ be a variety of dimension at most $n$ over a field $k$ of characteristic $p$. A variety is Noetherian, so $X$ has finitely many irreducible components $X_1, \dots, X_r$. Give each $X_i$ its reduced closed subscheme structure. Then $X_i$ is an integral variety over $k$, and $\dim X_i \le \dim X \le n$. By hypothesis each $X_i$ has a resolution $\pi_i \colon Y_i \to X_i$. By Proposition 1.3.3 the morphism $\pi \colon Y_1 \sqcup \dots \sqcup Y_r \to X$ that is $\pi_i$ followed by $X_i \to X$ on $Y_i$ is a resolution of $X$. $\square$

**Lemma 14.2.3 (a resolution of an integral variety is a regular modification).** Let $X$ be an integral variety over $k$, and let $\pi \colon Y \to X$ be a resolution. Then $Y$ is integral, $\pi$ is birational, and $\pi$ is a regular modification of $X$.

Status: elementary. We give the proof, and we do not claim it as new.

Lean: this statement is not in Lean.

*Proof.* Let $\eta$ be the generic point of $X$. The local ring $\mathcal{O}_{X,\eta} = k(X)$ is a field, so it is a regular local ring of dimension 0, and $\eta \in \operatorname{Reg} X$. So $U = \operatorname{Reg} X$ is a nonempty open subset of $X$ (Theorem 12.3.6), and $U$ is integral, because $X$ is integral.

Let $V = \pi^{-1}(U)$. The morphism $V \to U$ is an isomorphism, so $V$ is integral, and in particular irreducible and nonempty. By the fourth property of a resolution, $V$ is dense in $Y$. The closure of an irreducible subset is irreducible, so $Y$ is irreducible.

The scheme $Y$ is regular. So each local ring of $Y$ is a regular local ring, and a regular local ring is a domain (Theorem 1.3.2). So $Y$ is reduced. A reduced and irreducible scheme is integral, so $Y$ is integral.

Let $\xi$ be the generic point of $Y$. The set $V$ is open and nonempty in the irreducible space $Y$, so $\xi \in V$, and $\xi$ is the generic point of $V$. The isomorphism $V \to U$ maps the generic point of $V$ to the generic point of $U$, which is $\eta$. It gives an isomorphism of the local rings, $k(X) = \mathcal{O}_{X,\eta} \to \mathcal{O}_{Y,\xi} = k(Y)$. So $\pi$ is birational.

The morphism $\pi$ is proper, so it is separated and of finite type. The variety $X$ is separated and of finite type over $k$. A composite of separated morphisms is separated [Har, Chapter II, Corollary 4.8], and a composite of morphisms of finite type is of finite type [Har, Chapter II, Exercise 3.13]. So $Y$ is separated and of finite type over $k$, and $Y$ is a model of $k(X)/k$. It is regular, and $\pi$ is proper and birational. So $\pi$ is a regular modification of $X$. $\square$

### From resolution to local uniformization

**Proposition 14.2.4 (resolution gives local uniformization).** Let $p$ be a prime and let $n \ge 0$. If $\mathrm{Res}(p, n)$ holds, then $\mathrm{LU}(p, m)$ holds for each $m \le n$.

Status: elementary, given Lemma 13.6.4 (Volume 5, Proposition 1.4.5) and Theorem 13.2.7. Definition 2.7.1 states the idea in one sentence. We give the full proof.

Lean: the last step is `Singularity.hasLocalUniformization_of_affineResolution` (Lemma 13.6.4). The whole statement is not in Lean. The Lean form of Proposition 14.1.4, `Singularity.T0Statements.T0KernelsFour.of_layers`, starts from $\mathrm{LU}(p, 4)$, so it does not need this statement.

*Proof.* Let $m \le n$, let $k$ be a field of characteristic $p$, and let $F/k$ be a function field of transcendence degree $m$. We check the hypothesis of Lemma 13.6.4: for each affine model $C$ of $F/k$ there is a regular integral scheme $X'$ with a proper birational morphism $X' \to \operatorname{Spec} C$.

Let $C$ be an affine model of $F/k$. Then $C$ is a finitely generated $k$-algebra and a domain with $\operatorname{Frac} C = F$. So $X = \operatorname{Spec} C$ is an integral scheme of finite type over $k$, and it is separated, because it is affine. So $X$ is an integral variety over $k$. By Theorem 13.2.7, part 2, $\dim C = \operatorname{trdeg}_k F = m \le n$. By $\mathrm{Res}(p, n)$ the variety $X$ has a resolution $\pi \colon Y \to X$. By Lemma 14.2.3, $Y$ is a regular integral scheme and $\pi$ is proper and birational. This is the hypothesis of Lemma 13.6.4. So each valuation of $F/k$ has local uniformization. This holds for each $k$ and each $F/k$ of transcendence degree $m$, so $\mathrm{LU}(p, m)$ holds. $\square$

We recall why Lemma 13.6.4 holds, since it is the step that turns a resolution into local uniformization. Let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Let $C = k[Z, f_1, \dots, f_s]$, where $f_1, \dots, f_s \in \mathcal{O}_\nu$ generate $F$ over $k$; such generators exist, because $f$ or $f^{-1}$ lies in $\mathcal{O}_\nu$ for each $f \in F^\times$. Then $C \subseteq \mathcal{O}_\nu$, so $\nu$ has a center on $\operatorname{Spec} C$. The valuative criterion of properness lifts this center to a center $y$ on $X'$. The point $y$ is regular, and an affine open neighborhood $\operatorname{Spec} A$ of $y$ gives $A$ with $Z \subseteq C \subseteq A \subseteq \mathcal{O}_\nu$ and $A_{\mathfrak{m}_\nu \cap A} = \mathcal{O}_{X', y}$ regular.

### The two layers

**Proposition 14.2.5 (the two layers).** Let $p$ be a prime and let $n \ge 0$. Then $\mathrm{Res}(p, n)$ holds if and only if Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ both hold.

Status: a step of logic, given Proposition 14.2.4.

Lean: for $n = 4$ the direction from the two layers to $\mathrm{Res}(p, 4)$ is the application of `Singularity.resolution_of_localUniformization_four` to its premise. For each $n$, $\mathrm{Patch}(p, n)$ is `Singularity.T0Statements.PatchInDim p n`, the statement only, and `Singularity.T0Assembly.resolutionInDim_of_kernels` applies it to its premise (tamnd/singularity-lean#702). The converse direction is not in Lean, because Proposition 14.2.4 is not in Lean.

*Proof.* Assume Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$. Layer I is the premise of $\mathrm{Patch}(p, n)$, so $\mathrm{Res}(p, n)$ holds. Conversely, assume $\mathrm{Res}(p, n)$. By Proposition 14.2.4, $\mathrm{LU}(p, m)$ holds for each $m \le n$, which is Layer I. The conclusion of $\mathrm{Patch}(p, n)$ is $\mathrm{Res}(p, n)$, which holds, so $\mathrm{Patch}(p, n)$ holds. $\square$

So the problem $\mathrm{Res}(p, 4)$ is exactly Layer I in dimension 4 together with $\mathrm{P}(p)$. A result on Layer I alone can at most end with $\mathrm{LU}(p, 4)$. It cannot end with $\mathrm{Res}(p, 4)$.

**Proposition 14.2.6 (the two layers in dimension at most 3).** Let $p$ be a prime and let $n \le 3$. Then $\mathrm{Res}(p, n)$, Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ hold.

Status: cited. The case $n \le 1$ is proved in this handbook (Theorem 1.1.1 and Corollary 1.6.2). The cases $n = 2$ and $n = 3$ rest on the theorems of Lipman [Lip78] and of Cossart and Piltant [CP08, CP09, CP19].

Lean: `Singularity.localUniformizationInDim_zero` and `Singularity.localUniformizationInDim_one` give Layer I for $n \le 1$; the cases $n = 2$ and $n = 3$ of Layer I are the statements `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`. The statement $\mathrm{Patch}(p, n)$ for $n \le 3$ is not in Lean; the Lean form is in progress (tamnd/singularity-lean#702).

*Proof.* $\mathrm{Res}(p, 3)$ holds by the theorem of Cossart and Piltant (Theorem 2.1.4). Each variety of dimension at most $n$ has dimension at most 3, so $\mathrm{Res}(p, n)$ holds. Proposition 14.2.5 gives Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$. $\square$

The proof does not patch. The cited theorems resolve the varieties directly, and $\mathrm{Patch}(p, n)$ holds because its conclusion holds. A proof of $\mathrm{Patch}(p, 3)$ by patching exists for threefolds over an algebraically closed field [Cut09, Theorem 9.1], and in characteristic 0 [Zar44]. For $n \ge 4$ no proof by patching is known in any characteristic (Remark 13.11.12).

### Target T8 and the patching statement

Target T8 (Conjecture 12.1.1) says: let $k$ be a field of characteristic $p$, and let $X$ be an integral variety of dimension 4 over $k$ such that each valuation of $k(X)/k$ with a center on $X$ has local uniformization; then $X$ has a regular modification. We say that *Target T8 holds over $k$* if this is true for each such $X$.

**Proposition 14.2.7 (Target T8 and $\mathrm{P}(p)$).** Let $p$ be a prime.

1. If $\mathrm{Res}(p, 4)$ holds, then each integral variety of dimension at most 4 over each field of characteristic $p$ has a regular modification. So Target T8 holds over each field of characteristic $p$.
2. Assume $\mathrm{LU}(p, 4)$, and assume that Target T8 holds over each field of characteristic $p$. Then each integral variety of dimension at most 4 over each field of characteristic $p$ has a regular modification.
3. Assume $\mathrm{LU}(p, 4)$ and $\mathrm{P}(p)$. Then Target T8 holds over each field of characteristic $p$.

Status: elementary, given Lemma 14.2.3 and Theorem 2.1.4. Proposition 12.1.6 is the same comparison over one field.

Lean: Target T8 is `Singularity.T8Statements.PatchFour p`, the statement only, with Zariski models. This proposition is not in Lean.

*Proof.* Part 1. Let $X$ be an integral variety of dimension at most 4 over a field of characteristic $p$. By $\mathrm{Res}(p, 4)$ it has a resolution, and by Lemma 14.2.3 the resolution is a regular modification. In particular the conclusion of Target T8 holds for each integral variety of dimension 4, with or without its premise.

Part 2. Let $X$ be an integral variety of dimension $m \le 4$ over a field $k$ of characteristic $p$. If $m \le 3$, then $X$ has a resolution by Theorem 2.1.4, and Lemma 14.2.3 gives a regular modification. Let $m = 4$. Let $\operatorname{Spec} C$ be a nonempty affine open subset of $X$. Then $C$ is an affine model of $k(X)/k$, and $\operatorname{trdeg}_k k(X) = \dim C = 4$ by Theorem 13.2.7, part 2, because a nonempty open subset of an irreducible variety has the same dimension as the variety. By $\mathrm{LU}(p, 4)$ each valuation of $k(X)/k$ has local uniformization, and in particular each valuation with a center on $X$. This is the premise of Target T8 for $X$. So $X$ has a regular modification.

Part 3. By Theorem 13.6.6, $\mathrm{LU}(p, m)$ holds for each $m \le 3$. With $\mathrm{LU}(p, 4)$ this is the premise of $\mathrm{P}(p)$, so $\mathrm{Res}(p, 4)$ holds. Part 1 gives the conclusion of Target T8 for each integral variety of dimension 4 over each field of characteristic $p$. So Target T8 holds over each such field. $\square$

So, under $\mathrm{LU}(p, 4)$, the statement $\mathrm{P}(p)$ implies Target T8 over each field. We do not know whether Target T8 over each field implies $\mathrm{P}(p)$.

**Remark 14.2.8 (the gap between Target T8 and $\mathrm{P}(p)$).** Assume $\mathrm{LU}(p, 4)$ and Target T8 over each field of characteristic $p$. Proposition 14.2.7, part 2, gives a regular modification of each integral variety of dimension at most 4. Three steps are then missing for $\mathrm{Res}(p, 4)$.

1. The isomorphism over the regular locus. A regular modification need not be an isomorphism over $\operatorname{Reg} X$ (Example 14.2.9). We know no proof in dimension 4 that a regular modification can be replaced by a resolution (the paragraph after Proposition 12.4.13). The Lean statement `Singularity.StrongResolutionOfRegularModificationFour` names this step over algebraically closed fields, as a hypothesis. It is open. The fourth property of a resolution is no extra step: if $Y$ is integral and $\pi^{-1}(\operatorname{Reg} X)$ is nonempty and open, then it is dense (Exercise 1).
2. Varieties that are not integral. Proposition 1.3.3 glues resolutions of the components into a resolution. It does not glue regular modifications into a resolution (Proposition 12.4.13). Once step 1 is done for each integral variety of dimension at most 4, Proposition 14.2.2 does this step.
3. The ground field. Over an algebraically closed field, Chapter 12 reduces Target T8 to the fundamental theorem $\mathrm{Fund}_4$ (Proposition 12.1.7), and $\mathrm{Fund}_4$ to Conjectures 12.8.4 and 12.8.19 (Proposition 12.1.12). For the other fields, Conjecture 12.8.26 asks for the whole conclusion. Proposition 12.1.8 splits $\mathrm{P}(p)$ into its form over algebraically closed fields and Conjecture 12.1.11, and Lean proves the split as `Singularity.resolution_of_localUniformization_four_iff`.

So the step from Target T8 to $\mathrm{P}(p)$ is a separate open step. Theorem 14.1.3 uses $\mathrm{P}(p)$, and Target T8 is one route toward it.

### Examples

**Example 14.2.9 (a regular modification that is not a resolution).** Let $X = \mathbb{A}^2_k = \operatorname{Spec} k[x, y]$, and let $\pi \colon X' \to X$ be the blowup of the origin. The scheme $X'$ is covered by two charts $\operatorname{Spec} k[x, y/x]$ and $\operatorname{Spec} k[x/y, y]$. Each chart is a plane, so $X'$ is regular. The blowup is proper and birational, and $X'$ is integral, separated and of finite type. So $\pi$ is a regular modification. But $\operatorname{Reg} X = X$, and the fiber of $\pi$ over the origin is a projective line. So $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$ is not an isomorphism, and $\pi$ is not a resolution. The identity of $X$ is a resolution.

Status: elementary.

**Example 14.2.10 (in dimension 1 a regular modification is a resolution).** Let $X$ be an integral curve over $k$, and let $\pi \colon X' \to X$ be a regular modification. The fibers of $\pi$ are closed subsets of the curve $X'$ that do not contain its generic point, so they are finite. So $\pi$ is proper and quasi-finite, and it is finite [Har, Chapter III, Exercise 11.2]. Let $U = \operatorname{Reg} X$. A regular local ring of dimension 1 is a discrete valuation ring, so it is integrally closed, and $U$ is normal. Over $U$ the morphism is finite and birational, and $U$ is normal. So $\pi^{-1}(U) \to U$ is an isomorphism: on an affine open $\operatorname{Spec} B \subseteq U$ the inverse image is $\operatorname{Spec} B'$ with $B \subseteq B' \subseteq \operatorname{Frac} B$ and $B'$ finite over $B$, so $B' = B$. The set $\pi^{-1}(U)$ is open and nonempty in the irreducible curve $X'$, so it is dense. So $\pi$ is a resolution. In dimension 1 the conclusion of the form of Target T8 is a resolution. Example 14.2.9 shows that this fails in dimension 2.

Status: elementary.

**Example 14.2.11 (Proposition 14.2.4 on the cusp).** Let $k$ be a field, let $F = k(t)$, and let $C = k[t^2, t^3] \subseteq F$. Then $C \cong k[x, y]/(y^2 - x^3)$, and $\operatorname{Spec} C$ is the cusp. Its normalization $\operatorname{Spec} k[t] \to \operatorname{Spec} C$ is a resolution (Theorem 1.6.1). Let $\nu = \operatorname{ord}_t$. Its center on $\operatorname{Spec} C$ is the maximal ideal $(t^2, t^3)$, and $C_{(t^2, t^3)}$ is not regular, because its maximal ideal needs two generators. On $\operatorname{Spec} k[t]$ the center is the ideal $(t)$, and $k[t]_{(t)}$ is regular. For $Z = \{t^2, t^3, t^5/(1 + t)\}$ the proof of Proposition 14.2.4 gives $A = k[t, 1/(1 + t)]$. Then $Z \subseteq A \subseteq \mathcal{O}_\nu$, and $A_{(t)} = k[t]_{(t)}$ is regular.

Status: elementary.

### Exercises

1. Let $\pi \colon Y \to X$ be a morphism with $Y$ irreducible, and let $V \subseteq Y$ be a nonempty open subset. Show that $V$ is dense in $Y$. Deduce that the fourth property of a resolution holds for each regular modification $\pi$ of an integral variety $X$ that is an isomorphism over $\operatorname{Reg} X$.
2. Let $X = \operatorname{Spec} k[x, y]/(xy)$. Find the resolution of Proposition 14.2.2. Show that its source is not integral, and explain why Lemma 14.2.3 asks for an integral variety.
3. Show that $\mathrm{Res}(p, n)$ implies $\mathrm{Res}(p, m)$ for each $m \le n$, and that Layer I in dimension $n$ implies Layer I in dimension $m$. Is $\mathrm{Patch}(p, n) \Rightarrow \mathrm{Patch}(p, m)$ clear? Hint: for the last question use Propositions 14.2.4 and 14.2.5 and consider the case where $\mathrm{LU}(p, n)$ fails.
4. In Example 14.2.9, let $\nu$ be the monomial valuation of $k(x, y)$ with $\nu(x) = 1$ and $\nu(y) = \sqrt 2$. Find the center of $\nu$ on $X$ and on $X'$. Hint: $\nu(y/x) = \sqrt 2 - 1 > 0$.
5. Let $X$ be an integral variety over $k$ and let $\pi \colon X' \to X$ be a regular modification that is an isomorphism over $\operatorname{Reg} X$. Show that $\pi$ is a resolution. Then show that the composite of a resolution $X' \to X$ with the blowup of a closed point of $X'$ over $\operatorname{Reg} X$ is a regular modification of $X$ and not a resolution, when $\dim X \ge 2$.

### What this section does not prove

- It does not prove $\mathrm{P}(p)$, and it does not prove Target T8.
- It does not prove that Target T8 over each field implies $\mathrm{P}(p)$. Remark 14.2.8 lists the missing steps.
- It does not prove the theorems of Lipman and of Cossart and Piltant that Proposition 14.2.6 cites.
- It gives no proof of $\mathrm{Patch}(p, n)$ by patching for any $n \ge 2$.

### Status

- Definition 14.2.1 restates Definitions 12.2.1, 12.2.2, 12.2.14 and 12.4.1.
- Proposition 14.2.2 is Theorem 1.3.1. It is proved in the handbook and in Lean.
- Lemma 14.2.3, Proposition 14.2.4 and Proposition 14.2.5 are elementary, and the section proves them in full. Lemma 14.2.3 is not in Lean. Proposition 14.2.4 is not in Lean. The direction of Proposition 14.2.5 from the two layers to $\mathrm{Res}(p, n)$ is in Lean, and the converse is not.
- Proposition 14.2.6 is cited for $n = 2$ and $n = 3$.
- Proposition 14.2.7 is elementary, given Lemma 14.2.3 and Theorem 2.1.4.
- Remark 14.2.8 adds no claim. The steps it lists are open.
- Examples 14.2.9 to 14.2.11 are elementary.

### Notes and references

- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Corollary 4.8 and Exercise 3.13, in Lemma 14.2.3; Chapter III, Exercise 11.2, in Example 14.2.10; background for the blowup in Example 14.2.9.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Background for regular local rings.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for Proposition 14.2.6, $n = 2$, through Theorem 2.1.2.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Cited for Proposition 14.2.6, $n = 3$, through Theorem 2.1.4.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Cited with [CP08].
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for Theorem 2.1.4 over each field.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited for the patching in dimension 3 in characteristic 0.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009). Cited for the patching of threefolds, Theorem 9.1.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Background for Remark 14.2.8, through Remark 13.11.12.
