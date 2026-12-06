---
title: "The gap and the open problems"
nodes: [SG0000001G, SG0000001H]
sources: [KK26, ADF, Cut20, Tem13, Tem17, CP19, KK09, AO, KN82, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The gap and the open problems

This section states what is left of target G7 after Sections 7.1 to 7.3. The statement $\mathrm{GF}_m(p)$ is not proved for any $m \ge 4$. We state four open problems, SL1 to SL4, and we prove that in transcendence degree 4 they close the gap, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ (Proposition 7.4.5). Then we treat three special settings. For rational places the ground field step is two equivariance statements (Theorem 7.4.8), and a recent theorem of Knaf-Kuhlmann turns a failure of existential closedness into a counterexample (Corollary 7.4.9). Over perfect fields, local uniformization spreads out to the perfect closures of finitely generated fields (Corollary 7.4.11), but the argument does not work over imperfect fields in a fixed dimension (Remark 7.4.12). Last, we compare with the quasi-excellent route and with alterations. We did not run Lean for this section.

### The gap

By Theorem 7.1.7, given $\mathrm{LU}^{\mathrm{ac}}(p, m)$,

$$\mathrm{GF}_m(p) \iff \mathrm{D}^{\mathrm{Gal},\mathrm{in}}_m(p) \wedge \mathrm{D}^{\mathrm{spl}}_m(p) \wedge \mathrm{D}^{\mathrm{ins}}_m(p).$$

In transcendence degree 4, only the valuations of reduced type matter (Remark 7.1.8), and these have rank one and a residue field that is algebraic over $k$. This class is stable under finite extensions of the constants, because rank and the algebraicity of the residue field do not change under a finite extension of the valued field. In this section we say that $\nu$ is *of small type* if $\nu$ has rank one and $\kappa_\nu$ is algebraic over $k$.

The four problems below each ask for a uniformizing model of a special form upstairs, when there is a uniformizing model upstairs at all. Each is a statement for fixed $p$ and $m$.

**Problem 7.4.1 (SL1, free equivariant local uniformization).** Let $k$ be a perfect field of characteristic $p$, $F/k$ a function field of transcendence degree $m$ with $k$ algebraically closed in $F$, $k_2/k$ a finite Galois extension with group $H$, and $\nu$ a valuation of $F/k$ of small type with exactly one extension $\nu_2$ to $F_2 = F[k_2]$. Let $Z \subseteq \mathcal{O}_\nu$ be finite and contain a set of generators of $F$ over $k$. If $\nu_2$ has a uniformizing model over $k_2$ for $Z$, does it have an $H$-stable one?

Status: open for $m \ge 4$. Tracked in tamnd/singularity-handbook#1282. By Proposition 7.2.3, part 3, a positive answer is the same as $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_m(p)$ for valuations of small type. By Proposition 7.2.12, the case of prime degree $|H| = \ell$ gives all solvable $H$, so all of the problem over a finite field. For a group that is not solvable over a general perfect field we know no reduction.

**Problem 7.4.2 (SL2, $\alpha_p$-equivariant local uniformization).** Let $k$ be a field of characteristic $p$, $a \in k \setminus k^p$, and $\nu$ a valuation of $F/k$ with $\kappa_\nu$ separable over $k$. Let $Z \subseteq \mathcal{O}_\nu$ be finite. If $\nu'$ has a uniformizing model over $k'$ for $Z$, does it have one that is stable under $D'$?

Status: open for $m \ge 4$. Tracked in tamnd/singularity-handbook#1283. By Theorem 7.3.8, part 3, a positive answer is the same as $\mathrm{D}^{\mathrm{ins}}_m(p)$ for valuations with separable residue field. This class contains the rational places.

**Problem 7.4.3 (SL3, foliated local uniformization).** Let $k$, $a$ and $Z$ be as in Problem 7.4.2, and let $\nu$ be a valuation of $F/k$ of small type with $\kappa_\nu$ not separable over $k$ and $a \notin F^p$. If $\nu'$ has a uniformizing model over $k'$ for $Z$, does it have one whose saturated derivation does not vanish at the center (Definition 7.3.3)?

Status: open for $m \ge 4$. Tracked in tamnd/singularity-handbook#1284. By Theorem 7.3.4, a positive answer gives $\mathrm{D}^{\mathrm{ins}}_m(p)$ for these valuations. The converse is the open converse of Corollary 7.3.5. Problem 7.4.2 is the same question for separable residue fields, because by Theorem 7.3.8 a $D'$-stable model exists exactly when a model with $J = R'$ exists. In the plan this is the core of target G5.6: the instance is a step of degree $p$ along the constants, and the problem asks for local uniformization of a foliation of rank one.

**Problem 7.4.4 (SL4, punctual refinement in rank one).** Let $K$ be a perfect field of characteristic $p$ and $\mu$ a valuation of small type of a function field $E/K$ of transcendence degree $m$. Does $\mu$ have punctual refinement over $K$ (Definition 7.2.9)?

Status: open for $m \ge 4$. Tracked in tamnd/singularity-handbook#1285. By Corollary 7.2.11, a positive answer gives $\mathrm{D}^{\mathrm{spl}}_m(p)$ for valuations of small type. Example 7.2.10 shows that rank one is necessary. Another route to the split descent is the henselian descent HD of target G6.4 (Corollary 7.2.6).

**Proposition 7.4.5 (the four problems close the gap in dimension 4).** Let $p$ be a prime, and assume $\mathrm{LU}^{\mathrm{ac}}(p, 4)$. If Problems 7.4.1 to 7.4.4 have positive answers for $m = 4$, then $\mathrm{GF}_4(p)$ holds.

Status: proved here, given Theorem 7.1.7, Remark 7.1.8 (that is, Volume 9, Corollary 14.10.20), Proposition 7.2.3, Corollary 7.2.11, Theorem 7.3.4 and Theorem 7.3.8. The hypotheses are open.

Lean: not in Lean.

*Proof.* By Theorem 7.1.7, part 3, it suffices to prove $\mathrm{D}^{\mathrm{ins}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal}}_4(p)$. By Volume 9, Corollary 14.10.20, it suffices to prove the instances in which $\nu$ is of reduced type, so in particular of small type.

Inseparable descent. Take an instance with $k' = k(a^{1/p})$, and assume that $\nu'$ has a uniformizing model $A'$ over $k'$ for $Z$. If $a \in F^p$, then $F' = F$, and $A'$ is a finitely generated $k$-algebra with fraction field $F$, so it is a uniformizing model over $k$. If $a \notin F^p$ and $\kappa_\nu$ is separable over $k$, Problem 7.4.2 gives a $D'$-stable uniformizing model, and Theorem 7.3.8, part 3, gives a uniformizing model over $k$ for $Z$. If $\kappa_\nu$ is not separable over $k$, Problem 7.4.3 gives a uniformizing model with $J = R'$, and Theorem 7.3.4, 3 implies 1, gives a uniformizing model over $k$ for $Z$.

Galois descent. Take an instance with $k$ perfect and $k_2/k$ Galois with group $H$, and assume that $\nu_2$ has a uniformizing model over $k_2$ for $Z$. Enlarging $Z$ by generators of $F$ over $k$ only strengthens the conclusion, so we may assume that $Z$ contains such generators. Replacing $k$ by its algebraic closure in $F$, which is a finite extension of $k$ inside $F$, does not change the conclusion, because a model over a finite extension of $k$ inside $F$ is a model over $k$. Let $k_d \subseteq k_2$ be the decomposition field of $\nu_2$ and $\nu_d$ the restriction of $\nu_2$ to $F[k_d]$. As in the proof of Theorem 7.1.7, part 4, the step $k_d \subseteq k_2$ is inert and the step $k \subseteq k_d$ is split (Volume 9, Proposition 14.13.10). The valuation $\nu_d$ is of small type, because $F[k_d]/F$ is finite. Problem 7.4.1 for $k_d \subseteq k_2$ and Proposition 7.2.3, part 3, give a uniformizing model of $\nu_d$ over $k_d$ for $Z$. Problem 7.4.4 for $\nu_d$ over $k_d$ and Corollary 7.2.11 give a uniformizing model of $\nu$ over $k$ for $Z$. $\square$

We do not claim the converse. Problems 7.4.1, 7.4.2 and 7.4.4 are equivalent to the corresponding parts of the descents, or are one of two routes to them. Problem 7.4.3 may be stronger than the part of $\mathrm{D}^{\mathrm{ins}}_4(p)$ that it gives, because the converse of Corollary 7.3.5 is open.

**Remark 7.4.6 (what would be a real advance).** A positive answer to Problem 7.4.2 for rational places of rank one over a field of $p$-degree 1, for $m = 4$, would prove the inseparable half in dimension 4 for a class that contains valuations that are not Abhyankar, so that the theorem of Cutkosky on Abhyankar valuations [Cut20, Theorem 1.1] does not reach them. By Proposition 7.3.10 it is the statement: at a center over $k'$ that is rational over $k'$, after more blow-ups, there is a regular system of parameters that is defined over $k$ up to constants in $k'$.

Status: a remark. Its claim on Abhyankar valuations is cited, and its reformulation is proved in Section 7.3.

Two more named inputs appear in this chapter. They are not open problems, but a formal treatment needs them.

- SL5 is the theorem of Kimura-Niitsuma [KN82, Theorem], used in Theorem 7.3.4. It is a theorem of the literature. In Lean it is planned as a named hypothesis (tamnd/singularity-lean#1289).
- SL6 is Lemma 7.4.10 below for a separable extension $k/k_0$ with $k_0$ not perfect. We expect it to follow from the fact that a separable field extension is geometrically regular [U for the exact reference], but we did not check it.

### Rational places

A valuation $\nu$ of $F/k$ is a *rational place* if $\kappa_\nu = k$. Rational places are the setting of the model theory of fields, and they are the simplest valuations for the ground field step.

**Lemma 7.4.7 (rational places along the constants).** Let $\nu$ be a rational place of $F/k$. Then:

1. $k$ is algebraically closed in $F$.
2. For each finite separable extension $k_2/k$, the ring $F \otimes_k k_2$ is a field, $\nu$ has exactly one extension $\nu_2$ to it, and $\nu_2$ is a rational place over $k_2$.
3. For each $a \in k \setminus k^p$, $a \notin F^p$, the step is inert, and $\nu'$ is a rational place over $k'$.

So the class of rational places is stable along every tower of $\mathrm{D}^{\mathrm{c}}$, every step is inert, and the split descent does not occur.

Status: proved here, elementary, given Lemma 7.3.7 and Hensel's lemma for the henselization [U for an exact reference; this is standard].

Lean: not in Lean. Planned in tamnd/singularity-lean#1291.

*Proof.* 1. Let $f \in F$ be algebraic over $k$. Each nonzero $g \in F$ that is algebraic over $k$ has $\nu(g) = 0$: if $g^r + c_{r-1}g^{r-1} + \dots + c_0 = 0$ is the minimal equation, with $c_0 \ne 0$, then $\nu(g) > 0$ gives $\nu(c_0) > 0$, and $\nu(g) < 0$ gives $\nu(g^r) < \nu(c_ig^i)$ for all $i < r$; both are false, since $\nu$ is trivial on $k$. So $f \in \mathcal{O}_\nu$, and its residue $\bar f$ lies in $\kappa_\nu = k$. Then $g = f - \bar f$ is algebraic over $k$ and $\nu(g) > 0$, so $g = 0$ and $f \in k$.

2. Let $\theta$ be a primitive element of $k_2/k$ with minimal polynomial $h \in k[X]$. By part 1 and the separability of $h$, the factors of $h$ over $F$ have coefficients that are algebraic over $k$, so they lie in $k$, and $h$ is irreducible over $F$. So $F \otimes_k k_2 = F[X]/(h)$ is a field. The extensions of $\nu$ to $F_2$ correspond to the irreducible factors of $h$ over the henselization $F^h$. The polynomial $h$ has coefficients in $k \subseteq \mathcal{O}_\nu$, and its reduction is $h$ itself, which is separable and irreducible over $\kappa_\nu = k$. By Hensel's lemma for $F^h$, every factorization of $h$ over $F^h$ into monic factors reduces to a factorization over $\kappa_\nu$, so $h$ is irreducible over $F^h$. So there is exactly one extension $\nu_2$, its residue field contains $k(\bar\theta) \cong k_2$, and by the fundamental inequality it has degree at most $[F_2 : F] = [k_2 : k]$ over $k$. So $\kappa_{\nu_2} = k_2$.

3. A rational place has $\kappa_\nu = k$, which is separable over $k$. Apply Lemma 7.3.7. $\square$

**Theorem 7.4.8 (the ground field step for rational places).** Assume $\mathrm{LU}^{\mathrm{ac}}(p, m)$. Let $\nu$ be a rational place of $F/k$ and $Z \subseteq \mathcal{O}_\nu$ finite, containing a set of generators of $F$ over $k$. Then there is a finite normal extension $k_2$ of $k$ inside $\bar k$ such that the extension $\nu_2$ of $\nu$ to $F_2 = F \otimes_k k_2$ has a uniformizing model over $k_2$ for $Z$. Fix such $k_2$. Let $k_i$ be the purely inseparable closure of $k$ in $k_2$, $H = \operatorname{Gal}(k_2/k_i)$, and $k = L_0 \subset L_1 \subset \dots \subset L_N = k_i$ a tower with $L_l = L_{l-1}(\gamma_l)$ and $\gamma_l^p \in L_{l-1} \setminus L_{l-1}^p$. Let $\nu_l$ be the restriction of $\nu_2$ to $F \otimes_k L_l$. Then $\nu$ has a uniformizing model over $k$ for $Z$ if and only if both of the following hold:

1. $\nu_2$ has an $H$-stable uniformizing model over $k_2$ for $Z$;
2. for each $l = 1, \dots, N$, if $\nu_l$ has a uniformizing model over $L_l$ for $Z$, then it has one that is stable under the derivation $D'_l$ of the step $L_{l-1} \subset L_l$.

By Proposition 7.3.10, condition 2 at the step $l$ is equivalent to: some uniformizing model over $L_l$ for $Z$ has, at its center, which is rational over $L_l$, a regular system of parameters $t_1 - c_1, \dots, t_m - c_m$ with $t_j \in F \otimes_k L_{l-1}$ and $c_j \in L_l$.

Status: proved here, given Proposition 7.1.6, Lemma 7.4.7, Theorem 7.3.8, Proposition 7.3.10, Lemma 5.1.2 of this volume, the lemma of Speiser (Volume 9, Lemma 14.5.15), and [Mat, Theorem 23.7].

Lean: not in Lean.

*Proof.* The extension $k_2/k$ is normal, so $k_2 = k_ik_s$ with $k_s$ the separable closure of $k$ in $k_2$, and $k_2/k_i$ is Galois with group $H$ [U for a textbook reference; this is standard field theory]. The tower of $k_i/k$ exists by Lemma 5.1.2, part 3. By Lemma 7.4.7, applied step by step, each $F \otimes_k L_l$ and $F_2$ is a field, each $\nu_l$ and $\nu_2$ is a rational place over its ground field, and each ground field is algebraically closed in its function field.

Existence of $k_2$. By $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and Proposition 7.1.6, there is a finite extension $k_3$ of $k$ inside $\bar k$ such that the extension of $\nu$ over $k_3$ has a uniformizing model $A_3$ for $Z$. Let $k_2$ be the normal closure of $k_3$ over $k$. The extension of $\nu$ over $k_3$ is a rational place, by Lemma 7.4.7 applied along a tower from $k$ to $k_3$ of separable steps and steps of degree $p$; so the residue field of the center of $A_3$ is $k_3$, which is separable over $k_3$, and $A_3$ is smooth over $k_3$ at the center [Stacks, Tag 00TV] [U for the tag]. Then $A_3 \otimes_{k_3} k_2$ is smooth over $k_2$ at the center, so regular, and it is a uniformizing model over $k_2$ for $Z$.

Necessity. Let $A$ be a uniformizing model over $k$ for $Z$. It is smooth over $k$ at the center, as above. So $A \otimes_k k_2$ is a uniformizing model over $k_2$, and it is $H$-stable, because $H$ acts through $k_2$. At each step, $A \otimes_k L_l$ is a uniformizing model over $L_l$, and it is $D'_l$-stable, because $D'_l$ kills $A \otimes_k L_{l-1}$ and maps $\gamma_l$ to $1$.

Sufficiency. Let $A_2$ be an $H$-stable uniformizing model over $k_2$ for $Z$. By the lemma of Speiser, the map $A_2^H \otimes_{k_i} k_2 \to A_2$ is an isomorphism. So $A_2$ is faithfully flat over $A_N = A_2^H$, and $A_N$ is a finitely generated $k_i$-algebra with fraction field $F \otimes_k k_i$ (finite generation descends along the faithfully flat finite map $k_i \to k_2$). The local ring of $A_2$ at the center is faithfully flat over the local ring of $A_N$ at the center, so the latter is regular [Mat, Theorem 23.7(i)]. So $\nu_N$ has a uniformizing model over $k_i$ for $Z$. Now go down the tower. If $\nu_l$ has a uniformizing model over $L_l$ for $Z$, condition 2 gives a $D'_l$-stable one, and Volume 9, Proposition 14.10.8, gives a uniformizing model of $\nu_{l-1}$ over $L_{l-1}$ for $Z$. After $N$ steps we reach $\nu_0 = \nu$ over $k$.

The last claim is Proposition 7.3.10 together with Theorem 7.3.8, part 3, at each step, since $\nu_l$ is rational over $L_l$. $\square$

So for rational places $\mathrm{GF}_m(p)$ is equivalent, given $\mathrm{LU}^{\mathrm{ac}}(p, m)$, to two equivariance statements: one for the free action of a finite group, and one for the infinitesimal group $\alpha_p$.

**Corollary 7.4.9 (a test from model theory).** If $\mathrm{LU}(p, m)$ holds, then every large field $K$ of characteristic $p$ is existentially closed in every function field $F/K$ of transcendence degree $m$ that has a rational place. So a large field $K$ of characteristic $p$ and a function field $F/K$ of transcendence degree 4 with a rational place, such that $K$ is not existentially closed in $F$, would refute $\mathrm{LU}(p, 4)$, and, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, it would refute $\mathrm{GF}_4(p)$.

Status: proved here, given [KK26, Theorem 5], the implication from (1) to (2). [KK26] is a preprint (arXiv:2606.01310v1). We read the statements and the proofs in that version, but not the results of Pop, Fried and Jarden, Jarden and Roquette, and Kuhlmann that its proofs cite [U for these inputs]. This is Volume 9, Proposition 14.10.23, parts 1 and 2. A field $K$ is *large* if every smooth curve over $K$ with a $K$-rational point has infinitely many $K$-rational points. For a field extension $L/K$, the field $K$ is *existentially closed* in $L$ if each existential sentence in the language of rings with parameters from $K$ that holds in $L$ also holds in $K$.

Lean: not in Lean.

*Proof.* Let $\nu$ be a rational place of $F/K$. By $\mathrm{LU}(p, m)$ with $Z = \emptyset$, $\nu$ has a uniformizing model $A$ over $K$. Then $\operatorname{Spec} A$ is a model of $F/K$ on which the center of $\nu$ is a regular point, so $\nu$ admits local uniformization in the sense of [KK26]. By [KK26, Theorem 5], for a function field $F$ over a large field $K$ the following are equivalent: (1) there exists a rational place admitting local uniformization; (2) $K$ is existentially closed in $F$. So $K$ is existentially closed in $F$. For the last sentence, $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{GF}_4(p)$ give $\mathrm{LU}(p, 4)$. $\square$

The other result of [KK26] is Theorem 2: take a large field $K$ and a function field $F/K$ which admits a rational place; then there is a finite purely inseparable extension $K'/K$ such that $K''$ is existentially closed in the compositum $F.K''$ for every algebraic extension $K''/K'$. For perfect $K$ one can take $K' = K$ [KK26, Theorem 1], so a field $K$ as in the second sentence of Corollary 7.4.9 is not perfect. The field $K'$ has a different origin from the tower of Theorem 7.4.8. In the proof of [KK26, Theorem 2], $K'$ is the residue field of a closed point of a smooth model of $F/K$, and the smooth points over it give dense rational points over each $K''$. It does not give a uniformizing model at $\nu$, and it does not descend a model along a step of degree $p$. If some rational place of $F/K$ admits local uniformization, then the proof of [KK26, Theorem 5] gives the conclusion of Theorem 2 with $K' = K$. So, given $\mathrm{LU}(p, m)$, the extension $K'/K$ is not needed, and a case in which it is needed would be a counterexample as in Corollary 7.4.9. Theorem 7.4.8 is note 32, Theorem 5.5, and Volume 9, Proposition 14.10.23 and Remark 14.10.24, give the details of this comparison. We know no direct link between $[K' : K]$ and the length $N$ of the tower in Theorem 7.4.8. The paper [ADF] gives an axiomatization of the existential theory of $\mathbb{F}_q((t))$ that assumes a weak consequence of resolution of singularities. These results show that the ground field step for rational places has consequences in the model theory of fields.

### Spreading out

**Lemma 7.4.10 (base change from a perfect field).** Let $k_0 \subseteq k$ be fields of characteristic $p$ with $k_0$ perfect. Let $F_0/k_0$ be a function field with $k_0$ algebraically closed in $F_0$, $F = \operatorname{Frac}(F_0 \otimes_{k_0} k)$, $\nu$ a valuation of $F/k$, and $\nu_0$ the restriction of $\nu$ to $F_0$. If $A_0$ is a uniformizing model of $\nu_0$ over $k_0$ for a finite set $Z$, then $A = A_0 \otimes_{k_0} k$ is a uniformizing model of $\nu$ over $k$ for $Z$.

Status: proved here, given [Mat, Theorem 23.7(ii)].

Lean: not in Lean. Planned, after a library check, in tamnd/singularity-lean#1293.

*Proof.* The extension $F_0/k_0$ is regular, because $k_0$ is perfect and algebraically closed in $F_0$. So $F_0 \otimes_{k_0} k$ is a domain, $A$ is a domain with fraction field $F$, and $A \subseteq \mathcal{O}_\nu$, because $A$ is generated by $A_0$ and $k$. Let $\mathfrak{q}$ be the center of $\nu$ on $A$ and $\mathfrak{q}_0 = \mathfrak{q} \cap A_0$, the center of $\nu_0$. The map $(A_0)_{\mathfrak{q}_0} \to A_{\mathfrak{q}}$ is flat and local, and its closed fibre is a localization of $\kappa(\mathfrak{q}_0) \otimes_{k_0} k$. Since $k_0$ is perfect, $\kappa(\mathfrak{q}_0)$ is the fraction field of a smooth $k_0$-domain $C$ of finite type. So the fibre is a localization of the smooth $k$-algebra $C \otimes_{k_0} k$, and it is regular. The base $(A_0)_{\mathfrak{q}_0}$ is regular, so $A_{\mathfrak{q}}$ is regular [Mat, Theorem 23.7(ii)]. $\square$

**Corollary 7.4.11 (reduction to small perfect fields).** $\mathrm{LU}^{\mathrm{perf}}(p, m)$ holds if and only if it holds for all ground fields that are perfect closures of finitely generated extensions of $\mathbb{F}_p$.

Status: proved here, given Lemma 7.4.10.

Lean: not in Lean.

*Proof.* One direction is clear. For the other, let $k$ be perfect, $F/k$ a function field of transcendence degree $m$, $\nu$ a valuation of $F/k$, and $Z \subseteq \mathcal{O}_\nu$ finite. Replace $k$ by its algebraic closure in $F$. It is a finite extension of $k$, so it is perfect, and a model over it is a model over $k$. Choose generators $f_1, \dots, f_r$ of $F$ over $k$ that include $Z$, and finitely many elements of $k$ such that the algebraic relations among the $f_j$ over $k$ are defined over the field $L$ that they generate over $\mathbb{F}_p$. Let $k_0$ be the perfect closure of $L$, and $F_0 = k_0(f_1, \dots, f_r)$. Enlarge $L$ by finitely many elements of $k$ so that $k_0$ is algebraically closed in $F_0$; this is possible because the algebraic closure of $k_0$ in $F_0$ is finite over $k_0$ and lies in $k$. Then $F_0/k_0$ is regular, $\operatorname{trdeg}_{k_0} F_0 = m$, and $F = \operatorname{Frac}(F_0 \otimes_{k_0} k)$. The hypothesis gives a uniformizing model of $\nu|_{F_0}$ over $k_0$ for $Z$, and Lemma 7.4.10 gives one of $\nu$ over $k$. $\square$

**Remark 7.4.12 (why spreading out fails over imperfect fields in a fixed dimension).** Let $k$ have finite $p$-degree $e$, with $p$-basis $b = (b_1, \dots, b_e)$, and let $L \subseteq k$ be finitely generated over $\mathbb{F}_p$ with $b \subseteq L$ and $k/L$ separable. A $p$-basis of $L$ stays $p$-independent in $k$, so $\operatorname{trdeg}_{\mathbb{F}_p} L \le e$, and $L$ is algebraic over $\mathbb{F}_p(b)$. So an element of $k$ that is transcendental over $\mathbb{F}_p(b)$, for example an element of $k = \mathbb{F}_p((s))$ that is transcendental over $\mathbb{F}_p(s)$, lies in no such $L$. One must spread out over a smooth algebra $B$ over $\mathbb{F}_p(b)$ instead, and then the total space has dimension $m + \dim B$, which is larger than $m$. This is the mechanism of the sub-target G7.4 of the plan: it reduces resolution over fields of finite $p$-degree to resolution over perfect fields in all dimensions, and it does not give $\mathrm{GF}_m(p)$ dimension by dimension. We did not write out the version for local uniformization, because the model over $B$ need not be flat over $B$; it stays [U].

Status: the degree count is proved here, elementary. The conclusion for G7.4 is a claim of the plan with status [U].

Whether every field of characteristic $p$ is a filtered union of subfields $k_0$ of finite $p$-degree with $k/k_0$ separable is a question that we could not answer. The example $k = \mathbb{F}_p(s, t^{1/p^\infty})$ shows that such $k_0$ must contain the perfect part $\bigcap_r k^{p^r}$, so $k_0$ cannot be finitely generated in general.

### The quasi-excellent route and alterations

- Sub-target G7.5 of the plan proposes local uniformization for quasi-excellent local domains. This contains $\mathrm{GF}_m(p)$: a function field over an imperfect field is a special case. So the route is harder, unless a technique special to quasi-excellent rings is available. Cossart-Piltant resolve quasi-excellent schemes of dimension 3 [CP19]. Nothing is known in dimension 4. For complete local domains with imperfect residue field, a coefficient field exists by the theorem of Cohen, but it is not unique, and its choice is again a choice of ground field of the kind studied in this chapter.
- The alterations of de Jong and the $p$-alterations of Temkin [Tem17] give regular alterations. Over an imperfect field the result is regular, but in general not generically smooth [AO]. Alterations are not birational, so they do not give local uniformization, and they do not give $\mathrm{GF}_m(p)$. Chapter 9 of this volume treats descent along alterations.
- [Tem13] and [KK09] give local uniformization after a finite extension of the function field $F$. Neither gives a uniformizing model over $k$ for $F$ itself.

We searched the literature from 2010 to 2026 on descent of local uniformization along the ground field, on imperfect ground fields, and on equivariant local uniformization. We found no paper that proves $\mathrm{GF}_m(p)$, $\mathrm{D}^{\mathrm{ins}}_m(p)$ or $\mathrm{D}^{\mathrm{Gal}}_m(p)$ for any $m \ge 4$.

### Exercises

1. Show that a valuation of small type of $F/k$ extends to a valuation of small type of $F[k_2]/k_2$ for every finite extension $k_2$ of $k$ with $F \otimes_k k_2$ a field.
2. In the proof of Proposition 7.4.5, explain why one may replace $k$ by its algebraic closure in $F$, and check that the decomposition field $k_d$ is perfect and algebraically closed in $F[k_d]$.
3. Let $k = \mathbb{F}_p(t)$, $F = k(x)$, and $\nu$ the $x$-adic valuation. Show that $\nu$ is a rational place, and check Lemma 7.4.7, part 3, directly for $a = t$.
4. Let $\nu$ be a rational place of $F/k$, $k_2/k$ finite separable, and $A$ a uniformizing model over $k$ for $Z$. Show that $A \otimes_k k_2$ is a uniformizing model of $\nu_2$ over $k_2$ for $Z$, and that its center is rational over $k_2$.
5. Let $k_0 \subseteq k$ with $k_0$ perfect, and let $F_0/k_0$ be a function field with $k_0$ algebraically closed in $F_0$. Show that $F_0 \otimes_{k_0} k$ is a domain, and that its fraction field has transcendence degree $\operatorname{trdeg}_{k_0} F_0$ over $k$.
6. Use Lemma 7.4.10 to show that $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds if and only if it holds over $\overline{\mathbb{F}_p(T_1, \dots, T_r)}$ for every $r \ge 0$.

### What this section does not prove

- It does not prove $\mathrm{GF}_m(p)$ for any $m \ge 4$, or any of Problems 7.4.1 to 7.4.4.
- It does not prove the converse of Proposition 7.4.5.
- It does not prove the theorems of [KK26] or [ADF], or the version of G7.4 for local uniformization. It does not decide whether a large imperfect field can fail to be existentially closed in a function field of transcendence degree 4 with a rational place.

### Status

- Problems 7.4.1 to 7.4.4 are open for $m \ge 4$, tracked in tamnd/singularity-handbook#1282 to #1285.
- Proposition 7.4.5 is proved here, given the cited results of Sections 7.1 to 7.3 and Volume 9, Corollary 14.10.20. Remark 7.4.6 is a remark.
- Lemma 7.4.7 is proved here, elementary. Theorem 7.4.8 is proved here, given its cited inputs, with [U] for the Stacks tag.
- Corollary 7.4.9 is proved here, given [KK26, Theorem 5], with its status as a preprint. It is Volume 9, Proposition 14.10.23.
- Lemma 7.4.10 and Corollary 7.4.11 are proved here. Remark 7.4.12 is proved here for its degree count, and its conclusion for G7.4 is [U].
- None of these statements is in Lean. Lemma 7.4.7 and Lemma 7.4.10 are planned in tamnd/singularity-lean#1291 and #1293.

### Notes and references

- [KK26] H. Knaf, F.-V. Kuhlmann, Large imperfect fields are existentially closed in function fields after finite constant extension, arXiv:2606.01310 (2026). Version 1, 31 May 2026, preprint. Used: Theorems 1, 2 and 5, in Corollary 7.4.9 and the paragraph after it. We read the full text of this version.
- [ADF] S. Anscombe, P. Dittmann, A. Fehm, Axiomatizing the existential theory of $\mathbb{F}_q((t))$, Algebra Number Theory 17 (2023), 2013-2032, arXiv:2205.05438. Used: the main result, in the comment after Corollary 7.4.9.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859-891. Used: Theorem 1.1, in Remark 7.4.6.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Used: the main theorem, in the comparison.
- [Tem17] M. Temkin, Tame distillation and desingularization by $p$-alterations, Ann. of Math. 186 (2017), arXiv:1508.06255. Used: the main theorem, in the comparison.
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv:1412.0868. Used: Theorem 1.1, in the comparison.
- [KK09] H. Knaf, F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: the main theorem, in the comparison. Page numbers not checked [U].
- [AO] D. Abramovich, F. Oort, Alterations and resolution of singularities, in: Resolution of Singularities (Obergurgl, 1997), Progr. Math. 181, Birkhäuser (2000), 39-108, arXiv:math/9806100. Used: the discussion of alterations over imperfect fields.
- [KN82] T. Kimura, H. Niitsuma, On Kunz's conjecture, J. Math. Soc. Japan 34 (1982), 371-378. Used: the Theorem, named SL5.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 23.7.
- [Stacks] The Stacks project. Used: Tag 00TV, smooth equals regular at a point with separable residue field, in Theorem 7.4.8. Not checked for this edition [U].
- The other inputs are sections of this handbook: Volume 9, Lemma 14.5.15, Propositions 14.10.8, 14.10.23 and 14.13.10, Corollary 14.10.20, Remark 14.10.24; Lemma 5.1.2 and Sections 7.1 to 7.3 of this volume.
