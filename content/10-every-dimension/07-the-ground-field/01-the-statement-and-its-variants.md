---
title: "The statement and its variants"
nodes: [SG0000001H, SG0000000C]
sources: [CP19, Lip78, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement and its variants

This section states target G7 in every dimension and fixes the forms of it that the rest of the chapter uses. The ground field step $\mathrm{GF}_m(p)$ says that local uniformization in transcendence degree $m$ over the algebraically closed fields of characteristic $p$ gives local uniformization in transcendence degree $m$ over every field of characteristic $p$. We state the global form, the pointwise form and the two layers, with their Lean names, and prove the elementary relations between them (Proposition 7.1.4). Then we recall from Volume 9 how $\mathrm{GF}_m(p)$ splits into two descents along the constants: the inseparable descent $\mathrm{D}^{\mathrm{ins}}_m(p)$ and the Galois descent $\mathrm{D}^{\mathrm{Gal}}_m(p)$ (Theorem 7.1.7). Last, we show that both descents are descents along a torsor under a finite group scheme, étale in the Galois case and infinitesimal in the inseparable case (Proposition 7.1.9). This difference explains why the two halves need different tools. Sections 7.2 and 7.3 treat the two halves, and Section 7.4 lists what stays open. We did not run Lean for this section.

### Setting

Fix a prime $p$. Let $k$ be a field of characteristic $p$, and let $\bar k$ be an algebraic closure of $k$. A *function field* $F/k$ of transcendence degree $m$ is a finitely generated field extension of transcendence degree $m$. A *valuation of $F/k$* is a valuation $\nu$ of $F$ that is trivial on $k$. We write $\mathcal{O}_\nu$, $\mathfrak{m}_\nu$, $\Gamma_\nu$ and $\kappa_\nu$ for its ring, its maximal ideal, its value group and its residue field. We fix an algebraic closure $\Omega$ of $F$ that contains $\bar k$. For a field $k_2$ with $k \subseteq k_2 \subseteq \bar k$ we write $F_2 = F[k_2]$ for the composite of $F$ and $k_2$ inside $\Omega$. These are the conventions of Volume 9, Sections 14.5 and 14.10.

### Local uniformization over a field

**Definition 7.1.1 (models and local uniformization over a field).** Let $F/k$ be a function field and $\nu$ a valuation of $F/k$.

1. An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A \subseteq F$ with $\operatorname{Frac} A = F$. If $A \subseteq \mathcal{O}_\nu$, the *center* of $\nu$ on $A$ is $\mathfrak{q} = \mathfrak{m}_\nu \cap A$.
2. Let $Z \subseteq \mathcal{O}_\nu$ be finite. A *uniformizing model over $k$ for $Z$* is an affine model $A$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{q}}$ is a regular local ring.
3. The valuation $\nu$ has *local uniformization over $k$* if it has a uniformizing model over $k$ for each finite $Z \subseteq \mathcal{O}_\nu$.
4. $\mathrm{LU}(p, m)$ is the statement: for each field $k$ of characteristic $p$, each function field $F/k$ of transcendence degree $m$ and each valuation $\nu$ of $F/k$, $\nu$ has local uniformization over $k$. $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and $\mathrm{LU}^{\mathrm{perf}}(p, m)$ are the same statements for $k$ algebraically closed and for $k$ perfect.

Status: a definition. It is Volume 9, Definition 14.5.1, and the form of Definition 5.1.1.

Lean: part 2 is `Singularity.HasRegularCenter k V Z`, part 3 is `Singularity.HasLocalUniformization k V`. Part 4 over one field $k$ is `Singularity.General.G7GroundField.LocalUniformizationAtFieldInDim k m`. The three forms of part 4 are `Singularity.LocalUniformizationInDim p m`, `Singularity.LocalUniformizationAlgClosedInDim p m` and `Singularity.LocalUniformizationPerfectInDim p m`.

If $k_1$ is a finite extension of $k$ inside $F$, then a uniformizing model over $k_1$ is also a uniformizing model over $k$, because a finitely generated $k_1$-algebra is a finitely generated $k$-algebra. So for local uniformization we can replace $k$ by its algebraic closure in $F$, and we often assume that $k$ is algebraically closed in $F$.

### The ground field step

**Definition 7.1.2 (the ground field step and its forms).** Let $p$ be a prime and $m \ge 0$.

1. The *ground field step* $\mathrm{GF}_m(p)$ is the statement: $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies $\mathrm{LU}(p, m)$. This is the *global form*.
2. For a field $k$ of characteristic $p$, the *step at $k$* is the statement: if local uniformization holds in transcendence degree $m$ over $\bar k$, then it holds in transcendence degree $m$ over $k$. The *pointwise form* of $\mathrm{GF}_m(p)$ is the step at $k$ for each field $k$ of characteristic $p$.
3. The *first layer* $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_m(p)$ is the statement: $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies $\mathrm{LU}^{\mathrm{perf}}(p, m)$. The *second layer* $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_m(p)$ is the statement: $\mathrm{LU}^{\mathrm{perf}}(p, m)$ implies $\mathrm{LU}(p, m)$.
4. Target G7 is the statement: $\mathrm{GF}_m(p)$ holds for each prime $p$ and each $m \ge 0$.

Status: a definition. Part 1 and part 3 are Volume 9, Definition 14.5.2, where $\mathrm{GF}_m(p)$ is written $\mathrm{G}_m(p)$. Part 2 is the form that a proof will likely take.

Lean: in the namespace `Singularity.General.G7GroundField`, part 1 is `GroundFieldInDim p m`, part 2 is `GroundFieldAtField k m` and `GroundFieldPointwiseInDim p m`, part 3 is `GroundFieldAcPerfInDim p m` and `GroundFieldPerfAllInDim p m`, and part 4 is `Singularity.General.G7` with `g7_iff`. For $m = 4$ the second layer is `Singularity.LocalUniformizationOfPerfectFour` (`localUniformizationOfPerfectFour_iff`). These names are on the main branch of tamnd/singularity-lean (tamnd/singularity-lean#1276), not yet in a release.

The global form is an implication between two statements that each quantify over all fields. The pointwise form fixes the field first, and it is the stronger form.

**Remark 7.1.3 (why the step is needed).** Local uniformization over $\bar k$ does not give local uniformization over $k$ by a formal argument, for two reasons. First, a uniformizing model over $\bar k$ uses finitely many constants, and these constants generate a finite extension $k_2$ of $k$ that need not be $k$ (Proposition 7.1.6). Second, regularity does not descend along a purely inseparable extension of the constants, and it does not go up along it either: Example 7.1.10 gives a curve over $k = \mathbb{F}_p(t)$ that is regular over $k$ and singular over $k(t^{1/p})$. So a uniformizing model over $k$ does not give one over $k^{1/p}$ by base change, and a uniformizing model over $k^{1/p}$ has no obvious form over $k$.

Status: a remark. Its claims are proved in Proposition 7.1.6 and Example 7.1.10.

**Proposition 7.1.4 (the elementary relations).** Let $p$ be a prime and $m \ge 0$.

1. The pointwise form of $\mathrm{GF}_m(p)$ implies the global form.
2. $\mathrm{GF}_m(p)$ holds if and only if both layers $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_m(p)$ and $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_m(p)$ hold.
3. $\mathrm{LU}(p, m)$ implies $\mathrm{GF}_m(p)$. Also $\mathrm{LU}(p, m)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and $\mathrm{GF}_m(p)$ hold.
4. $\mathrm{GF}_m(p)$ holds for $m \le 1$, and, given the cited theorems in transcendence degree 2 and 3, for $m \le 3$.

Status: parts 1 to 3 are proved here, elementary. Part 4 for $m \le 1$ is elementary. Part 4 for $m = 2, 3$ cites local uniformization in transcendence degree 2 over every field (Lipman, [Lip78], Volume 9, Section 13.6) and in transcendence degree 3 over every field (Cossart-Piltant, [CP19, Theorem 1.1]); together they are Volume 9, Theorem 13.6.6.

Lean: in the namespace `Singularity.General.G7GroundField`, part 1 is `groundFieldInDim_of_pointwise`, part 2 is `groundFieldInDim_iff_acPerf_and_perfAll`, part 3 is `groundFieldInDim_of_localUniformizationInDim` and `localUniformizationInDim_iff_algClosed_and_groundFieldInDim`, and part 4 is `groundFieldInDim_le_one` and `groundFieldInDim_le_three_of_cited`. In the last theorem the two cited theorems are the named hypotheses `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`. On the main branch (tamnd/singularity-lean#1276), not yet in a release.

*Proof.* 1. Assume the pointwise form and $\mathrm{LU}^{\mathrm{ac}}(p, m)$. Let $k$ be a field of characteristic $p$. The field $\bar k$ is algebraically closed of characteristic $p$, so local uniformization holds in transcendence degree $m$ over $\bar k$. The step at $k$ gives it over $k$. So $\mathrm{LU}(p, m)$ holds.

2. Assume $\mathrm{GF}_m(p)$. If $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds, then $\mathrm{LU}(p, m)$ holds, and it contains $\mathrm{LU}^{\mathrm{perf}}(p, m)$. This is the first layer. If $\mathrm{LU}^{\mathrm{perf}}(p, m)$ holds, then $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds, because an algebraically closed field is perfect, and so $\mathrm{LU}(p, m)$ holds. This is the second layer. Conversely, the two layers compose to $\mathrm{GF}_m(p)$.

3. An implication with a true conclusion is true, so $\mathrm{LU}(p, m)$ gives $\mathrm{GF}_m(p)$. Also $\mathrm{LU}(p, m)$ contains $\mathrm{LU}^{\mathrm{ac}}(p, m)$. Conversely, $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and $\mathrm{GF}_m(p)$ give $\mathrm{LU}(p, m)$ by modus ponens.

4. By part 3, it is enough to know $\mathrm{LU}(p, m)$. For $m = 0$ the field $F$ is finite over $k$, the valuation is trivial, and $A = F$ is a uniformizing model for each $Z$. For $m = 1$ choose generators $z_1, \dots, z_r \in \mathcal{O}_\nu$ of $F$ over $k$ (replace a generator $z$ by $1/z$ if $\nu(z) < 0$). The integral closure of $k[Z, z_1, \dots, z_r]$ in $F$ is a finitely generated $k$-algebra of dimension 1 that lies in $\mathcal{O}_\nu$, and it is normal, so its local ring at the center is regular. For $m = 2, 3$ the statement is the cited theorem. $\square$

So target G7 is open exactly in transcendence degree $m \ge 4$. In the plan of Chapter 0, target G7 fills the field `ground` of the assembly `Singularity.T0OpenInDim.T0OpenKernelsInDim` (Lean: `Singularity.General.G7GroundField.groundFieldInDim_of_t0OpenKernelsInDim` and `t0OpenKernelsInDim_of_g7`).

### Descent along the constants

**Definition 7.1.5 (the descents along the constants).** Let $p$ be a prime and $m \ge 0$.

1. $\mathrm{D}^{\mathrm{c}}_m(p)$ is the statement: for each field $k$ of characteristic $p$, each function field $F/k$ of transcendence degree $m$, each finite extension $k_2$ of $k$ inside $\bar k$, each valuation $\nu$ of $F/k$ with an extension $\nu_2$ to $F_2 = F[k_2]$, and each finite $Z \subseteq \mathcal{O}_\nu$: if $\nu_2$ has a uniformizing model over $k_2$ for $Z$, then $\nu$ has a uniformizing model over $k$ for $Z$.
2. The *inseparable descent* $\mathrm{D}^{\mathrm{ins}}_m(p)$ is the case of $\mathrm{D}^{\mathrm{c}}_m(p)$ with $k_2 = k' = k(\alpha)$, where $\alpha^p = a \in k \setminus k^p$. Here $F' = F[k']$, and $\nu'$ is the only extension of $\nu$ to $F'$.
3. The *Galois descent* $\mathrm{D}^{\mathrm{Gal}}_m(p)$ is the case of $\mathrm{D}^{\mathrm{c}}_m(p)$ with $k$ perfect and $k_2/k$ finite Galois, with group $H$.
4. The *inert Galois descent* $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_m(p)$ is the case of $\mathrm{D}^{\mathrm{Gal}}_m(p)$ in which $\nu$ has exactly one extension to $F_2$. The *split descent* $\mathrm{D}^{\mathrm{spl}}_m(p)$ is the case of $\mathrm{D}^{\mathrm{c}}_m(p)$ with $k$ perfect and algebraically closed in $F$, and $k_1/k$ finite separable, such that for each $\lambda \in k_1$ there is $c \in \mathcal{O}_\nu$ with $\lambda - c \in \mathfrak{m}_{\nu_1}$.

Status: a definition. Parts 1 to 4 are Volume 9, Definitions 14.5.13, 14.10.2 and 14.13.9. All four statements hold for $m \le 3$ by Proposition 7.1.4, part 4, because each is implied by $\mathrm{LU}(p, m)$. All four are open for $m \ge 4$.

Lean: part 2 is `Singularity.General.G7GroundField.DescentInsInDim p m` and part 3 is `Singularity.General.G7GroundField.DescentGalInDim p m` (tamnd/singularity-lean#1276, on main, not yet in a release). In both, the composite $F[k_2]$ is any field generated over $F$ by an image of $k_2$; the docstring of the Lean file explains why this is the statement of the handbook. Parts 1 and 4 are not stated in Lean.

In the split case the constants of $k_1$ add nothing to the residue field: each of them is congruent to an element of $\mathcal{O}_\nu$ modulo $\mathfrak{m}_{\nu_1}$. In the inert case $\nu$ has one extension, and the decomposition group is all of $H$. Section 7.2 shows that these are the two extreme cases of one decomposition.

**Proposition 7.1.6 (from $\bar k$ to a finite extension).** Let $F/k$ be a function field, $\nu$ a valuation of $F/k$, $\bar\nu$ an extension of $\nu$ to $\bar F = F[\bar k]$ with local uniformization over $\bar k$, and $Z \subseteq \mathcal{O}_\nu$ finite. Then there are a finite extension $k_2$ of $k$ inside $\bar k$ and a uniformizing model over $k_2$ for $Z$ of $\nu_2 = \bar\nu|_{F_2}$. So $\mathrm{D}^{\mathrm{c}}_m(p)$ implies $\mathrm{GF}_m(p)$.

Status: cited, Volume 9, Propositions 14.5.12 and 14.5.14. The proof there is a limit argument, with descent of regularity along the faithfully flat map from the local ring over $k_2$ to the local ring over $\bar k$ [Mat, Theorem 23.7(i)].

Lean: not in Lean.

*Sketch.* A uniformizing model $\bar A$ over $\bar k$ for $Z$ is generated by finitely many elements of $\bar F$, and each is a quotient of elements of $F \otimes_k \bar k$ that involve finitely many constants. Let $k_2$ be the field that $k$ and these constants generate, and let $A_2 \subseteq F_2$ be the $k_2$-algebra that the same generators generate. Then $\bar A = A_2 \otimes_{k_2} \bar k$ after a finite enlargement of $k_2$, the local ring of $\bar A$ at the center is faithfully flat over the local ring of $A_2$, and regularity descends. $\square$

**Theorem 7.1.7 (the ground field step as two descents).** Let $p$ be a prime and $m \ge 0$.

1. $\mathrm{LU}^{\mathrm{perf}}(p, m)$ and $\mathrm{D}^{\mathrm{ins}}_m(p)$ imply $\mathrm{LU}(p, m)$. So $\mathrm{D}^{\mathrm{ins}}_m(p)$ implies the second layer $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_m(p)$.
2. $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and $\mathrm{D}^{\mathrm{Gal}}_m(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, m)$. So $\mathrm{D}^{\mathrm{Gal}}_m(p)$ implies the first layer $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_m(p)$.
3. Assume $\mathrm{LU}^{\mathrm{ac}}(p, m)$. Then $\mathrm{LU}(p, m)$, and so $\mathrm{GF}_m(p)$, holds if and only if $\mathrm{D}^{\mathrm{ins}}_m(p)$ and $\mathrm{D}^{\mathrm{Gal}}_m(p)$ both hold.
4. $\mathrm{D}^{\mathrm{Gal}}_m(p)$ holds if and only if $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_m(p)$ and $\mathrm{D}^{\mathrm{spl}}_m(p)$ both hold.

Status: cited. Parts 1 to 3 are Volume 9, Theorem 14.10.3, and part 4 is Volume 9, Proposition 14.13.10. Both are proved there, elementary, given Proposition 7.1.6 and the facts on purely inseparable towers of Lemma 5.1.2.

Lean: the direction from $\mathrm{LU}^{\mathrm{ac}}$ and $\mathrm{GF}_m(p)$ to the two descents in part 3 is `Singularity.General.G7GroundField.descentInsInDim_and_descentGalInDim_of_groundFieldInDim`, with `descentInsInDim_of_localUniformizationInDim` and `descentGalInDim_of_localUniformizationInDim` (tamnd/singularity-lean#1276, on main, not yet in a release). The other direction, and parts 1, 2 and 4, are not in Lean.

*Sketch.* 1. Given an instance over $k$, local uniformization over $k^{\mathrm{perf}}$ and the limit argument of Proposition 7.1.6 give a uniformizing model over a finite purely inseparable extension $k_2$ of $k$. By Lemma 5.1.2, part 3, there is a tower $k = L_0 \subset L_1 \subset \dots \subset L_N = k_2$ with $L_l = L_{l-1}(\gamma_l)$ and $\gamma_l^p \in L_{l-1} \setminus L_{l-1}^p$. Apply $\mathrm{D}^{\mathrm{ins}}_m(p)$ $N$ times, from the top down.

2. For $k$ perfect, $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and Proposition 7.1.6 give a uniformizing model over a finite extension $k_2$ of $k$. It is separable, and its normal closure $k_3$ is Galois. A uniformizing model $A_2$ over $k_2$ gives the uniformizing model $A_2[k_3]$ over $k_3$, because $A_2[k_3]$ is étale over $A_2$ (Lemma 7.2.1 with $k_2$ in place of $k$). Apply $\mathrm{D}^{\mathrm{Gal}}_m(p)$ once.

3. Parts 1 and 2 give one direction. For the other, $\mathrm{LU}(p, m)$ gives the conclusion of each instance of each descent.

4. The inert and split statements are special cases of $\mathrm{D}^{\mathrm{c}}_m(p)$ over a perfect field, and each is implied by $\mathrm{LU}(p, m)$ given $\mathrm{LU}^{\mathrm{ac}}$. For the converse, in Volume 9 an instance of $\mathrm{D}^{\mathrm{Gal}}$ is factored through the decomposition field $k_d$ of $\nu_2$: the step $k_d \subseteq k_2$ is inert, and the step $k \subseteq k_d$ is split. $\square$

So, given $\mathrm{LU}^{\mathrm{ac}}(p, m)$, the open part of $\mathrm{GF}_m(p)$ is the conjunction of three descent statements, each along one extension of the constants:

$$\mathrm{GF}_m(p) \iff \mathrm{D}^{\mathrm{Gal},\mathrm{in}}_m(p) \wedge \mathrm{D}^{\mathrm{spl}}_m(p) \wedge \mathrm{D}^{\mathrm{ins}}_m(p).$$

**Remark 7.1.8 (dimension 4).** In transcendence degree 4, Volume 9, Corollary 14.10.20, shows that only the valuations of *reduced type* matter for both descents: rank one, $\kappa_\nu$ algebraic over $k$, rational rank $1 \le r \le 3$, and not in the complete case with $\kappa_\nu/k$ separable. The other valuations are handled by the cited theorems of Volume 9, Chapter 13, in lower dimension and by the theorem of Cutkosky on Abhyankar valuations (Section 7.3). So for $m = 4$ every statement of this chapter needs to be proved only for rank one valuations with an algebraic residue field. For $m \ge 5$ no such reduction is written; Section 2.2 of this volume reduces local uniformization to rank one in every dimension, and we expect the same argument to give the reduction for the descents, but we did not check it.

Status: cited for $m = 4$ (Volume 9, Corollary 14.10.20, proved there given its inputs). Open for $m \ge 5$ in this form.

### The torsor frame

Each elementary step of $\mathrm{D}^{\mathrm{c}}$ is a descent along a torsor under a finite group scheme. For a finite Galois extension $k_2/k$ with group $H$, $\operatorname{Spec} k_2 \to \operatorname{Spec} k$ is an $H$-torsor, and $H$ acts on $F_2$ through $k_2$. For one $p$-th root the group is infinitesimal. The next proposition makes this precise.

In the inseparable setting, let $k' = k(\alpha)$ with $\alpha^p = a \in k \setminus k^p$, and assume $a \notin F^p$. (If $a \in F^p$, then $\alpha \in F$, a model over $k'$ is a model over $k$, and the instance of $\mathrm{D}^{\mathrm{ins}}$ is trivial.) Then $F' = F(\alpha)$ has degree $p$ over $F$. Since $X^p - a$ has derivative $0$, there is a unique $F$-derivation $D'$ of $F'$ with $D'(\alpha) = 1$. The map $D'^p$ is a derivation (Leibniz in characteristic $p$) that kills $F$ and $\alpha$, so $D'^p = 0$. The kernel of $D'$ is a field that contains $F$ and not $\alpha$, and $[F' : F] = p$ is prime, so $\ker D' = F$.

**Proposition 7.1.9 (the $\alpha_p$-torsor).** In this setting:

1. The map $k' \otimes_k k' \to k'[\varepsilon]/(\varepsilon^p)$ with $\lambda \otimes \mu \mapsto \lambda \mu(\alpha + \varepsilon)$, where $\mu(\alpha + \varepsilon)$ means the polynomial expression of $\mu$ in $\alpha$ evaluated at $\alpha + \varepsilon$, is an isomorphism of $k'$-algebras. So $\operatorname{Spec} k' \to \operatorname{Spec} k$ is a torsor under $\alpha_p = \operatorname{Spec} k[\varepsilon]/(\varepsilon^p)$.
2. The coaction on $F'$ is the $F$-algebra map $c \colon F' \to F'[\varepsilon]/(\varepsilon^p)$ with $c(\alpha) = \alpha + \varepsilon$. For each $b \in F'$, $c(b) = \sum_{i=0}^{p-1} D'^i(b)\,\varepsilon^i/i!$.
3. A subring $A' \subseteq F'$ that contains $k'$ satisfies $c(A') \subseteq A'[\varepsilon]/(\varepsilon^p)$ if and only if $D'(A') \subseteq A'$.

Status: proved here, elementary. This is the frame of the research note behind this chapter; the descent of a $D'$-stable model is Volume 9, Proposition 14.10.8.

Lean: not in Lean.

*Proof.* 1. We have $k' = k[X]/(X^p - a)$, so $k' \otimes_k k' = k'[X]/(X^p - a)$, where the second factor is generated by $X$. In $k'[X]$ we have $X^p - a = (X - \alpha)^p$. Put $\varepsilon = X - \alpha$. Then $k' \otimes_k k' = k'[\varepsilon]/(\varepsilon^p)$, and $1 \otimes \alpha$ maps to $\alpha + \varepsilon$. The comultiplication of $\alpha_p$ is $\varepsilon \mapsto \varepsilon \otimes 1 + 1 \otimes \varepsilon$, and the map $\alpha \mapsto \alpha + \varepsilon$ is compatible with it, which is the torsor condition.

2. The map $\varphi(b) = \sum_{i < p} D'^i(b)\varepsilon^i/i!$ is $F$-linear and $\varphi(\alpha) = \alpha + \varepsilon$. It is multiplicative: for $i < p$ the Leibniz rule gives $D'^i(bb')/i! = \sum_{j + l = i} (D'^j(b)/j!)(D'^l(b')/l!)$, and the terms with $j + l \ge p$ in $\varphi(b)\varphi(b')$ vanish because $\varepsilon^p = 0$. So $\varphi$ is an $F$-algebra map. Since $F' = F[\alpha]$, an $F$-algebra map out of $F'$ is determined by the image of $\alpha$, so $\varphi = c$.

3. If $D'(A') \subseteq A'$, then $D'^i(A') \subseteq A'$ for all $i$, and part 2 gives $c(A') \subseteq A'[\varepsilon]/(\varepsilon^p)$, because $1/i!$ lies in $\mathbb{F}_p$ for $i < p$. Conversely, the coefficient of $\varepsilon$ in $c(b)$ is $D'(b)$, so $c(A') \subseteq A'[\varepsilon]/(\varepsilon^p)$ gives $D'(A') \subseteq A'$. $\square$

So both halves ask one question: given a uniformizing model upstairs, is there one that is stable under the group scheme? A stable uniformizing model descends: for $H$ this is Volume 9, Proposition 14.5.16 (Speiser), and for $\alpha_p$ it is Volume 9, Proposition 14.10.8. The halves differ in the quotient map. For $H$ the map from a stable model to its ring of invariants is étale at the center (Section 7.2), so a stable model is uniformizing if and only if its quotient is. For $\alpha_p$ the quotient map is radicial, and one direction fails. The next example shows this.

**Example 7.1.10 (regular over $k$, singular over $k'$).** Let $p$ be odd, $k = \mathbb{F}_p(t)$, $k' = k(\tau)$ with $\tau^p = t$, and $A = k[x, y]/(y^2 - x^p - t)$. The polynomial $y^2 - x^p - t$ is irreducible over $\bar k$, so $A$ is a domain and $k$ is algebraically closed in $F = \operatorname{Frac} A$. Let $\mathfrak{q} = (y, x^p + t)$. Then:

1. $\mathfrak{q}$ is a maximal ideal of $A$ with residue field $k(t^{1/p}) \cong k'$, and $A_{\mathfrak{q}}$ is a discrete valuation ring. So $A$ is a uniformizing model over $k$ for the valuation $\nu$ of $F/k$ with center $\mathfrak{q}$.
2. $A' = A \otimes_k k' = k'[x, y]/(y^2 - (x + \tau)^p)$, and its local ring at $(x + \tau, y)$ is not regular.
3. $A'$ is $D'$-stable, and its saturated derivation (Section 7.3) is $D'$ itself, with $D'(\alpha) = 1$ for $\alpha = \tau$. So the condition $J = R'$ of Theorem 7.3.4 holds at $A'$, although $A'$ is not uniformizing.

Status: proved here, elementary. It is Volume 9, Example 14.10.12.

Node: SG0000000C · Lean: not in Lean.

*Proof.* 1. In $k[x]$ the polynomial $x^p + t$ is irreducible, because $-t$ is not a $p$-th power in $k$. So $A/\mathfrak{q} = k[x]/(x^p + t)$ is a field, and it is $k(x)$ with $x^p = -t$, which is $k((-t)^{1/p}) = k(t^{1/p})$ since $p$ is odd. In $A$ we have $x^p + t = y^2 \in \mathfrak{q}^2$, so $\mathfrak{q}A_{\mathfrak{q}} = yA_{\mathfrak{q}}$ is principal. The ring $A_{\mathfrak{q}}$ is a local domain of dimension 1 with a principal maximal ideal, so it is a discrete valuation ring.

2. Over $k'$, $x^p + t = x^p + \tau^p = (x + \tau)^p$. Put $u = x + \tau$. Then $A' = k'[u, y]/(y^2 - u^p)$. The maximal ideal $(u, y)$ contains the class of $y^2 - u^p$, which lies in $(u, y)^2$ as $p \ge 3$. So the local ring has embedding dimension 2 and dimension 1, and it is not regular.

3. $D'$ kills $x$ and $y$, which lie in $F$, and $D'(\tau) = 1$. So $D'(A') \subseteq A'$, and $D'$ takes the unit value 1 at $\tau \in A'$. $\square$

The example has $m = 1$, where local uniformization holds over every field. It shows the mechanism. Theorem 7.3.4 needs $R'$ regular, and the example shows that the condition on the derivation alone does not give regularity upstairs. It also blocks the naive form of the resolution version of the inseparable half (Section 7.4).

### Exercises

1. Let $k$ be a perfect field of characteristic $p$. Show that the step at $k$ (Definition 7.1.2, part 2) follows from the instances of $\mathrm{D}^{\mathrm{Gal}}_m(p)$ over $k$. Hint: Proposition 7.1.6 and the sketch of Theorem 7.1.7, part 2.
2. Let $k_2/k$ be a finite separable extension, $F/k$ a function field with $k$ algebraically closed in $F$, and $A$ a uniformizing model over $k$ for $Z$. Show that $A \otimes_k k_2$ is a domain and a uniformizing model over $k_2$ for $Z$ of each extension of $\nu$ to $F_2$. Hint: $A \to A \otimes_k k_2$ is étale.
3. In Example 7.1.10, show that the normalization of $A'$ is $B' = k'[s]$ with $s = y/u^{(p-1)/2}$, $u = s^2$ and $y = s^p$. Show that $D'(s) = 1/(2s)$, so $B'$ is not $D'$-stable, and that $sD'$ is the saturated derivation of $B'$ at $(s)$, with $sD'(s) = 1/2$. Deduce from Theorem 7.3.4 that $B' \cap F$ is a uniformizing model over $k$ for $\{x, y\}$.
4. Prove that the map $\varphi$ of Proposition 7.1.9 is multiplicative by checking it on $b = \alpha^i$, $b' = \alpha^j$.
5. Let $k = \mathbb{F}_p(t)$ and $F = k(x)$, with $\nu$ the $x$-adic valuation. Show that $a = t$ gives an inert step: $\bar t$ is not a $p$-th power in $\kappa_\nu = k$. Show that $A' = k'[x]$ is a $D'$-stable uniformizing model, and that $A' \cap F = k[x]$.
6. Show that $\mathrm{D}^{\mathrm{c}}_m(p)$ is equivalent to the conjunction of $\mathrm{D}^{\mathrm{ins}}_m(p)$ and the statement $\mathrm{D}^{\mathrm{c}}_m(p)$ for finite separable $k_2/k$. Hint: factor $k \subseteq k_2$ through the separable closure $k_s$ of $k$ in $k_2$, and note that $k_2/k_s$ is purely inseparable.

### What this section does not prove

- It does not prove $\mathrm{GF}_m(p)$ for any $m \ge 4$, or any of the descents in Definition 7.1.5 for $m \ge 4$.
- It does not reprove Volume 9, Theorem 14.10.3, Proposition 14.13.10 and Corollary 14.10.20. It cites them with sketches.
- It does not state $\mathrm{D}^{\mathrm{c}}_m(p)$, the inert or split descents, or the resolution forms in Lean.

### Status

- Definitions 7.1.1, 7.1.2 and 7.1.5 are definitions. Target G7 is open for $m \ge 4$.
- Remark 7.1.3 is a remark, proved by Proposition 7.1.6 and Example 7.1.10.
- Proposition 7.1.4 is proved here, elementary, except part 4 for $m = 2, 3$, which cites [Lip78] and [CP19, Theorem 1.1]. All of it is in Lean, on main, not yet in a release; the cited theorems are named hypotheses there.
- Proposition 7.1.6 and Theorem 7.1.7 are cited from Volume 9, with sketches. One direction of Theorem 7.1.7, part 3, is in Lean.
- Remark 7.1.8 is cited for $m = 4$ and open in this form for $m \ge 5$.
- Proposition 7.1.9 and Example 7.1.10 are proved here, elementary.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv:1412.0868. Used: Theorem 1.1, local uniformization in dimension 3 over every field, through Volume 9, Theorem 13.6.6.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: resolution of excellent surfaces, through Volume 9, Section 13.6.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 23.7(i), descent of regularity along a flat local map, in Proposition 7.1.6.
- The other inputs are sections of this handbook: Volume 9, Definitions 14.5.1, 14.5.2, 14.5.13, 14.10.2 and 14.13.9, Propositions 14.5.12, 14.5.14, 14.5.16, 14.10.8 and 14.13.10, Theorem 14.10.3, Corollary 14.10.20 and Example 14.10.12; Lemma 5.1.2 of this volume. The torsor frame and the list of forms follow the research note on target G7 of this project.
