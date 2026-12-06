---
title: "The descent inside the henselization"
nodes: [SG0000001E, SG0000001H]
sources: [KK05, KK09, KN13, Tem13, NS14, Mat, Eis95, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The descent inside the henselization

Remark 14.14.16 names two statements that would close the test valuations of K3.a and K3.b. This section studies statement 2, the descent inside the henselization. Let $F \subseteq F' \subseteq h(F)$ with $F'/F$ finite. If $\nu$ has local uniformization on $F'$, does it have local uniformization on $F$?

We do not prove statement 2. We prove four smaller results, and we put what is left in one open statement. The results are these.

1. Ascent holds (Proposition 14.15.3). Local uniformization on $F$ gives local uniformization on $F'$. This is the form for local uniformization of Lemma 3.45.8, and it is close to [KK05, Lemma 5.1] and [KN13, Theorem 1.9].
2. Statement 2 has an exact form on models (Proposition 14.15.5). It holds if and only if local uniformization on $F'$ gives, for each finite set, an affine model of $\nu$ whose integral closure in $F'$ is regular at the center of $\nu'$. This is the descent local uniformization of Temkin [Tem13, Section 1.4] for $F'/F$.
3. An isolated ideal descends (Theorem 14.15.6). Let $A$ be a suitable affine model of $\nu$ and $A'$ its integral closure in $F'$. If an ideal $I'$ of $A'$ has a blow-up that is regular at the center of $\nu'$, and $I'$ lies in no other prime of $A'$ over the center of $\nu$, then an ideal of $A$ has a blow-up that is regular at the center of $\nu$.
4. Isolation is a real condition (Example 14.15.10). An ideal of $A'$ that passes through two primes over the center can have a regular blow-up while its trace on $A$ has a singular one.

So statement 2 follows from local uniformization on $F'$ and an isolation statement Iso($F'/F$) (Definition 14.15.8 and Corollary 14.15.9). Iso($F'/F$) is open. Statement 2 is open, and statement 1 of Remark 14.14.16 is open.

### The setting

In this section $k$ is a field, $(F, \nu)$ is a valued function field over $k$ (Definition 3.45.1), and $h(F) = F^h$ is its henselization (Section 3.45, fact (a)). We fix a finite extension $F'$ of $F$ with $F \subseteq F' \subseteq h(F)$, and we write $\nu'$ for the restriction of the valuation of $h(F)$ to $F'$. Then $(F', \nu')$ is a valued function field over $k$.

An *affine model* of $\nu$ over $k$ is a finitely generated $k$-subalgebra $A \subseteq \mathcal{O}_\nu$ with fraction field $F$. Its *center* is $\mathfrak{p} = \mathfrak{m}_\nu \cap A$. A *uniformizing model* for a finite set $Z \subseteq \mathcal{O}_\nu$ is an affine model $B \supseteq Z$ such that $B_{\mathfrak{m}_\nu \cap B}$ is regular. The valuation $\nu$ *has local uniformization* on $F$ if each finite $Z \subseteq \mathcal{O}_\nu$ has a uniformizing model. This is the affine form of Volume 3, Proposition 4.1.6, and of Definition 13.12.1, and it is the conclusion of Lemma 3.45.6. The same words apply to $\nu'$ on $F'$.

For an affine model $A$ of $\nu$ we write $A'$ for the integral closure of $A$ in $F'$. It is a finite $A$-module [Eis95, Corollary 13.13], so it is a finitely generated $k$-algebra with fraction field $F'$. It lies in $\mathcal{O}_{\nu'}$, because $\mathcal{O}_{\nu'}$ is integrally closed and contains $A$. So $A'$ is an affine model of $\nu'$. We write $\mathfrak{p}'$ for the center of $\nu'$ on $A'$. Then $\mathfrak{p}' \cap A = \mathfrak{p}$. The primes of $A'$ over $\mathfrak{p}$ are finite in number, and they are pairwise incomparable [Mat, Theorem 9.3]. We call the primes $\mathfrak{q} \ne \mathfrak{p}'$ among them the *other primes over $\mathfrak{p}$*.

For a domain $R$, a valuation $\mu$ with $R \subseteq \mathcal{O}_\mu$ and a nonzero finitely generated ideal $I$ of $R$, we use the charts $R[I/f]$ at a $\mu$-minimal $f \in I$ and the local ring $\mathcal{O}(R, I, \mu)$ of Lemma 14.13.5.

### Adapted models

**Definition 14.15.1 (adapted model).** Let $Z' \subseteq \mathcal{O}_{\nu'}$ be a finite set with $F' = F(Z')$. Let $A$ be an affine model of $\nu$ over $k$ with center $\mathfrak{p}$, and put $S = A_{\mathfrak{p}}$. Let $\iota \colon S^h \to \mathcal{O}_{h(F)}$ be the local homomorphism of fact (d) of Section 3.45. The model $A$ is *adapted to $Z'$* if $S$ is normal and each element of $Z'$ lies in $\iota(S^h)$.

Status: a definition.

Lean: not in Lean.

**Lemma 14.15.2 (adapted models).** Let $Z' \subseteq \mathcal{O}_{\nu'}$ be a finite set with $F' = F(Z')$.

1. For each finite $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A \supseteq Z$ of $\nu$ that is adapted to $Z'$. If $A$ is adapted to $Z'$, then each affine model $B \supseteq A$ of $\nu$ that is normal at its center is adapted to $Z'$.
2. Let $A$ be adapted to $Z'$, and put $S = A_{\mathfrak{p}}$ and $R' = A'_{\mathfrak{p}'}$. Then $R'$ is the ring $R'$ of Lemma 3.45.7 for $S$ and $F'$. The map $S \to R'$ is flat and local, $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$, the residue fields of $S$ and $R'$ are equal, and $Z' \subseteq R'$. The ring $S$ is regular if and only if $R'$ is regular.

Status: proved here, given Lemmas 3.45.7 and 3.45.8.

Lean: the last claim of part 2 is `Singularity.T0HenselDescent.isRegularLocalRing_iff_of_flat` in tamnd/singularity-lean. It takes a flat local homomorphism $S \to R'$ of Noetherian local rings with $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$, and it proves that $S$ is regular if and only if $R'$ is regular. The Lean proof does not use the henselization. One direction is [Mat, Theorem 23.7 (i)]. In the other direction, $\mathfrak{m}_{R'}$ has at most $\dim S \le \dim R'$ generators, and $\dim S \le \dim R'$ is `Singularity.T0HenselDescent.ringKrullDim_le_of_flat`. Part 1 and the other claims of part 2 are not in Lean, because the affine models, the henselization and the ring of Lemma 3.45.7 are not in Lean.

*Proof.* 1. Let $\mathcal{S}$ be the directed set of Step 1 of the proof of Lemma 3.45.8, for $K = F$. Step 3 of that proof applies to each finite subset of $\mathcal{O}_{h(F)}$, and $Z' \subseteq \mathcal{O}_{\nu'} \subseteq \mathcal{O}_{h(F)}$. So there is $S_1 \in \mathcal{S}$ such that each element of $Z'$ is an image of an element of $S_1^h$, and the same holds for each $S \in \mathcal{S}$ with $S_1 \subseteq S$. Write $S_1 = (C_1)_{\mathfrak{q}_1}$ with $C_1 = k[h_1, \dots, h_m]$. Put $A_0 = k[Z, h_1, \dots, h_m]$. It is an affine model of $\nu$, because $\operatorname{Frac} C_1 = F$. Let $A$ be the integral closure of $A_0$ in $F$. It is finite over $A_0$ [Eis95, Corollary 13.13], it lies in $\mathcal{O}_\nu$, and it is normal. So $A$ is an affine model of $\nu$, and $A_{\mathfrak{p}}$ is normal. The elements of $C_1 \setminus \mathfrak{q}_1$ have the value $0$, so they are units of $A_{\mathfrak{p}}$, and $S_1 \subseteq A_{\mathfrak{p}}$ with $A_{\mathfrak{p}} \in \mathcal{S}$. So $A$ is adapted to $Z'$. For the second claim, let $B \supseteq A$ be an affine model with center $\mathfrak{q}$ and $B_{\mathfrak{q}}$ normal. Then $A_{\mathfrak{p}} \subseteq B_{\mathfrak{q}}$, and $B_{\mathfrak{q}} \in \mathcal{S}$. By Step 3 of the proof of Lemma 3.45.8, applied to $A_{\mathfrak{p}}$ in place of $S_1$, each element of $Z'$ is an image of an element of $B_{\mathfrak{q}}^h$.

2. By Lemma 3.45.7, part 1, we view $S^h$ as a subring of $\mathcal{O}_{h(F)}$, with fraction field $L$. Then $F \subseteq L$ and $Z' \subseteq S^h$, so $F' = F(Z') \subseteq L$, and Lemma 3.45.7 applies to $S$ and $F'$. Integral closure commutes with localization, so the integral closure $S'$ of $S$ in $F'$ is the localization of $A'$ at $A \setminus \mathfrak{p}$. Its center is $\mathfrak{p}' S'$, so the ring $S'_{\mathfrak{n}}$ of Lemma 3.45.7 is $A'_{\mathfrak{p}'} = R'$. By parts 3 and 4 of Lemma 3.45.7, $S^h$ is the henselization of $R'$, $R' = S^h \cap F'$ and $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$. So $Z' \subseteq S^h \cap F' = R'$. The residue field of $R'$ lies between the residue field of $S$ and the residue field of $S^h$, and these two are equal by fact (d). The map $S \to R'$ is local, because $\mathfrak{p}' \cap A = \mathfrak{p}$. It is flat by this argument. Let $N_1 \to N_2$ be an injective map of $S$-modules, and let $N$ be the kernel of $N_1 \otimes_S R' \to N_2 \otimes_S R'$. The map $S \to S^h$ is flat by fact (d), so $N_1 \otimes_S S^h \to N_2 \otimes_S S^h$ is injective. The map $R' \to S^h$ is flat by fact (d) for $R'$, so $N \otimes_{R'} S^h$ is the kernel of this map, and it is $0$. The map $R' \to S^h$ is faithfully flat, so $N = 0$. Last, $S$ and $R'$ have the same henselization $S^h$. By the first consequence after the facts of Section 3.45, $S$ is regular if and only if $S^h$ is regular, if and only if $R'$ is regular. $\square$

**Proposition 14.15.3 (ascent).** If $\nu$ has local uniformization on $F$, then $\nu'$ has local uniformization on $F'$.

Status: proved here, given Lemma 14.15.2 and Lemma 14.13.5. Lemma 3.45.8 proves the same ascent for the property M. [KK05, Lemma 5.1] and [KN13, Theorem 1.9] are ascent results of this kind in other settings.

Lean: not in Lean.

*Proof.* Let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite. Add to $Z'$ finitely many elements of $\mathcal{O}_{\nu'}$ that generate $F'$ over $F$. Let $A$ be an affine model of $\nu$ adapted to $Z'$ (Lemma 14.15.2, part 1). Apply local uniformization on $F$ to a finite set of generators of $A$. This gives a uniformizing model $B \supseteq A$ of $\nu$, with center $\mathfrak{q}$. The ring $B_{\mathfrak{q}}$ is regular, so it is normal, and $B$ is adapted to $Z'$ by Lemma 14.15.2, part 1. Let $\mathfrak{q}'$ be the center of $\nu'$ on $B'$. By Lemma 14.15.2, part 2, $B'_{\mathfrak{q}'}$ is regular and contains $Z'$. Put $C = B'[Z']$. It is an affine model of $\nu'$, and $B' \subseteq C \subseteq B'_{\mathfrak{q}'}$. By Lemma 14.13.5, part 2, the local ring of $C$ at the center of $\nu'$ is $B'_{\mathfrak{q}'}$. So $C$ is a uniformizing model for $Z'$. $\square$

**Corollary 14.15.4 (smaller extensions).** Let $F''$ be a field with $F \subseteq F'' \subseteq F'$. Then $h(F)$ is a henselization of $F''$. If statement 2 of Remark 14.14.16 holds for the pair $F \subseteq F'$, then it holds for the pair $F \subseteq F''$.

Status: proved here, given fact (a) of Section 3.45 and Proposition 14.15.3.

Lean: not in Lean.

*Proof.* Let $H = h(F'')$. It is a henselian valued field extension of $F$, so fact (a) for $F$ gives an embedding $\varphi \colon h(F) \to H$ over $F$ that respects the valuations. The field $h(F)$ is a henselian valued field extension of $F''$, so fact (a) for $F''$ gives an embedding $\psi \colon H \to h(F)$ over $F''$ that respects the valuations. Then $\psi \circ \varphi$ is an embedding of $h(F)$ in itself over $F$. By the uniqueness in fact (a), $\psi \circ \varphi$ is the identity. So $\psi$ is onto, and $\psi$ is an isomorphism over $F''$. So $h(F)$ is a henselization of $F''$. Now assume statement 2 for $F \subseteq F'$, and assume that $\nu$ has local uniformization on $F''$. Then $F'' \subseteq F' \subseteq h(F'')$ and $F'/F''$ is finite. Proposition 14.15.3 for $F''$ in place of $F$ gives local uniformization on $F'$. Statement 2 for $F \subseteq F'$ gives local uniformization on $F$. $\square$

### The descent form

**Proposition 14.15.5 (statement 2 on models).** Fix $F'$ as in the setting. The valuation $\nu$ has local uniformization on $F$ if and only if, for each finite $Z \subseteq \mathcal{O}_\nu$, there is an affine model $B \supseteq Z$ of $\nu$ such that $B'$ is regular at the center of $\nu'$. So statement 2 of Remark 14.14.16 for $F \subseteq F'$ is equivalent to this statement: if $\nu'$ has local uniformization on $F'$, then each finite $Z \subseteq \mathcal{O}_\nu$ has an affine model $B \supseteq Z$ of $\nu$ whose integral closure in $F'$ is regular at the center of $\nu'$.

Status: proved here, given Lemma 14.15.2. The condition on $B$ is the descent local uniformization of [Tem13, Section 1.4] for the extension $F'/F$ and the model $\operatorname{Spec} B$.

Lean: not in Lean.

*Proof.* Fix a finite $Z' \subseteq \mathcal{O}_{\nu'}$ with $F' = F(Z')$. Let $Z \subseteq \mathcal{O}_\nu$ be finite.

Assume local uniformization on $F$. Let $A \supseteq Z$ be adapted to $Z'$ (Lemma 14.15.2, part 1). Local uniformization on $F$ for a finite set of generators of $A$ gives a uniformizing model $B \supseteq A$. It is regular at its center, so it is normal there, and it is adapted to $Z'$. By Lemma 14.15.2, part 2, $B'$ is regular at the center of $\nu'$.

Conversely, let $A_1$ be adapted to $Z'$, and let $Z_1$ be the union of $Z$ and a finite set of generators of $A_1$. Let $B \supseteq Z_1$ be an affine model such that $B'$ is regular at the center of $\nu'$. Let $\tilde B$ be the integral closure of $B$ in $F$. It is an affine model of $\nu$ [Eis95, Corollary 13.13], it is normal, and $A_1 \subseteq B \subseteq \tilde B$. By Lemma 14.15.2, part 1, $\tilde B$ is adapted to $Z'$. The integral closure of $\tilde B$ in $F'$ is $B'$, because $B \subseteq \tilde B \subseteq B'$ and $\tilde B$ is integral over $B$. By Lemma 14.15.2, part 2, $\tilde B$ is regular at its center. So $\tilde B$ is a uniformizing model for $Z$. $\square$

So Proposition 14.15.5 turns statement 2 into a question about one map of models: given an affine model $A'$ with a uniformizing model $B' \supseteq A'$ upstairs, find a model downstairs whose normalization upstairs is regular at the center of $\nu'$. The rest of the section studies when a modification of $A'$ comes from a modification of $A$.

### An isolated ideal descends

**Theorem 14.15.6 (an isolated ideal descends).** Let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite with $F' = F(Z')$, and let $A$ be an affine model of $\nu$ adapted to $Z'$. Let $I' \subseteq A'$ be a nonzero ideal with this property.

(Iso) $I' \not\subseteq \mathfrak{q}$ for each other prime $\mathfrak{q}$ of $A'$ over $\mathfrak{p}$.

Then there are a nonzero ideal $I$ of $A$ with $I A'_{\mathfrak{p}'} = I' A'_{\mathfrak{p}'}$ and a $\nu$-minimal $f \in I$ with this property. The ring $B = A[I/f]$ is an affine model of $\nu$ with $A \subseteq B$, and if $\mathcal{O}(A', I', \nu')$ is regular, then $B$ is regular at its center. In particular, if also $Z \subseteq A$, then $B$ is a uniformizing model for $Z$.

Status: proved here, given Lemma 14.15.2, Lemma 14.13.5 and [Mat, Theorem 23.7 (i)].

Lean: steps 1 and 2 and a part of step 4 of the proof are in tamnd/singularity-lean, for a local homomorphism $S \to R'$ in the abstract. `Singularity.T0HenselDescent.map_comap_eq_of_finite` proves steps 1 and 2: if $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$, the residue fields are equal, $R'$ is Noetherian and $R'/J$ is a finite $S$-module, then $S \to R'/J$ is onto and $J = (J \cap S) R'$. The finiteness of $R'/J$ over $S$ is a hypothesis in Lean. The handbook gets it from (Iso). Step 2 alone is `Singularity.T0HenselDescent.map_comap_eq_of_surjective`. Its proof shows $J \subseteq (J \cap S) R' + \mathfrak{m}_{R'} J$ directly and does not use flatness. `Singularity.T0HenselDescent.tensorProduct_lift_injective` proves that $R' \otimes_S B \to L$ is injective for a flat $S$-algebra $R'$, an $S$-subalgebra $B$ of the fraction field $F$ of $S$ and an injective map $R' \to L$ over $S$. This is the injectivity in step 4. The theorem, step 3 and the other parts of step 4 are not in Lean, because the affine models, the charts $A[I/f]$ and the rings $\mathcal{O}(A', I', \nu')$ are not in Lean.

*Proof.* Put $S = A_{\mathfrak{p}}$, $R' = A'_{\mathfrak{p}'}$, $\kappa = S/\mathfrak{m}_S$ and $J = I' R'$. By Lemma 14.15.2, part 2, $S \to R'$ is flat and local, $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$, and $R'/\mathfrak{m}_{R'} = \kappa$.

Case 1: $I' \not\subseteq \mathfrak{p}'$. Take $h \in I' \setminus \mathfrak{p}'$. Then $\nu'(h) = 0$, so $h$ is $\nu'$-minimal in $I'$, and $A' \subseteq A'[I'/h] \subseteq R'$. By Lemma 14.13.5, parts 2 and 3, $\mathcal{O}(A', I', \nu') = R'$. Put $I = A$ and $f = 1$. Then $B = A$, and $I R' = R' = J$. If $R'$ is regular, then $S$ is regular by Lemma 14.15.2, part 2.

Case 2: $I' \subseteq \mathfrak{p}'$.

Step 1: $R'/J$ is a quotient of $S$. Let $S'$ be the localization of $A'$ at $A \setminus \mathfrak{p}$. It is a finite $S$-module, and its maximal ideals are the ideals $\mathfrak{q} S'$ for the primes $\mathfrak{q}$ of $A'$ over $\mathfrak{p}$. By (Iso), $\mathfrak{p}' S'$ is the only one of them that contains $I' S'$. So the finite $S$-module $C = S'/I' S'$ is a local ring with maximal ideal $\mathfrak{p}' C$, and $C = C_{\mathfrak{p}'} = R'/J$. Since $J \subseteq \mathfrak{m}_{R'} = \mathfrak{m}_S R'$, we get $C/\mathfrak{m}_S C = R'/\mathfrak{m}_{R'} = \kappa$. So $C = S \cdot 1 + \mathfrak{m}_S C$, and Nakayama's lemma gives $C = S \cdot 1$. So $S \to R'/J$ is onto. Let $I_S = J \cap S$ be its kernel. Then $S/I_S \to R'/J$ is an isomorphism, and $I_S \subseteq \mathfrak{m}_S$.

Step 2: $J = I_S R'$. Put $J_0 = I_S R' \subseteq J$. The composite $S/I_S \to R'/J_0 \to R'/J$ is the isomorphism of Step 1. So, as $S$-modules, $R'/J_0$ is the direct sum of the image of $S/I_S$ and $J/J_0$. Apply $- \otimes_S \kappa$. We get $R'/(J_0 + \mathfrak{m}_S R') = R'/\mathfrak{m}_{R'} = \kappa$ on the left, and $\kappa \oplus (J/J_0) \otimes_S \kappa$ on the right. Counting dimensions over $\kappa$ gives $(J/J_0) \otimes_S \kappa = 0$, that is, $J/J_0 = \mathfrak{m}_S (J/J_0) = \mathfrak{m}_{R'}(J/J_0)$. The $R'$-module $J/J_0$ is finitely generated, so Nakayama's lemma over $R'$ gives $J = J_0$.

Step 3: the chart. Put $I = I_S \cap A$. Then $I S = I_S$, so $I R' = I_S R' = J$. The ideal $J$ is not $0$, because $I' \ne 0$ and $R'$ is a domain. So $I \ne 0$. Let $f \in I$ be $\nu$-minimal (Lemma 14.13.5, part 1), and let $h \in I'$ be $\nu'$-minimal. Each element of $J = I R'$ is a sum $\sum r_j a_j$ with $r_j \in R' \subseteq \mathcal{O}_{\nu'}$ and $a_j \in I$, so its value is at least $\nu(f)$. The same argument with $J = I' R'$ gives at least $\nu'(h)$. Since $f, h \in J$, we get $\nu'(f) = \nu'(h)$, and both are $\nu'$-minimal in $J$. The ring $R'[J/f]$ equals $R'[I/f]$, because $J = I R'$, and $R'[J/h]$ equals $R'[I'/h]$, because $J = I' R'$. By Lemma 14.13.5, part 3, for $R'$ and $J$, the local rings of $R'[I/f]$ and $R'[I'/h]$ at the centers of $\nu'$ are equal. The elements of $A' \setminus \mathfrak{p}'$ have the value $0$, so they lie outside the center of $\nu'$ on $A'[I'/h]$. So $A'[I'/h] \subseteq R'[I'/h]$, and $R'[I'/h]$ lies in the local ring of $A'[I'/h]$ at the center of $\nu'$. By Lemma 14.13.5, part 2, the local ring of $R'[I'/h]$ at the center is $\mathcal{O}(A', I', \nu')$. So $\mathcal{O}(A', I', \nu')$ is the local ring $T$ of $R'[I/f]$ at the center of $\nu'$.

Step 4: descent of regularity. The ring $B = A[I/f]$ is an affine model of $\nu$ with $A \subseteq B$ (Lemma 14.13.5, part 1). Let $\mathfrak{c}$ be its center. Put $B_S = S[I/f]$, the localization of $B$ at $A \setminus \mathfrak{p}$. Then $B \subseteq B_S \subseteq B_{\mathfrak{c}}$, so the local ring of $B_S$ at the center of $\nu$ is $B_{\mathfrak{c}}$ (Lemma 14.13.5, part 2). The map $R' \otimes_S B_S \to R'[I/f]$ is onto. It is injective, because $R'$ is flat over $S$ and $B_S \subseteq F$, and $R' \otimes_S F$ is the localization of $R'$ at $S \setminus \{0\}$, which lies in $F'$. So $R'[I/f] = R' \otimes_S B_S$ is flat over $B_S$. The center of $\nu'$ on $R'[I/f]$ meets $B_S$ in the center of $\nu$. So $B_{\mathfrak{c}} \to T$ is a flat local homomorphism. If $T = \mathcal{O}(A', I', \nu')$ is regular, then $B_{\mathfrak{c}}$ is regular by [Mat, Theorem 23.7 (i)]. $\square$

The proof uses (Iso) only in Step 1. There it makes $R'/J$ finite over $S$. In Theorem 14.13.6 the isolation condition (b) plays the same part: it makes the conjugate factors trivial near the center.

**Corollary 14.15.7 (two special cases).** Let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite with $F' = F(Z')$, let $A$ be adapted to $Z'$, and let $Z \subseteq A$ be finite.

1. Models. Let $B' \supseteq A'$ be a uniformizing model of $\nu'$ with $B' \subseteq A'_{\mathfrak{q}}$ for each other prime $\mathfrak{q}$ of $A'$ over $\mathfrak{p}$. Then $\nu$ has a uniformizing model $B \supseteq A$ for $Z$.
2. Modifications at the center. Let $I' \subseteq A'$ be an ideal with radical $\mathfrak{p}'$. If $\mathcal{O}(A', I', \nu')$ is regular, then $\nu$ has a uniformizing model $B \supseteq A$ for $Z$. In particular this holds if the blow-up of $\operatorname{Spec} A'$ along $\mathfrak{p}'$ is regular at the center of $\nu'$.

Status: proved here, given Theorem 14.15.6.

Lean: the commutative algebra of the proof is in tamnd/singularity-lean, for a ring $A'$ that is integral over $A$. For part 2, `Singularity.T0HenselDescent.not_le_of_radical_eq` proves that an ideal with radical $\mathfrak{p}'$ is not in another prime $\mathfrak{q}$ over the same prime of $A$. So the ideal has (Iso). For part 1, `Singularity.T0HenselDescent.exists_mem_forall_not_mem` gives a common denominator $h \ne 0$ of $b_1, \dots, b_m$ that is outside each prime of a finite set. Like the proof of part 1, the Lean statement also avoids the zero ideal, and it uses a nonzero denominator of each $b_i$. The corollary itself is not in Lean, because Theorem 14.15.6 is not in Lean.

*Proof.* 1. This is the proof of Corollary 14.13.7 without the group. Write $B' = A'[b_1, \dots, b_m]$, and let $D$ be the ideal of the $h \in A'$ with $h b_i \in A'$ for each $i$. For each other prime $\mathfrak{q}$, each $b_i$ has a denominator outside $\mathfrak{q}$, and the product of these denominators lies in $D \setminus \mathfrak{q}$. The ring $A'$ is a domain, and $D$ contains the product of nonzero denominators of $b_1, \dots, b_m$, so $D \not\subseteq (0)$. There are finitely many other primes, so prime avoidance applied to these primes and to the prime $(0)$ gives $h \in D$ outside all of them. In particular $h \ne 0$, also when there is no other prime $\mathfrak{q}$. Put $I' = (h, h b_1, \dots, h b_m)$. It has (Iso), because $h \in I'$. By Lemma 14.13.5, part 5, $A'[I'/h] = B'$, so $\mathcal{O}(A', I', \nu')$ is the local ring of $B'$ at the center of $\nu'$, and it is regular. Theorem 14.15.6 applies.

2. If $I' \subseteq \mathfrak{q}$ for another prime $\mathfrak{q}$ over $\mathfrak{p}$, then $\mathfrak{p}' = \sqrt{I'} \subseteq \mathfrak{q}$. This contradicts incomparability [Mat, Theorem 9.3]. So $I'$ has (Iso), and Theorem 14.15.6 applies. $\square$

Proposition 9.86.8 is the form of Theorem 14.15.6 for states. With $I$ and $f$ as constructed in its proof, the local ring $T = \mathcal{O}(A', I', \nu')$ is essentially étale over $B_{\mathfrak{c}}$ with the same residue field, $T \cap F = B_{\mathfrak{c}}$, and a state $(T, D_T)$ of $F'$ whose parameters lie in $T^\times \cdot F$ descends to a state of $F$ that solves the same problems.

### The isolation statement

**Definition 14.15.8 (the descent statements).** Fix $F'$ as in the setting.

1. HD($F'/F$) is statement 2 of Remark 14.14.16 for $F \subseteq F'$: if $\nu'$ has local uniformization on $F'$, then $\nu$ has local uniformization on $F$.
2. Iso($F'/F$) is the statement: for each finite $Z' \subseteq \mathcal{O}_{\nu'}$ with $F' = F(Z')$ and each affine model $A$ of $\nu$ adapted to $Z'$ such that $\nu'$ has a uniformizing model $B' \supseteq A'$, there is a nonzero ideal $I' \subseteq A'$ with (Iso) of Theorem 14.15.6 such that $\mathcal{O}(A', I', \nu')$ is regular.

Status: definitions. HD($F'/F$) and Iso($F'/F$) are open in general.

Lean: not in Lean.

**Corollary 14.15.9 (isolation gives the descent).** If $\nu'$ has local uniformization on $F'$ and Iso($F'/F$) holds, then $\nu$ has local uniformization on $F$. So Iso($F'/F$) implies HD($F'/F$).

Status: proved here, given Lemma 14.15.2 and Theorem 14.15.6. We do not know whether HD($F'/F$) implies Iso($F'/F$). Proposition 14.21.5, part 4, gives the descent step of Theorem 14.15.6 under a weaker condition (Ext) in place of (Iso), and Corollary 14.21.9 shows that for Galois $F'/F$ the statement HD($F'/F$) is equivalent to the equivariant statement EqLU($F'/F$). Theorem 14.22.9 gives HD($F'/F$) from the statement ItIso($F'/F$) of iterated isolation, which Iso($F'/F$) implies.

Lean: not in Lean.

*Proof.* Let $Z \subseteq \mathcal{O}_\nu$ be finite, and fix a finite $Z' \subseteq \mathcal{O}_{\nu'}$ with $F' = F(Z')$. Let $A \supseteq Z$ be adapted to $Z'$ (Lemma 14.15.2, part 1). Local uniformization on $F'$ for a finite set of generators of $A'$ gives a uniformizing model $B' \supseteq A'$. Iso($F'/F$) gives an ideal $I'$ with (Iso) and with $\mathcal{O}(A', I', \nu')$ regular. Theorem 14.15.6 gives a uniformizing model $B \supseteq A$ for $Z$. $\square$

Iso($F'/F$) is the analogue of the statement IEU($p$) of Definition 14.13.15 for an extension inside the henselization. It has no equivariance condition. In Section 14.13 the field $F_2$ is a constant field extension. Here $F'/F$ can be any finite extension inside $h(F)$. Iso($F'/F$) asks for all adapted models, and this matters. For one model it is empty: if $\nu$ has local uniformization on $F$, then some adapted $A$ is regular at its center, and the unit ideal $I' = A'$ has (Iso) with $\mathcal{O}(A', A', \nu') = A'_{\mathfrak{p}'}$ regular.

### Examples

**Example 14.15.10 (two branches through one point).** Let $k$ be a field of characteristic different from 2, and let $F = k(x, y, w)$. Let $s = \sqrt{1 + x} \in k[[x]]$ be the series with constant term 1. The map $k[x, y, w] \to k[[x, z, w]]$ with $x \mapsto x$, $y \mapsto z + x s$ and $w \mapsto w$ is injective, because it is the restriction of a change of coordinates of $k[[x, y, w]]$. Let $\nu$ be the restriction to $F$ of the monomial valuation of $k[[x, z, w]]$ with $\nu(x) = 1$, $\nu(z) = 7$ and $\nu(w) = 5$. Then $\nu(y) = 1$, and $z = y - xs$ has $\nu(z) = 7$.

The polynomial $T^2 - (1 + x)$ has the residue $T^2 - 1$, with the simple root $1$. By Hensel's lemma it has a root in $h(F)$ with residue $1$. Put $F' = F(s)$, a quadratic extension of $F$. Its two extensions of $\nu$ are conjugate under $s \mapsto -s$ [EP, Theorem 3.2.15], and they give $s$ the residues $1$ and $-1$. The restriction $\nu'$ of the monomial valuation of $k[[x, z, w]]$ gives $s$ the residue $1$. So $\nu'$ is the extension of $\nu$ that comes from $F' \subseteq h(F)$.

Let $A = k[x, y, w]$, with center $\mathfrak{p} = (x, y, w)$. The ring $A_{\mathfrak{p}}$ is regular, so it is normal. The ring $A_{\mathfrak{p}}^h$ is henselian, so it contains a root of $T^2 - (1 + x)$ with residue $1$, and its image in $h(F)$ is $s$. So $A$ is adapted to $Z' = \{s\}$. Here $F' = k(s, y, w)$ with $x = s^2 - 1$, and $A' = k[s, y, w]$, a polynomial ring that is integral over $A$. The center of $\nu'$ is $\mathfrak{p}' = (s - 1, y, w)$, because $\nu'(s - 1) = \nu(x) - \nu'(s + 1) = 1$. The other prime over $\mathfrak{p}$ is $\mathfrak{q} = (s + 1, y, w)$.

Let $I' = (y - xs, w) \subseteq A'$. Then $\nu'(y - xs) = 7$ and $\nu'(w) = 5$, so $w$ is $\nu'$-minimal. With $t = (y - xs)/w$ we get $y = (s^2 - 1)s + wt$, and $A'[I'/w] = k[s, w, t]$ is a polynomial ring. The value $\nu'(t) = 2$ is positive, so the center is $(s - 1, w, t)$, and $\mathcal{O}(A', I', \nu')$ is regular. But $y - xs = y - (s - 1)(s + 1)s$ lies in $\mathfrak{q}$, and so does $w$. So $I' \subseteq \mathfrak{q}$, and $I'$ does not have (Iso).

The trace $I' \cap A$ is $(f, w)$ with $f = y^2 - x^2(1 + x)$. Indeed, $A'/I' = k[s]$, and the map $A \to k[s]$ sends $x \mapsto s^2 - 1$, $y \mapsto (s^2 - 1)s$ and $w \mapsto 0$. Its kernel contains $w$ and $f$. The kernel of the induced map $k[x, y] \to k[s]$ is a prime of height one, because its image $k[s^2 - 1, (s^2 - 1)s]$ has dimension one. The polynomial $f$ lies in it and is irreducible, because $x^2(1 + x)$ is not a square in $k(x)$. So that kernel is $(f)$, and $I' \cap A = (f, w)$. In $k[[x, z, w]]$ we have $f = z(z + 2xs)$, so $\nu(f) = 8 > 5 = \nu(w)$, and $w$ is $\nu$-minimal in $(f, w)$. The chart $A[f/w]$ is $k[x, y, w, T]/(wT - f)$, with the center $(x, y, w, T)$, since $\nu(f/w) = 3$. The relation $wT - f$ lies in the square of the maximal ideal, so this chart is singular at the center. The ideal $(f, w) A'_{\mathfrak{p}'}$ is not $I' A'_{\mathfrak{p}'}$. To see this, work modulo $w$. The ring $A'_{\mathfrak{p}'}/wA'_{\mathfrak{p}'} = k[s, y]_{(s - 1, y)}$ is a regular local ring, so it is a domain. In it, $I'$ gives the ideal generated by $y - xs$, and $(f, w)$ gives the ideal generated by $f = (y - xs)(y + xs)$. The element $y - xs$ is not $0$, and $y + xs = y + (s^2 - 1)s$ lies in the maximal ideal $(s - 1, y)$, so it is not a unit. If $y - xs$ were a multiple $af$, then $1 = a(y + xs)$, which is false. So the two images differ, and so do the two ideals. So the trace $I' \cap A$ does not have the property $I A'_{\mathfrak{p}'} = I' A'_{\mathfrak{p}'}$ of Theorem 14.15.6. Step 1 of that proof fails too: the image of $A_{\mathfrak{p}}$ in $A'_{\mathfrak{p}'}/I' A'_{\mathfrak{p}'} = k[s]_{(s - 1)}$ is the local ring of $k[s^2 - 1, (s^2 - 1)s]$ at the node, and it does not contain $s$.

Statement 2 is not at stake here, because $A$ is regular. An approximation of $s$ also gives a regular chart downstairs. Let $s_N \in k[x]$ be the truncation of $s$ at degree $N \ge 6$. Then $\nu(y - x s_N) = \nu(z + x(s - s_N)) = 7$, and $A[(y - x s_N)/w] = k[x, w, t_N]$ with $t_N = (y - x s_N)/w$ is a polynomial ring with the center $(x, w, t_N)$. The example shows only that a regular modification upstairs need not have a regular trace downstairs when it meets two primes over the center.

**Remark 14.15.11 (the test valuations).** In Remark 14.14.16 the fields are $F_n = F(u^{\ell^{-n}})$, with $F \subseteq F_n \subseteq h(F)$ by Theorem 14.14.13, part 1. The field $k = \bar{\mathbb{F}}_p$ contains the $\ell^n$-th roots of unity, so $F_n/F$ is a Kummer extension, and it is Galois. If statement 1 of Remark 14.14.16 holds, then M($F_n$) holds for large $n$, and $\nu$ has local uniformization on $F_n$ by Lemma 3.45.6. Then Iso($F_n/F$) for one large $n$ gives local uniformization on $F$ (Corollary 14.15.9). By Corollary 14.15.4, HD($F_n/F$) gives HD($F_m/F$) for each $m \le n$. The other primes over the center play the part of the conjugate centers in the split case of Corollary 14.13.8, part 2, and there, too, isolation is all of the difficulty. So the test valuations still need both statements of Remark 14.14.16, and statement 2 can be replaced by Iso($F_n/F$) for one large $n$. Section 14.16 attacks Iso($F_n/F$). It shows that Iso is a condition on the denominators of a regular model (Theorem 14.16.3), and for Example 14.9.20, whose value group has rational rank one, it reduces Iso($F_n/F$) to the controlled monomialization DM($F_n$) of Definition 14.16.7 (Corollary 14.16.10). DM($F_n$) is open.

Status: a remark. It adds no claim beyond the cited results.

Lean: not in Lean.

**Remark 14.15.12 (the literature).** We looked for statement 2 in five places, and we did not find it.

1. Knaf and Kuhlmann [KK05, Lemma 5.1] carry local uniformization from $E$ up to a finite extension $F$ inside the absolute inertia field of $E$, with a local-étale map of the local rings. This is an ascent. It covers Proposition 14.15.3 in their setting. [KK05, Theorem 1.1] is the theorem on Abhyankar places.
2. Knaf and Kuhlmann [KK09, Proposition 3.5] build a tower of models from a uniformization of $L$ and a uniformization of $F$ relative to $L$. [KK09, Lemma 3.7] shows that $\mathcal{O}_P$ is local-étale over $\mathcal{O}_L$ if and only if $F$ lies in the absolute inertia field of $L$. Both are used to go up. [KK09, Corollary 1.3] gives, in characteristic 0, local uniformization on a finite extension of $F$ that lies in the henselization. The authors say that it can be considered a weak version of the result of Zariski. It goes up from $F$ to $F'$. It does not come back down.
3. Kuhlmann and Novacoski [KN13, Theorem 1.2] give a henselian generator, and [KN13, Proposition 4.1] shows that henselian elements over a regular local ring give a regular local ring. [KN13, Theorems 1.8 and 1.9] carry local uniformization from $K(T)$ to a subfield of $K(T)^i$. These are ascent results.
4. Temkin [Tem13, Section 1.4] defines descent local uniformization: for a valued subfield $L$ of $K$ with $[K : L]$ finite and an affine model $Y$ of $L^\circ$, find a refinement $Y' \to Y$ such that $K$ is centered on a regular point of the normalization of $Y'$ in $K$. By Proposition 14.15.5 this is exactly local uniformization on $F$, when $L = F$ and $K = F' \subseteq h(F)$. [Tem13, Remark 4.1.3] says that the proof of [Tem13, Theorem 1.3.2] had to prove the descent form inside the induction, and [Tem13, Theorem 4.1.1] proves a simultaneous inseparable log form for valuations of height one. [Tem13, Remark 1.5.2] and [Tem13, Section 4.2] say that the stronger forms are not proved for higher height. Temkin treats the descent form as stronger than local uniformization, and he does not reduce it to local uniformization on $K$.
5. Novacoski and Spivakovsky [NS14, Theorem 1.1] reduce local uniformization to rank one. Their paper does not treat a descent along the henselization.

Status: a remark. It reports what we read. We checked the theorem numbers against the arXiv versions: math/0304159 for [KK05], math/0702856 for [KK09], 1311.6155 for [KN13], 0804.1554 for [Tem13] and 1204.4751 for [NS14].

Lean: not in Lean.

### Exercises

1. Let $A$ be adapted to $Z'$. Show that each regular system of parameters of $A_{\mathfrak{p}}$ is a regular system of parameters of $A'_{\mathfrak{p}'}$ when $A_{\mathfrak{p}}$ is regular. Hint: Lemma 3.45.7, part 5.
2. In Example 14.15.10, put $I'' = (y - xs, w, (s - 1)^5)$. Show that $I''$ has (Iso) and that $\mathcal{O}(A', I'', \nu')$ is regular. Hint: $(s - 1)^5 \notin \mathfrak{q}$, $w$ is still $\nu'$-minimal, and $v = (s - 1)^5/w$ has the value $0$ and a residue that is transcendental over $k$, so $v$ is a unit at the center and the center of $k[s, w, t, v]/(wv - (s - 1)^5)$ is $(s - 1, w, t)$.
3. In Example 14.15.10, show that the automorphism $s \mapsto -s$ of $A'$ over $A$ exchanges $\mathfrak{p}'$ and $\mathfrak{q}$, and that $I' \cap \sigma(I') \cap A = (f, w)$. Hint: $\sigma(I') = (y + xs, w)$.
4. Assume that for each finite $Z' \subseteq \mathcal{O}_{\nu'}$ with $F' = F(Z')$ and each $A$ adapted to $Z'$, the prime $\mathfrak{p}'$ is the only prime of $A'$ over $\mathfrak{p}$. Show that Iso($F'/F$) and HD($F'/F$) hold. Hint: Corollary 14.15.7, part 1, where the condition on $B'$ is empty.

### What this section does not prove

- It does not prove statement 2 of Remark 14.14.16, HD($F'/F$) or Iso($F'/F$) for any extension $F'/F$ where they are not trivial.
- It does not prove statement 1 of Remark 14.14.16. The test valuations still need both statements, with Iso($F_n/F$) as a sufficient form of statement 2.
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- It does not decide whether HD($F'/F$) implies Iso($F'/F$). Section 14.16 proves the implication only under the extra statement DM($F$) and for value groups of rational rank one (Theorem 14.16.8).
- Nothing in this section is in Lean.

### Status

- Definitions 14.15.1 and 14.15.8: definitions. HD($F'/F$) and Iso($F'/F$): open.
- Lemma 14.15.2: proved here, given Lemmas 3.45.7 and 3.45.8.
- Proposition 14.15.3 and Corollary 14.15.4: proved here, given Lemma 14.15.2, Lemma 14.13.5 and fact (a) of Section 3.45.
- Proposition 14.15.5: proved here, given Lemma 14.15.2.
- Theorem 14.15.6 and Corollaries 14.15.7 and 14.15.9: proved here, given Lemma 14.15.2, Lemma 14.13.5 and [Mat, Theorems 9.3 and 23.7 (i)].
- Example 14.15.10: elementary.
- Remarks 14.15.11 and 14.15.12: remarks.
- Outside reading: [KK05], [KK09], [KN13], [Tem13] and [NS14], at the places listed in Remark 14.15.12. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The proof of Theorem 14.15.6 follows the proof of Theorem 14.13.6. Lemma 3.45.7 takes the place of the Galois group: it makes $S \to A'_{\mathfrak{p}'}$ flat with the same residue field and with $\mathfrak{m}_S A'_{\mathfrak{p}'}$ maximal, and this is what Steps 1 and 2 use. The other primes over the center play the part of the conjugate centers of Section 14.13.

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS (4) 38 (2005), 833-846, arXiv math/0304159. Used: Lemma 5.1 and Theorem 1.1, in Remark 14.15.12, for comparison only.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Corollary 1.3, Proposition 3.5 and Lemma 3.7, in Remark 14.15.12, for comparison only.
- [KN13] F.-V. Kuhlmann and J. Novacoski, Henselian elements, with an appendix by H. Knaf, J. Algebra 418 (2014), 44-65, arXiv 1311.6155. Used: Theorems 1.2, 1.8 and 1.9 and Proposition 4.1, in Remark 14.15.12, for comparison only.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Section 1.4, Remarks 1.5.2 and 4.1.3, Theorems 1.3.2 and 4.1.1 and Section 4.2, in Proposition 14.15.5 and Remark 14.15.12, for comparison only.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1, in Remark 14.15.12, for comparison only.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 9.3, incomparability, in the setting and in Corollary 14.15.7; Theorem 23.7 (i), the descent of regularity along a flat local homomorphism, in Theorem 14.15.6.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Corollary 13.13, the finiteness of integral closure, in the setting, Lemma 14.15.2 and Proposition 14.15.5.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15 (conjugacy of extensions), in Example 14.15.10. We checked the number through sources that quote it, and not against the book.
