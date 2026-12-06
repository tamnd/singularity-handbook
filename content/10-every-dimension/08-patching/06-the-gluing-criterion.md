---
title: "The gluing criterion"
nodes: []
sources: [CP19, Cut09, EGA2, EGA4, Har, Liu, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The gluing criterion

Sections 8.6 to 8.11 develop a second route to patching, the *projective induction*. Its basic statement is projective resolution with the isomorphism clause, $\mathrm{H}_m$ (Definition 8.7.1): each quasi-projective variety of dimension at most $m$ has a projective birational morphism from a regular variety that is an isomorphism over its regular locus. The route proves $\mathrm{H}_3$ over every field (Section 8.9), shows that $\mathrm{H}$ gives the Lean statement $\mathrm{Res}$ (Theorem 8.10.1), and splits the step from $\mathrm{H}(p, n - 1)$ to $\mathrm{H}(p, n)$ into local uniformization and two statements in dimension $n$ (Theorem 8.10.6). Section 8.11 states what remains in dimension 4.

This section proves the tool that every later step uses. Let $\alpha \colon W \to X$ be a projective regular modification. Its non-isomorphism locus has a part over the singular locus of $X$, which we must keep, and a part in the regular locus, which we want to remove. If the two parts are disjoint closed sets, the second part can be removed without touching the first (Theorem 8.6.7). So a regular modification that is an isomorphism over $\mathrm{Reg}\, X$ exists if and only if some regular modification satisfies a closure condition (Corollary 8.6.8). The proof glues ideals over the regular locus (Lemma 8.6.3), as in Step 5 of the proof of Volume 9, Lemma 12.32.13. Everything holds in every dimension and over every field.

Sections 8.6 to 8.11 follow a research note of the project and its referee report. All corrections of the report are included. We did not run Lean for these sections.

### Conventions

A *variety* over a field $K$ is an integral separated scheme of finite type over $K$. It need not be geometrically integral, and regular does not mean smooth. *Quasi-projective* means quasi-projective over the base field, unless we name another base. A *modification* of an integral scheme $X$ is a proper birational morphism $X' \to X$ with $X'$ integral. It is *projective* if the morphism is projective, and *regular* if $X'$ is regular.

For a proper birational morphism $f \colon X' \to X$ of integral schemes, the *isomorphism locus* of $f$ is the largest open set $O \subseteq X$ such that $f^{-1}(O) \to O$ is an isomorphism. Its complement $F_f$ is the *non-isomorphism locus*. It is closed in $X$. We write $\mathrm{Reg}\, X$ and $\mathrm{Sing}\, X$ for the regular and the singular locus. For an excellent scheme, $\mathrm{Reg}\, X$ is open [EGA4, 7.8.3]. Varieties are excellent, and so are schemes of finite type over an excellent ring, for example over a local ring of a variety or over a complete local ring.

The characteristic $p \ge 0$ of the base field is fixed. No result of Sections 8.6 to 8.11 uses its value, or perfectness of a field, unless the statement says so.

### Blowups and ideals

**Theorem 8.6.1 (projective modifications are blowups, cited).** Let $X$ be an integral scheme that is quasi-projective over a field, or quasi-projective over a Noetherian ring (for example the spectrum of a Noetherian local domain). Let $f \colon X' \to X$ be a projective birational morphism with $X'$ integral. Then there is a nonzero coherent ideal $\mathcal{J} \subseteq \mathcal{O}_X$ such that $X'$ is isomorphic over $X$ to $\mathrm{Bl}_{\mathcal{J}} X$.

Lean: not in Lean.

Status: cited, [Har, Chapter II, Theorem 7.17] and [Liu, Theorem 8.1.24]. Volume 9, Corollary 12.32.14, states it for integral Noetherian schemes with an ample line bundle.

**Lemma 8.6.2 (an isomorphism forces invertibility).** Let $\mathcal{J}$ be a nonzero coherent ideal on an integral scheme $X$, and let $O \subseteq X$ be an open set over which $\sigma \colon \mathrm{Bl}_{\mathcal{J}} X \to X$ is an isomorphism. Then $\mathcal{J}|_O$ is invertible.

Lean: not in Lean. Planned in tamnd/singularity-lean#1321.

Status: proved here.

*Proof.* The ideal $\mathcal{J} \mathcal{O}_{\mathrm{Bl}}$ is the image of $\sigma^* \mathcal{J} \to \mathcal{O}_{\mathrm{Bl}}$, and it is invertible. Over $O$ the morphism $\sigma$ is an isomorphism, so over $O$ this image is $\mathcal{J}|_O$. $\square$

**Lemma 8.6.3 (gluing ideals over a regular open set).** Let $X$ be an integral Noetherian scheme, and let $A, P \subseteq X$ be open sets with $X = A \cup P$ and $P$ regular. Let $\mathcal{J} \subseteq \mathcal{O}_A$ be a coherent ideal that is invertible on $A \cap P$. Then there is a coherent ideal $\mathcal{J}_1 \subseteq \mathcal{O}_X$ with $\mathcal{J}_1|_A = \mathcal{J}$ and $\mathcal{J}_1|_P$ invertible. If $X$ is an open subscheme of a Noetherian scheme $X_0$, then $\mathcal{J}_1$ extends to a coherent ideal of $\mathcal{O}_{X_0}$. Blowing up is local on the base, so $\mathrm{Bl}_{\mathcal{J}_1} X$ restricts to $\mathrm{Bl}_{\mathcal{J}} A$ over $A$ and is an isomorphism over $P$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1321.

Status: proved here, given cited standard results.

*Proof.* If $A = \emptyset$, take $\mathcal{J}_1 = \mathcal{O}_X$. If $P = \emptyset$, take $\mathcal{J}_1 = \mathcal{J}$. Otherwise $A \cap P$ is a nonempty open subset of the integral scheme $X$, so it is integral and regular. The invertible ideal $\mathcal{J}|_{A \cap P}$ is $\mathcal{O}(-D_0)$ for an effective Cartier divisor $D_0$, which is an effective Weil divisor, because $A \cap P$ is regular. Let $D$ be the effective Weil divisor on $P$ whose prime components are the closures in $P$ of the prime components of $D_0$, with the same multiplicities. Then $D|_{A \cap P} = D_0$. A regular scheme is locally factorial, so $D$ is a Cartier divisor [Har, Chapter II, Proposition 6.11], and $\mathcal{O}_P(-D) \subseteq \mathcal{O}_P$ is an invertible ideal with $\mathcal{O}_P(-D)|_{A \cap P} = \mathcal{J}|_{A \cap P}$. The subsheaves $\mathcal{J} \subseteq \mathcal{O}_A$ and $\mathcal{O}_P(-D) \subseteq \mathcal{O}_P$ agree on $A \cap P$, so they glue to a coherent ideal $\mathcal{J}_1 \subseteq \mathcal{O}_X$. A coherent ideal on an open subscheme of a Noetherian scheme extends to a coherent ideal of the whole scheme [Har, Chapter II, Exercise 5.15]. $\square$

### Three elementary lemmas

**Lemma 8.6.4 (codimension 1).** Let $X$ be a normal integral Noetherian scheme, and let $f \colon W \to X$ be a proper birational morphism with $W$ integral. Then $\dim \mathcal{O}_{X, x} \ge 2$ for every $x \in F_f$. If $X$ is a variety of dimension $n$, then every irreducible component of $F_f$ has dimension at most $n - 2$.

Lean: not in Lean.

Status: proved here, given cited standard results.

*Proof.* Let $x \in X$ with $\dim \mathcal{O}_{X, x} \le 1$. The ring $R = \mathcal{O}_{X, x}$ is normal of dimension at most 1, so it is the function field $L$ of $X$ or a discrete valuation ring of $L$. By the valuative criterion of properness, the morphism $\operatorname{Spec} R \to X$ lifts to an $X$-morphism $\operatorname{Spec} R \to W$ that extends the identification of the generic points. The morphism $W \to X$ is of finite presentation, and $\operatorname{Spec} R$ is the limit of the affine open neighborhoods of $x$. So the lift is the restriction of an $X$-morphism $s \colon V \to W$ for some open $V \ni x$ [EGA4, 8.14.2]. Then $f \circ s$ is the inclusion of $V$, so $s$ is a section of $f$ over $V$. By Lemma 8.6.5, $f$ is an isomorphism over $V$, and $x \notin F_f$. For a variety, $\dim \overline{\{x\}} = n - \dim \mathcal{O}_{X, x}$. $\square$

Normality is needed. Let $C$ be the cuspidal cubic and $\tilde C \to C$ its normalization. Then $\tilde C \times \mathbb{A}^1 \to C \times \mathbb{A}^1$ is finite and birational, and its non-isomorphism locus is the line over the cusp, which has codimension 1.

**Lemma 8.6.5 (a section is an inverse).** Let $\tau \colon W \to Z$ be a proper birational morphism of integral schemes, and let $V \subseteq Z$ be open.

1. If there is a morphism $s \colon V \to W$ with $\tau \circ s = \mathrm{id}_V$, then $\tau$ is an isomorphism over $V$, so $V \cap F_\tau = \emptyset$.
2. If the birational map $\tau^{-1}$ is defined on $V$, that is, it is represented by a morphism $s \colon V \to W$, then $\tau \circ s = \mathrm{id}_V$, and part 1 applies.

Lean: not in Lean.

Status: proved here, given cited standard results.

*Proof.* 2. The morphisms $\tau \circ s$ and $\mathrm{id}_V$ agree on a dense open subset of the reduced scheme $V$, and $Z$ is separated, so they are equal.

1. The morphism $\tau^{-1}(V) \to V$ is separated, so its section $s$ is a closed immersion [Stacks, Tag 01KT]. Since $\tau$ is birational, the fibre of $\tau$ over the generic point of $Z$ is the generic point of $W$, so $s$ sends the generic point of $V$ to the generic point of $\tau^{-1}(V)$. The image of $s$ is closed and contains the generic point of the integral scheme $\tau^{-1}(V)$, so $s$ is surjective. A surjective closed immersion into a reduced scheme is an isomorphism. So $s$ is an isomorphism, and so is $\tau$ over $V$. $\square$

**Lemma 8.6.6 (projectivity).** Let $X$ be a scheme that is quasi-projective over a field or over a Noetherian ring.

1. If $W \to X$ is projective and $Z \to X$ is separated, then every $X$-morphism $W \to Z$ is projective.
2. A composite $X_m \to X_{m - 1} \to \dots \to X_0 = X$ of projective morphisms is projective.

Lean: not in Lean.

Status: cited, [EGA2, 5.5.5] for part 1, and [Har, Chapter II, Exercise 4.9] and [Stacks, Tags 0C4P and 087S] for part 2. The scheme $X$ is quasi-compact and has an ample line bundle, so the projective morphisms in the sense of [EGA2] and in the sense of [Har] agree over $X$.

### The criterion

**Theorem 8.6.7 (the gluing criterion).** Let $X$ be an integral scheme that is quasi-projective over a field, or quasi-projective over a Noetherian local ring and excellent. (It is enough that $X$ is as in Theorem 8.6.1 and that $\mathrm{Reg}\, X$ is open.) Let $\alpha \colon W \to X$ be a projective birational morphism with $W$ regular. Assume that $F_\alpha = H \sqcup H'$, with $H$ and $H'$ closed and disjoint, and $H \subseteq \mathrm{Reg}\, X$. Then there is a projective birational morphism $X' \to X$ with $X'$ regular that is an isomorphism over $X \setminus H'$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1321.

Status: proved here, given Theorem 8.6.1.

*Proof.* By Theorem 8.6.1, $W \cong \mathrm{Bl}_{\mathcal{L}} X$ for a nonzero coherent ideal $\mathcal{L}$, and $\mathcal{L}$ is invertible on $X \setminus F_\alpha$ by Lemma 8.6.2. Put $A = X \setminus H$ and $P = \mathrm{Reg}\, X \setminus H'$. Both are open, because $\mathrm{Reg}\, X$ is open, and $P$ is regular. Since $H \subseteq \mathrm{Reg}\, X$ and $H \cap H' = \emptyset$, we have $H \subseteq P$, so $A \cup P = X$. Also $A \cap P = \mathrm{Reg}\, X \setminus F_\alpha$, where $\mathcal{L}$ is invertible. Lemma 8.6.3 gives a coherent ideal $\mathcal{L}_1$ on $X$ with $\mathcal{L}_1|_A = \mathcal{L}|_A$ and $\mathcal{L}_1|_P$ invertible. The set $P$ contains the generic point of $X$, so $\mathcal{L}_1 \ne 0$. Let $X' = \mathrm{Bl}_{\mathcal{L}_1} X$. It is integral, and $X' \to X$ is projective and birational. Over $A$ it is $\alpha^{-1}(A)$, which is regular. Over $P$ it is an isomorphism, so it is regular there too. So $X'$ is regular. It is an isomorphism over $P$ and over $A \setminus F_\alpha$, and $P \cup (A \setminus F_\alpha) = X \setminus H'$, because $H \subseteq P$. $\square$

In the case of a local base, excellence is used only to make $\mathrm{Reg}\, X$ open. For a general Noetherian local ring, $\mathrm{Reg}\, X$ need not be open, and then the proof does not apply. We know no counterexample to the statement in that case.

**Corollary 8.6.8 (the closure form).** Let $X$ be as in Theorem 8.6.7. The following are equivalent.

1. $X$ has a projective regular modification that is an isomorphism over $\mathrm{Reg}\, X$.
2. Some projective regular modification $\alpha$ of $X$ satisfies $\overline{F_\alpha \cap \mathrm{Reg}\, X} \subseteq \mathrm{Reg}\, X$.

Lean: not in Lean. Planned in tamnd/singularity-lean#1321.

Status: proved here, given Theorem 8.6.1.

*Proof.* 1 gives 2: then $F_\alpha \cap \mathrm{Reg}\, X = \emptyset$. 2 gives 1: put $H = \overline{F_\alpha \cap \mathrm{Reg}\, X}$ and $H' = F_\alpha \cap \mathrm{Sing}\, X$. Both are closed, because $\mathrm{Sing}\, X$ is closed. They are disjoint, because $H \subseteq \mathrm{Reg}\, X$, and $H \cup H' = F_\alpha$. Theorem 8.6.7 gives a regular modification that is an isomorphism over $X \setminus H' \supseteq \mathrm{Reg}\, X$. $\square$

**Remark 8.6.9 (comparison with the literature).** Corollary 8.6.8 is the precise form of the "disconnection" in [CP19, Proposition 4.6, Step 4] and of the construction with connected components in [Cut09, Section 17]. Only a closure condition on the regular part of the non-isomorphism locus matters, and a closed part that is disjoint from the rest can be discarded. The gluing replaces the subscheme of a fibre product used at the end of [CP19, Proposition 4.6, Step 4], and it keeps global projectivity.

**Example 8.6.10 (the cone over a quadric surface).** Let $K$ be a field and $X = \{x y = z w\} \subseteq \mathbb{A}^4_K$. The partial derivatives $y, x, -w, -z$ vanish together only at the origin, so $\mathrm{Sing}\, X = \{0\}$, and $X$ is normal. Let $\alpha_0 \colon W_0 \to X$ be the blowup of the ideal $(x, z)$ of the plane $\{x = z = 0\} \subseteq X$. In the chart $x = z t$ the strict transform is $\{t y = w\}$, with coordinates $(z, t, y)$; in the chart $z = x u$ it is $\{y = u w\}$, with coordinates $(x, u, w)$. So $W_0$ is regular, and $F_{\alpha_0} = \{0\}$, with a projective line as fibre.

1. Let $p \ne 0$ be a closed point of $X$, and let $W_1 \to W_0$ be the blowup of the point over $p$. Then $F_{\alpha_1} = \{0\} \sqcup \{p\}$, with $H = \{p\} \subseteq \mathrm{Reg}\, X$ and $H' = \{0\}$. Theorem 8.6.7 removes $p$ and gives back a regular modification that is an isomorphism over $X \setminus \{0\}$.
2. Let $\ell = \{x = z = w = 0\} \subseteq X$, a line through the origin, and let $W_2 \to W_0$ be the blowup of the strict transform of $\ell$, a regular curve in the regular 3-fold $W_0$. Then $F_{\alpha_2} = \ell$. The closure of $F_{\alpha_2} \cap \mathrm{Reg}\, X = \ell \setminus \{0\}$ contains the singular point $0$. So condition 2 of Corollary 8.6.8 fails for $\alpha_2$, although it holds for $\alpha_0$.

So the criterion asks for some regular modification with the closure property, and a bad choice of modification can hide a good one. Sections 8.8 and 8.9 show how to change a bad modification into a good one in dimension 3.

### Exercises

1. In the proof of Theorem 8.6.7, check the set equalities $A \cup P = X$, $A \cap P = \mathrm{Reg}\, X \setminus F_\alpha$ and $P \cup (A \setminus F_\alpha) = X \setminus H'$.
2. Prove Lemma 8.6.2 directly for $X = \mathbb{A}^2_K$ and $\mathcal{J} = (x, y)$, with $O = X \setminus \{0\}$.
3. Let $X$ be a normal surface over a field and $\alpha \colon W \to X$ a projective regular modification. Show that $F_\alpha$ is a finite set of closed points, and deduce from Theorem 8.6.7 that $X$ has a projective regular modification that is an isomorphism over $\mathrm{Reg}\, X$.
4. In Example 8.6.10, part 2, compute $F_{\alpha_2}$ in the charts of $W_0$.
5. Give an example of a proper birational morphism $f$ of varieties with $X$ normal and $F_f$ of codimension 2 that is not a point.

### What this section does not prove

- It does not prove that a projective regular modification exists. Sections 8.9 and 8.10 get it from local uniformization.
- It does not decide when the closure condition of Corollary 8.6.8 can be reached. Sections 8.8 and 8.9 reach it in dimension 3, and Section 8.11 states what is missing in dimension 4.
- It does not treat the case of a Noetherian local base that is not excellent.

### Status

- Theorem 8.6.1 and Lemma 8.6.6 are cited.
- Lemmas 8.6.2 to 8.6.5 are proved here, given cited standard results.
- Theorem 8.6.7 and Corollary 8.6.8 are proved here, given Theorem 8.6.1. In the case of a local base they need excellence (or $\mathrm{Reg}\, X$ open).
- Example 8.6.10 is proved here.
- None of these results is in Lean. The gluing lemma and Theorem 8.6.7 are planned in tamnd/singularity-lean#1321.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Proposition 4.6, Step 4, for comparison.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127. Used: Section 17, for comparison.
- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II, Publ. Math. IHÉS 8 (1961). Used: 5.5.5.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: 7.8.3 (excellent schemes), 8.14.2 (morphisms of finite presentation and limits).
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Theorem 7.17, Proposition 6.11, Exercises 4.9 and 5.15.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves, Oxford University Press (2002). Used: Theorem 8.1.24.
- [Stacks] The Stacks project. Used: Tag 01KT (a section of a separated morphism is a closed immersion), Tags 0C4P and 087S (composites of projective morphisms).
- The numbers of the EGA items and the Stacks tags were not checked for this edition [U]. Lemma 8.6.3 is Lemma 2.5 of the research note on the closure condition, and Theorem 8.6.7 is Theorem 2.1 of the research note on the projective induction, with the correction of its referee report for a local base.
