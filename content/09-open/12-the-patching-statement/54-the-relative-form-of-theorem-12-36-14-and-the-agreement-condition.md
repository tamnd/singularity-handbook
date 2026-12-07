---
title: The relative form of Theorem 12.36.14 and the agreement condition
nodes: [SG000000BV, SG0000001J, SG000000CC, SG000000C9]
sources: [EGA2, EGA4, Stacks, AM69, Har, Mat, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The relative form of Theorem 12.36.14 and the agreement condition

Section 12.50 reduced a repair of one input to repairs of finitely many descendants. The reduction used a relative form of Theorem 12.36.14, which Section 12.50 stated as Conjecture 12.50.18 and did not prove. Section 12.50 also left open whether weak strong principalization $\mathrm{SP}^{\rm w}$ and local uniformization together give $\mathrm{RelPrinc}$ (Remark 12.50.10). This section proves the conjecture, and it reduces the open question of Remark 12.50.10 to one condition on the output of Step 3 of Construction 12.50.6.

The results are these.

1. Theorem 12.54.5 proves Conjecture 12.50.18 in a stronger form: the new model $V_2^+$ is normal, and $h \colon V_2^+ \to V_2$ is an isomorphism over all of $\operatorname{Reg}(V_2)$. The proof follows the six-step plan of Section 12.50 with two changes. Step 4 of the plan, spreading out before Lemma B, is not needed, because Lemma B holds over a general base (Lemma 12.54.1). One step of the proof of Theorem 12.36.14 fails as written: a point that is closed in an open subset of $V_2$ need not be a closed point of $V_2$, because $V_2$ is not a Jacobson scheme. Lemma 12.54.2 replaces it. The blowup form costs one call of $\mathrm{SP}^{\rm w}$ (Corollary 12.54.6), and Theorem 12.50.19 already counts this call.
2. Theorem 12.50.19 becomes a proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results (Remark 12.54.8). It still assumes $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$, which is node N2, and through Theorem 12.54.5 it depends on Theorem 12.35.1.
3. The agreement condition AG (Definition 12.54.9) asks that some output of $\mathrm{SP}^{\rm w}$ in Step 3 agrees with $\mathrm{Bl}_{\mathcal{K}} U_1$ off finitely many closed points. At one datum, AG is equivalent to repairs at the inputs $E_t$ of Theorem 12.50.17 (Proposition 12.54.10). The stronger claim that every output of $\mathrm{SP}^{\rm w}$ agrees is false (Proposition 12.54.10, part 4, and Example 12.54.11).
4. Over one function field $K$, $\mathrm{RelPrinc}^{\rm bl}(K)$ holds if and only if $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$ hold (Theorem 12.54.12). So the open statement of Remark 12.50.10 is equivalent to the statement that $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give $\mathrm{AG}(K)$. Under $\mathrm{SP}^{\rm w}(K)$, AG follows from the finiteness of the trees of one strategy whose descendants are the $E_t$ only (Proposition 12.54.13). This is the first test case for node N3c.
5. Theorem 12.54.14 writes out the chain from N2 and N3c to Target T8, with a citation for every arrow.

The external inputs are the theorem of Lipman (Theorem 12.5.7), Theorem 12.35.1, and through it [CP19, Theorem 1.1], [CP19, Proposition 4.4] and [CJS20, Theorem 0.1], the theorem of Raynaud and Gruson (Theorem 12.35.2), and standard facts from [EGA2], [EGA4], [Stacks], [AM69], [Har] and [Mat]. Clause 2 of [CP19, Theorem 1.1] is proved in [CP19] only by a sketch (Theorem 12.35.5), and Theorem 12.54.5 uses it through Theorem 12.35.1. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Section 12.50. So $(X, I, s, f \colon Y \to X_s)$ is an input over a field $k$ (Definition 12.32.20), $A = \mathcal{O}_{X, s}$, $X_s = \operatorname{Spec} A$, $X_s^* = X_s \setminus \{s\}$, $Y^* = f^{-1}(X_s^*)$ and $Y_s = f^{-1}(s)$, and $K$ is the function field of $X$. Inputs over $Y$, the blowup form, $\mathrm{Good}(M)$, $\mathrm{Bad}(M)$, $\mathcal{V}_s$, $G(M)$ and the facts (F1) to (F3) are as there. For two inputs $M_0 = \mathrm{Bl}_{K_0} Y$ and $M_1 = \mathrm{Bl}_{K_1} Y$ in blowup form we use the notation of Construction 12.50.6: $U_i = \mathrm{Good}(M_i)$, the model $V_2$ with $\pi \colon V_2 \to M_0$ and $\alpha \colon V_2 \to M_1$, the ideal $\mathcal{K}$ with $V_2 = \mathrm{Bl}_{\mathcal{K}} M_1$, its non-invertible part $\mathcal{K}'$ on $U_1$, the set $A_1 = \alpha^{-1}(U_1) = \mathrm{Bl}_{\mathcal{K}} U_1$, the output $W_1$ of Step 3, the model $V_3$, the set $L$ and the fundamental locus $\Phi$. The bad image $F_1$ is the set of points of $U_1$ over which $A_1$ is not good. A *choice in Step 2 in the wide sense* is an input $V_2$ over $Y$ in blowup form that dominates $M_0$ and $M_1$ and is good over $U_0$, that is, $\pi^{-1}(U_0) \subseteq \mathrm{Good}(V_2)$.

The ring $A$ is a regular local ring of dimension 4. It is a localization of a finitely generated $k$-algebra, so it is excellent, and every scheme of finite type over $A$ is excellent [EGA4, Scholie 7.8.3]. In particular such a scheme is universally catenary, its regular locus $\operatorname{Reg}$ is open, its singular locus $\operatorname{Sing}$ is closed, and the normalization of an integral one is finite.

For a scheme $P$ of finite type over $\operatorname{Spec} A$ we write $P_s$ for the closed fibre. It is a closed subscheme of $P$, and it is of finite type over the field $\kappa(s)$. Dimensions of subsets of $P_s$ are taken in $P_s$. So an irreducible locally closed subset $Z$ of $P_s$ with generic point $z$ has $\dim Z = \operatorname{trdeg}_{\kappa(s)} \kappa(z)$, which is the dimension of its closure in $P_s$ [Har, Chapter II, Exercise 3.20]. Two facts on schemes of finite type over a field are used without comment: a nonempty open subset of an irreducible set $Z$ has the dimension of $Z$, and an irreducible closed subset of $Z$ with the same finite dimension as $Z$ is equal to $Z$.

Let $p_1, \dots, p_m$ be points of a scheme $P$ that lie in one affine open set $\operatorname{Spec} R$. The *semilocalization* of $P$ at them is $\operatorname{Spec} R_\Sigma$, where $\Sigma$ is the complement in $R$ of the union of the primes $p_i$. The map $\operatorname{Spec} R_\Sigma \to P$ is flat, and its image is the set of generalizations of the $p_i$.

$\mathrm{RelPrinc}(k)$ is $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and $\mathrm{RelPrinc}^{\rm bl}(k)$ is the statement that every input over $k$ has a repair in blowup form. The statements over one function field $K/k$ of transcendence degree 4 are those of Definition 12.46.1. An input $(X, I, s, f)$ *has function field $K$* if $k(X) = K$.

We name four nodes of the proof tree of Target T8, as in Remark 12.50.25. Node N2 is the pointwise step $\mathrm{PS}(v)$ for the closed valuations $v$ (Definition 12.46.1, part 5). Its leaves N2a and N2c are proved in the handbook, and its leaves N2b (Abhyankar valuations without condition (C)), N2d and N2e (punctual local uniformization for valuations that are not Abhyankar) are open. Node N3a is the claim that $\mathrm{SP}^{\rm w}$ and local uniformization give $\mathrm{RelPrinc}$, which is Remark 12.50.10. Node N3b is the regress, Theorems 12.50.13 and 12.50.19. Node N3c is the termination of the regress (Remark 12.50.25).

### Four lemmas for the relative setting

The first lemma is Lemma 12.32.13 (Lemma B) and Lemma 12.36.15 over a base that need not be of finite type over a field. It removes the need to spread out in the plan after Conjecture 12.50.18.

**Lemma 12.54.1 (Lemma B over a general base).** Let $X$ be an integral Noetherian scheme in which every finite set of points lies in an affine open set. Let $\pi \colon Y \to X$ be projective and birational, with $Y$ integral and with an ample invertible sheaf. Let $G \subseteq X$ be open with $Y_G = Y \times_X G$ regular. Let $p_1, \dots, p_m$ be points of $X \setminus G$, let $S$ be the semilocalization of $X$ at them, and put $Y_S = Y \times_X S$. Let $Q \to Y_S$ be projective and birational, with $Q$ integral, and an isomorphism over $Y_S \times_X G$. Then there is a coherent ideal $\mathcal{H}_{\rm int} \subseteq \mathcal{O}_Y$ such that $W = \mathrm{Bl}_{\mathcal{H}_{\rm int}} Y$ satisfies $W \times_X S \cong Q$ over $Y_S$ and $W \times_X G \cong Y_G$ over $Y_G$. The same holds for Lemma 12.36.15, with an open set $O \subseteq X$ in place of $S$.

The hypothesis on $X$ holds if $X$ has an ample invertible sheaf. Indeed, by [EGA2, Corollaire 4.5.4], if $\mathcal{L}$ is ample on $X$, $Z \subseteq X$ is a finite set and $U$ is an open neighbourhood of $Z$, then there are $n \ge 1$ and $f \in \Gamma(X, \mathcal{L}^{\otimes n})$ such that $X_f$ is an affine open neighbourhood of $Z$ contained in $U$. In [EGA2, 4.5.3] an ample sheaf lives on a quasi-compact scheme, which a Noetherian scheme is.

Lean: none.

Status: proved here, given [EGA2, Corollaire 4.5.4], [EGA4, 1.8.4], [Har, Chapter II, Exercise 5.15], [Mat, Theorem 20.3] and [Stacks, Tag 0805].

*Proof.* We go through Steps 1 to 8 of the proof of Lemma 12.32.13 and record what each step uses about $X$ and $Y$.

- The semilocalization $S$ needs one affine open set that contains $p_1, \dots, p_m$. It exists by hypothesis, and $S \to X$ is flat.
- Step 1 uses only a closed immersion of $Q$ into a projective space $\mathbb{P}^n_{Y_S}$, with $Q$ integral. It exists because $Q \to Y_S$ is projective.
- Step 2 uses only that $Y$ is integral. Step 3 uses nothing about $X$ or $Y$.
- Step 4 uses the theorem of Chevalley for the morphism $\pi$, which is of finite type over the Noetherian scheme $X$ [EGA4, 1.8.4]. It also uses that a point in the closure of a constructible set $E$ is a specialization of a point of $E$. This holds in every Noetherian scheme: $E$ is a finite union of irreducible locally closed sets, and the closure of each of them is the closure of its generic point.
- Step 5 uses that $Y_G$ is regular, so that its local rings are factorial [Mat, Theorem 20.3].
- Step 6 extends a coherent sheaf from an open set, which needs only that $Y$ is Noetherian [Har, Chapter II, Exercise 5.15].
- Step 7 uses an ample invertible sheaf on $Y$. This is the only place where Lemma 12.32.13 used the base field, and Corollary 12.32.14 already records the generalization.
- Step 8 uses that blowing up commutes with the flat base change $Y_S \to Y$ [Stacks, Tag 0805].

Nothing else is used. The proof of Lemma 12.36.15 is the same proof with $O$ in place of $S$. $\square$

In the applications below every scheme is projective over $\operatorname{Spec} A$. Such a scheme has a very ample sheaf $\mathcal{O}(1)$ relative to the affine base $\operatorname{Spec} A$, so $\mathcal{O}(1)$ is ample [EGA2, 4.5.10 (i)], and Lemma 12.54.1 applies with $X$ and $Y$ any two of these schemes.

The second lemma replaces the statement "points closed in an open subset of a variety are closed points", which fails for schemes over $\operatorname{Spec} A$.

**Lemma 12.54.2 (closed points in the closed fibre).** Let $P$ be a scheme of finite type over $\operatorname{Spec} A$, and let $O \subseteq P$ be open. Let $x \in O \cap P_s$ be closed in $O \cap P_s$. Then $x$ is a closed point of $P$.

Lean: none.

Status: proved here, given [AM69, Propositions 5.7 and 7.9].

*Proof.* The open subset $O \cap P_s$ of $P_s$ is of finite type over $\kappa(s)$. Let $\operatorname{Spec} R$ be an affine open subset of $O \cap P_s$ that contains $x$. Then $x$ is a maximal ideal of the finitely generated $\kappa(s)$-algebra $R$, so $\kappa(x)$ is finite over $\kappa(s)$ by the lemma of Zariski [AM69, Proposition 7.9]. Let $\operatorname{Spec} R'$ be any affine open subset of $P_s$ that contains $x$, and let $\mathfrak{p}_x$ be the prime of $x$ in $R'$. The domain $R' / \mathfrak{p}_x$ lies in $\kappa(x)$ and contains $\kappa(s)$, so it is integral over $\kappa(s)$, and it is a field [AM69, Proposition 5.7]. So $x$ is closed in every affine open subset of $P_s$ that contains it. Let $y$ be a point of the closure of $\{x\}$ in $P_s$. An affine open neighbourhood of $y$ in $P_s$ meets $\{x\}$, so it contains $x$. In it $x$ is closed, so $y = x$. So $x$ is closed in $P_s$. Since $s$ is the closed point of $\operatorname{Spec} A$, the fibre $P_s$ is closed in $P$, and so $x$ is closed in $P$. $\square$

The scheme $P$ itself need not be Jacobson. In $\operatorname{Spec} A$, a prime of height 3 is a closed point of the punctured spectrum $X_s^*$, and it is not closed in $\operatorname{Spec} A$ (Exercise 1). So the lemma needs $x$ in the closed fibre.

The third lemma computes heights by the dimension formula.

**Lemma 12.54.3 (heights over $s$).** Let $P$ be an integral scheme of finite type over $\operatorname{Spec} A$ whose function field is $K$. Then for every $x \in P_s$,
$$\dim \mathcal{O}_{P, x} = 4 - \operatorname{trdeg}_{\kappa(s)} \kappa(x) = 4 - \dim \overline{\{x\}},$$
where the closure is taken in $P_s$. More generally, let $P' \to P$ be a dominant morphism of finite type between integral schemes of finite type over $\operatorname{Spec} A$ with the same function field, and let $y \in P'$ lie over $x \in P$. Then $\dim \mathcal{O}_{P', y} = \dim \mathcal{O}_{P, x} - \operatorname{trdeg}_{\kappa(x)} \kappa(y) \le \dim \mathcal{O}_{P, x}$.

Lean: none.

Status: proved here, given [Stacks, Tag 02JU] and [Har, Chapter II, Exercise 3.20].

*Proof.* The ring $A$ is universally catenary, and so is every scheme of finite type over it. So the dimension formula holds with equality [Stacks, Tag 02JU]. For $P \to \operatorname{Spec} A$ and a point $x$ over $s$ it reads $\dim \mathcal{O}_{P, x} + \operatorname{trdeg}_{\kappa(s)} \kappa(x) = \dim A + \operatorname{trdeg}_K K = 4$. The closure of $x$ in the finite type $\kappa(s)$-scheme $P_s$ is integral with function field $\kappa(x)$, so its dimension is $\operatorname{trdeg}_{\kappa(s)} \kappa(x)$ [Har, Chapter II, Exercise 3.20]. The second claim is the dimension formula for the local homomorphism $\mathcal{O}_{P, x} \to \mathcal{O}_{P', y}$, whose fraction field extension has transcendence degree 0. $\square$

The fourth lemma is used to pass from the pointwise step to the closed points of $\mathcal{V}_s$.

**Lemma 12.54.4 (closed points of $\mathcal{V}_s$ are closed valuations).** Let $\nu$ be a closed point of the space $\mathcal{V}_s$. Then the residue field $\kappa_\nu$ is algebraic over $k$. So $\nu$ is a closed valuation of $K/k$ (Definition 12.46.1, part 1), and $(X, s)$ is a regular closed center of $\nu$.

Lean: none.

Status: proved here, given [AM69, Theorem 5.21 and Proposition 7.9].

*Proof.* The open sets of $\mathcal{V}_s$ are generated by the sets $U(S) = \{\mu : S \subseteq \mathcal{O}_\mu\}$ for finite $S \subseteq K$. So $\mu$ lies in the closure of $\{\nu\}$ if and only if every finite subset of $\mathcal{O}_\mu$ lies in $\mathcal{O}_\nu$, that is, if and only if $\mathcal{O}_\mu \subseteq \mathcal{O}_\nu$.

Suppose that $\kappa_\nu$ is transcendental over $\kappa(s)$, and let $x \in \kappa_\nu$ be transcendental over $\kappa(s)$. The valuation ring of $\kappa(s)(x)$ at $x = 0$ is nontrivial and contains $\kappa(s)$. It extends to a valuation ring $D$ of $\kappa_\nu$ [AM69, Theorem 5.21], and $D \ne \kappa_\nu$. Let $\mathcal{O}_\mu$ be the preimage of $D$ in $\mathcal{O}_\nu$. It is a valuation ring of $K$, and $\mathcal{O}_\mu \subsetneq \mathcal{O}_\nu$. It contains $A$, because the image of $A$ in $\kappa_\nu$ is $\kappa(s) \subseteq D$. It dominates $A$, because its maximal ideal contains $\mathfrak{m}_\nu \supseteq \mathfrak{m}_A$. So $\mu \in \mathcal{V}_s$, $\mu \ne \nu$, and $\mu$ lies in the closure of $\{\nu\}$. This contradicts the closedness of $\nu$.

So $\kappa_\nu$ is algebraic over $\kappa(s)$. The point $s$ is a closed point of the variety $X$, so $\kappa(s)$ is finite over $k$ [AM69, Proposition 7.9], and $\kappa_\nu$ is algebraic over $k$. The valuation $\nu$ is trivial on $k \subseteq A$, and it is centered at $s$ on the regular quasi-projective model $X$ of $K/k$. $\square$

### The relative form of Theorem 12.36.14

**Theorem 12.54.5 (the relative form of Theorem 12.36.14).** Let $M_0$ and $M_1$ be inputs over $Y$ in blowup form, and let $V_2$ be a choice in Step 2 in the wide sense, for example the $V_2$ of Step 2 of Construction 12.50.6. Then there is a projective birational morphism $h \colon V_2^+ \to V_2$ with these properties.

1. $V_2^+$ is integral and normal.
2. $h$ is an isomorphism over $\operatorname{Reg}(V_2)$, and so over $\mathrm{Good}(V_2)$.
3. The bad image $F^+$ of $(\alpha h)^{-1}(U_1) \to U_1$, the set of points of $U_1$ over which $(\alpha h)^{-1}(U_1)$ is not good, is a finite set of closed points of $M_1$, and $F^+ \subseteq \alpha(\operatorname{Sing} V_2) \cap U_1$.
4. $V_2^+$ is an input over $Y$. It dominates $M_0$ by $\pi h$ and $M_1$ by $\alpha h$, and $(\pi h)^{-1}(U_0)$ is good.

In particular Conjecture 12.50.18 holds. The proof uses neither K1, nor $\mathrm{RelPrinc}(k)$, nor $\mathrm{SP}^{\rm w}$.

Lean: none.

Status: proved here, given Theorem 12.5.7, Theorem 12.35.1 (so [CP19, Theorem 1.1], whose clause 2 is only sketched in [CP19], [CP19, Proposition 4.4] and [CJS20, Theorem 0.1]), Lemmas 12.54.1 to 12.54.3, [EGA4, Scholie 7.8.3], [Mat, Theorem 23.8], [AM69, Proposition 5.12], [Stacks, Tags 0BCL and 0C4P] and [Har, Chapter II, Exercise 4.9].

The model $V_2^+$ need not be in blowup form over $Y$, so it need not be a choice in the wide sense. Corollary 12.54.6 restores the blowup form at the cost of one call of $\mathrm{SP}^{\rm w}$.

*Proof.* Every scheme in the proof is obtained from $V_2$ by finitely many normalizations and blowups along coherent ideals. A blowup along a coherent ideal is projective. A normalization is finite, so it is proper and affine, the structure sheaf is relatively ample for it, and it is projective [Stacks, Tag 0BCL]. A composite of projective morphisms is projective [Stacks, Tag 0C4P], [Har, Chapter II, Exercise 4.9]. So every scheme in the proof is projective over $V_2$, over $Y$ and over $\operatorname{Spec} A$. By the Conventions it is excellent, and by the paragraph after Lemma 12.54.1 it has an ample invertible sheaf, so Lemma 12.54.1 applies to it.

*Step R0 (the singular set lies in the closed fibre).* The part $V_2^*$ of $V_2$ over $X_s^*$ is identified with $Y^*$, which is regular and on which $I$ is invertible, by (H2). So $V_2^* \subseteq \mathrm{Good}(V_2) \subseteq \operatorname{Reg}(V_2)$, and $\operatorname{Sing}(V_2) \subseteq V_{2, s}$.

*Step R1 (normalize).* Let $\rho \colon P \to V_2$ be the normalization. It is finite, and it is an isomorphism over the normal locus of $V_2$, which contains $\operatorname{Reg}(V_2)$. So $P$ is integral and normal, it is an isomorphism over $Y^*$, and $\rho^{-1}(\operatorname{Reg} V_2) \subseteq \operatorname{Reg}(P)$. Put $\alpha_P = \alpha \rho$, $A_P = \alpha_P^{-1}(U_1)$, which is open in $P$, and $B_P = \operatorname{Sing}(P) \cap A_P$. Then $\operatorname{Sing}(P) \subseteq \rho^{-1}(\operatorname{Sing} V_2) \subseteq P_s$. The normal scheme $P$ satisfies the condition $R_1$ [Mat, Theorem 23.8], so every point of $\operatorname{Sing}(P)$ has height at least 2. By Lemma 12.54.3 its closure in $P_s$ has dimension at most 2. So $B_P$ is closed in $A_P$, it lies in $P_s$, and it has finitely many irreducible components, each of dimension at most 2.

*Step R2 (bad equals singular over $U_1$).* Let $P'$ be an integral scheme with a dominant morphism $\beta \colon P' \to M_1$, and let $x \in P'$ with $\beta(x) \in U_1$. On $U_1 = \mathrm{Good}(M_1)$ the ideal $I \mathcal{O}_{M_1}$ is invertible, so at $\beta(x)$ it is generated by one nonzero element. The local homomorphism $\mathcal{O}_{M_1, \beta(x)} \to \mathcal{O}_{P', x}$ is injective, because $\beta$ is dominant and both schemes are integral. So $I \mathcal{O}_{P', x}$ is generated by one nonzero element of a domain, and it is invertible. Hence $x$ is a good point of $P'$ if and only if $P'$ is regular at $x$. We apply this to every scheme of the proof over $A_P$.

*Step R3 (the surface step).* If $B_P$ has no component of dimension 2, put $P_1 = P$ and $h_1 = \mathrm{id}$. Otherwise let $\zeta_1, \dots, \zeta_r$ be the generic points of the components of dimension 2 of $B_P$. Each $\zeta_j$ has height 2 by Lemma 12.54.3, and no $\zeta_j$ specializes to another, since their closures are distinct irreducible sets of the same dimension. Let $S_1$ be the semilocalization of $P$ at $\zeta_1, \dots, \zeta_r$. It is affine, integral, normal and excellent, its maximal ideals are the $\zeta_j$, so it has dimension 2, and $\operatorname{Reg}(S_1) = S_1 \times_P \operatorname{Reg}(P)$, because the local rings of $S_1$ are local rings of $P$.

Theorem 12.5.7 gives a sequence of normalizations and blowups of singular loci that ends with a regular scheme $R_1$ and a morphism $R_1 \to S_1$. It is projective and birational, because it is a composite of finite morphisms and blowups over the affine scheme $S_1$. Its centers are nowhere dense, so $R_1$ is integral, and it is an isomorphism over $\operatorname{Reg}(S_1)$, because a normalization is an isomorphism over the normal locus and the blowup of the singular locus is an isomorphism off it. Apply Lemma 12.54.1 with $X = Y = P$, $\pi = \mathrm{id}$, $G = \operatorname{Reg}(P)$, the points $\zeta_j \notin G$ and $Q = R_1$. It gives $Q_1 = \mathrm{Bl}_{\mathcal{H}_1} P$ with $Q_1 \times_P S_1 \cong R_1$ and $Q_1 \times_P \operatorname{Reg}(P) \cong \operatorname{Reg}(P)$. Let $P_1$ be the normalization of $Q_1$, and $h_1 \colon P_1 \to P$ the composite. The normalization is an isomorphism over the normal locus of $Q_1$, which is open and contains every point of $Q_1$ over $S_1$ or over $\operatorname{Reg}(P)$, since the local rings there are regular. Normalization commutes with localization [AM69, Proposition 5.12]. So $P_1 \times_P S_1 \cong R_1$ is regular, and $h_1$ is projective, birational and an isomorphism over $\operatorname{Reg}(P)$.

Put $C_1 = h_1(\operatorname{Sing} P_1)$. It is closed, because $\operatorname{Sing}(P_1)$ is closed and $h_1$ is proper. It misses $\operatorname{Reg}(P)$, so $C_1 \subseteq \operatorname{Sing}(P) \subseteq P_s$. It contains no $\zeta_j$, because every point of $P_1$ over $\zeta_j$ lies over $S_1$, where $P_1$ is regular.

We claim that $\dim (C_1 \cap A_P) \le 1$. Let $Z$ be an irreducible component of $C_1 \cap A_P$ of dimension 2. It is an irreducible closed subset of $B_P$, so it lies in an irreducible component $B'$ of $B_P$, and $\dim B' \le 2$. So $Z = B'$, and $B'$ is a component of dimension 2. Its generic point is some $\zeta_j$, and $\zeta_j \in Z \subseteq C_1$. This is a contradiction.

*Step R4 (the curve step).* Let $C_0$ be an irreducible component of $C_1$ that meets $A_P$. Then $C_0 \cap A_P$ is a nonempty open subset of $C_0$, so it has the dimension of $C_0$, and it lies in $C_1 \cap A_P$. So $\dim C_0 \le 1$. If no component of $C_1$ of dimension 1 meets $A_P$, then $C_1 \cap A_P$ is finite. In that case put $P^+ = P_1$ and $h_P = h_1$, and go to Step R5.

Otherwise let $p_1, \dots, p_m$ be the generic points of the components of $C_1$ of dimension 1 that meet $A_P$. They lie in $A_P$, they are pairwise incomparable, and they have height 3 by Lemma 12.54.3. Let $S_2$ be the semilocalization of $P$ at them, and put $G' = P \setminus C_1$. Then $G'$ is open, $\operatorname{Reg}(P) \subseteq G'$, $h_1^{-1}(G')$ is regular by the definition of $C_1$, and no $p_i$ lies in $G'$.

The scheme $(P_1)_{S_2} = P_1 \times_P S_2$ is integral and normal, and it is projective over the affine excellent scheme $S_2$. So it is Noetherian, separated and excellent, and it has an ample invertible sheaf [EGA2, 4.5.10 (i)]. Its dimension is at most 3. Indeed, its closed points lie over closed points of $S_2$, because $(P_1)_{S_2} \to S_2$ is proper, so they lie over some $p_i$. Lemma 12.54.3, applied to $h_1$, gives $\dim \mathcal{O}_{P_1, y} \le \dim \mathcal{O}_{P, p_i} = 3$ for every point $y$ over $p_i$.

Theorem 12.35.1 applies to $(P_1)_{S_2}$. It gives a projective birational morphism $\tilde Q \to (P_1)_{S_2}$ with $\tilde Q$ regular that is an isomorphism over $\operatorname{Reg}((P_1)_{S_2})$. Since $(P_1)_{S_2}$ is integral, the integral clause of Theorem 12.35.1 gives that $\tilde Q$ is integral. The regular locus contains $(P_1)_{S_2} \times_P G'$. Apply Lemma 12.54.1 with $X = P$, $Y = P_1$, $\pi = h_1$, $G = G'$, the points $p_i$ and $Q = \tilde Q$. It gives $Q_2 = \mathrm{Bl}_{\mathcal{H}_2} P_1$ with $Q_2 \times_P S_2 \cong \tilde Q$ and $Q_2 \times_P G' \cong h_1^{-1}(G')$. Let $P^+$ be the normalization of $Q_2$. As in Step R3, $P^+ \to Q_2$ is an isomorphism over every point over $S_2$ or over $G'$, since $Q_2$ is regular there. Let $h_P \colon P^+ \to P$ be the composite. It is projective and birational. It is an isomorphism over $\operatorname{Reg}(P)$, because $h_1$ is an isomorphism over $\operatorname{Reg}(P)$, and $P^+ \to P_1$ is an isomorphism over $h_1^{-1}(G') \supseteq h_1^{-1}(\operatorname{Reg} P)$. The morphism $h_1$ need not be an isomorphism over all of $G'$, and the argument does not need this.

*Step R5 (finiteness and closed points).* Put $B^+ = h_P(\operatorname{Sing} P^+) \cap A_P$. It is closed in $A_P$. Since $P^+$ is regular over $G'$, $B^+ \subseteq C_1 \cap A_P \subseteq P_s$. Since $P^+$ is regular over $S_2$, no $p_i$ lies in $B^+$.

Suppose that $B^+$ has an irreducible component $T_0$ of dimension 1. The closure of $T_0$ in $P$ is an irreducible closed subset of $C_1$ that meets $A_P$, so it lies in a component $C_0$ of $C_1$ that meets $A_P$. By Step R4, $\dim C_0 \le 1$, so the closure of $T_0$ is $C_0$, and the generic point of $C_0$ is some $p_i$. The set $T_0$ is closed in $A_P$, irreducible, and has closure $C_0$, so it contains the generic point $p_i$ of $C_0$. Then $p_i \in B^+$, which is a contradiction.

So $B^+$ is a closed subset of $A_P \cap P_s$ of dimension 0. It has finitely many irreducible components, and each is a point that is closed in the open subset $A_P \cap P_s$ of $P_s$. By Lemma 12.54.2 these points are closed points of $P$. This is the one place where the proof of Theorem 12.36.14 does not carry over as written: there the points are closed because they are closed in an open subset of a variety, and varieties are Jacobson schemes. The scheme $P$ is not Jacobson.

Put $V_2^+ = P^+$ and $h = \rho h_P$. By Step R2 the bad points of $V_2^+$ over $U_1$ are its singular points over $U_1$, so the image of these points in $U_1$ is $F^+ = \alpha_P(B^+)$. The morphism $\alpha_P$ is proper, so it is closed, and it maps closed points to closed points. So $F^+$ is a finite set of closed points of $M_1$, and $F^+ \subseteq U_1$. Since $B^+ \subseteq C_1 \subseteq \operatorname{Sing}(P) \subseteq \rho^{-1}(\operatorname{Sing} V_2)$, we get $F^+ \subseteq \alpha(\operatorname{Sing} V_2)$. This is part 3.

Part 1 holds because $P^+$ is a normalization. For part 2, $\rho$ is an isomorphism over $\operatorname{Reg}(V_2)$, and $\rho^{-1}(\operatorname{Reg} V_2) \subseteq \operatorname{Reg}(P)$, over which $h_P$ is an isomorphism. For part 4, $V_2^+$ is integral and projective over $Y$, and $h$ is an isomorphism over $V_2^* \subseteq \operatorname{Reg}(V_2)$, so $V_2^+ \to Y$ is an isomorphism over $Y^*$. It dominates $M_0$ by $\pi h$ and $M_1$ by $\alpha h$. Finally $\pi^{-1}(U_0) \subseteq \mathrm{Good}(V_2) \subseteq \operatorname{Reg}(V_2)$, and $h$ is an isomorphism over it, so $(\pi h)^{-1}(U_0) \cong \pi^{-1}(U_0)$ is good. $\square$

**Corollary 12.54.6 (the blowup form from one call of $\mathrm{SP}^{\rm w}$).** Keep the notation of Theorem 12.54.5. Let $\mathrm{Bl}_{\mathfrak{K}} Y$ be a $Y^*$-admissible blowup that dominates $V_2^+$ (Theorem 12.35.2), and assume $\mathrm{SP}^{\rm w}$ at the SP-datum $(V_2^+, \mathrm{Good}(V_2^+), \mathfrak{K} \mathcal{O}_{\mathrm{Good}(V_2^+)})$. Then there is a choice $V_2^{\rm bl}$ in Step 2 in the wide sense whose bad image $F_1$ is a finite set of closed points of $M_1$ with $F_1 \subseteq F^+$. So Theorem 12.50.17 applies to $V_2^{\rm bl}$.

The hypothesis holds if the finitely many inputs $D_t$ of Theorem 12.50.13 for this SP-datum have repairs in blowup form. It also holds under $\mathrm{RelPrinc}(k)$, by Theorem 12.50.14, part 1.

Lean: none.

Status: proved here, given Proposition 12.50.11, Theorem 12.35.2 and Theorem 12.50.13.

*Proof.* The triple is an SP-datum, because $V(\mathfrak{K}) \subseteq Y_s$. Proposition 12.50.11 applies to the input $M = V_2^+$, which is projective over $Y$, and its proof uses $\mathrm{SP}^{\rm w}$ at this SP-datum only. It gives an input $M'''$ over $Y$ in blowup form that dominates $V_2^+$, such that the preimage of $\mathrm{Good}(V_2^+)$ in $M'''$ is good. So $M'''$ dominates $M_0$ and $M_1$. The preimage of $U_0$ in $M'''$ lies over $(\pi h)^{-1}(U_0) \subseteq \mathrm{Good}(V_2^+)$, so it is good, and $M'''$ is a choice in the wide sense. Put $V_2^{\rm bl} = M'''$. Its bad points over $U_1$ lie over $\mathrm{Bad}(V_2^+) \cap (\alpha h)^{-1}(U_1)$, whose image in $U_1$ is $F^+$. So $F_1 \subseteq F^+$, and a subset of a finite set of closed points of $M_1$ is again such a set. The last two claims are Theorem 12.50.13 and Theorem 12.50.14, part 1. $\square$

The SP-datum can be made smaller. Put $U^+ = \mathrm{Good}(V_2^+) \cap \big( (\pi h)^{-1}(U_0) \cup (\alpha h)^{-1}(U_1 \setminus F^+) \big)$. This set is open, because $F^+$ is a finite set of closed points of $M_1$, and the same proof works with the SP-datum $(V_2^+, U^+, \mathfrak{K} \mathcal{O}_{U^+})$. As a heuristic, and with no claim attached, we record why some input of the kind of $\mathrm{SP}^{\rm w}$ seems to be needed for the blowup form. The theorem of Raynaud and Gruson gives the blowup $\mathrm{Bl}_{\mathfrak{K} \mathcal{O}} V_2^+$, but $\mathfrak{K} \mathcal{O}_{V_2^+}$ can fail to be invertible at regular points of $V_2^+$ over curves or surfaces of $U_1$. Blowing it up can create singular points over infinitely many points of $U_1$, and to repair them is exactly $\mathrm{SP}^{\rm w}$ at the datum above. The proof of Theorem 12.36.14 does not meet this problem, because Construction 12.7.11 works with normal projective models and does not ask for the blowup form.

**Remark 12.54.7 (the six-step plan of Section 12.50, compared).** The table compares the proof of Theorem 12.36.14 with the proof of Theorem 12.54.5.

| Proof of Theorem 12.36.14 | Proof of Theorem 12.54.5 | Change |
|---|---|---|
| $V_2$ is normal by construction (Construction 12.7.11). | $V_2$ is a blowup of $M_0$ and can fail to be normal. Step R1 normalizes. | Normalization is finite because $A$ is excellent. It loses the blowup form, which Corollary 12.54.6 restores. |
| The bad set is $\operatorname{Sing}(V_2) \cap \alpha^{-1}(\operatorname{Reg} V_1)$. | Bad equals singular over $U_1$ (Step R2). | The ideal $I$ enters only here, through its invertibility on $U_1$. |
| Dimension counts in a 4-fold over $k$. | Heights by the dimension formula over $A$ (Lemma 12.54.3). Dimensions are taken in the closed fibre. | Everything singular lies in the closed fibre (Step R0), so the dimensions in the fibre are the right ones. |
| Lemma 12.32.13 over a quasi-projective variety. | Lemma 12.54.1 over a base with an ample sheaf. | Step 4 of the plan (spread out before Lemma B) is not needed. |
| Theorem 12.5.7 at the surfaces. | Theorem 12.5.7 at the semilocalization $S_1$. | None. |
| Theorem 12.35.1 at the curves. | Theorem 12.35.1 at $(P_1)_{S_2}$, of dimension at most 3 by Lemma 12.54.3. | The integral clause of Theorem 12.35.1 gives that $\tilde Q$ is integral. Corollary 12.35.8 is not needed. |
| Points closed in an open set of a variety are closed points. | Lemma 12.54.2 and the properness of $\alpha_P$. | This is the step that fails as written, since $V_2$ is not a Jacobson scheme. |
| Theorem 12.36.14 gives a choice in Step 2 with a normal model. | Theorem 12.54.5 gives a normal model, and Corollary 12.54.6 gives the blowup form with one call of $\mathrm{SP}^{\rm w}$. | The blowup form is needed for (F2) and for the gluing of Remark 12.32.23(b) in Theorems 12.50.13 and 12.50.17. |

The spread-out route of step 4 also works, if one takes $G = \operatorname{Reg}(V_2^\circ)$ on the spread-out model and localizes at the end, but it creates singular points off the fibre over $s$ that the proof must then ignore. Lemma 12.54.1 avoids this.

*Base change.* The base of the problem is $\operatorname{Spec} A$, of dimension 4. No step base changes to a discrete valuation ring, to a curve, or to any base that is not flat over the schemes of the proof. The only base changes are restrictions to open sets and the flat localizations $S_1 \to P$ and $S_2 \to P$. Blowing up commutes with them [Stacks, Tag 0805], normalization commutes with them [AM69, Proposition 5.12], and regularity is a property of local rings, which agree. No resolution is pulled back along a morphism that is not flat. In characteristic $p$ such a pullback would not be safe.

*The closed fibre and the part over $X_s^*$.* The part of every model over $X_s^*$ is $Y^*$, which is regular with $I$ invertible, and every modification in the proof is an isomorphism over $\operatorname{Reg}(V_2) \supseteq V_2^*$. So the proof takes place in the closed fibre, and this is why heights and closed points are computed there.

*Flatness.* The morphism $V_2 \to \operatorname{Spec} A$ is not flat in general: its closed fibre can have dimension 3, while its fibres over $X_s^*$ are single points. Nothing in the proof uses flatness of $V_2$ over $A$. Flatness of $\operatorname{Spec} A \to X$ is used in Lemma 12.50.12 and in Theorems 12.50.13 and 12.50.17, and not in Theorem 12.54.5.

**Remark 12.54.8 (the status of Theorem 12.50.19 and of node N3b).** Theorem 12.54.5 proves Conjecture 12.50.18, and Corollary 12.54.6 shows that step 6 of the plan costs exactly the inputs $D_t$ that Theorem 12.50.19, item 1, already lists. So Theorem 12.50.19 no longer depends on Conjecture 12.50.18, and it is a proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results. Three things stay as they were.

1. Theorem 12.50.19 keeps $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ at the closed points $\nu$ of $\mathcal{V}_s$ as a hypothesis. This is node N2. On the chain of Theorem 12.54.14 it is supplied by $\mathrm{PS}^{\rm bl}(K)$ through Lemma 12.54.4.
2. Through Theorem 12.54.5, Theorem 12.50.19 now depends on Theorem 12.35.1, so on clause 2 of [CP19, Theorem 1.1], which [CP19] proves only by a sketch in Proposition 4.6, Step 4, and on [CJS20, Theorem 0.1]. The isomorphism over the regular locus that Step R4 needs is a conclusion of the kind that clause 2 gives. For the chain as a whole this risk was already present through Corollary 12.36.17. For node N3b by itself it is new.
3. Theorem 12.50.13 reduces $\mathrm{SP}^{\rm w}$, and every use in Section 12.50 needs only $\mathrm{SP}^{\rm w}$. The planning of this chapter states node N3b for the strong form of strong principalization over the closed fibre (Remark 12.50.4, part 3), which asks in addition for compatibility with restriction and for centers in the non-principal locus. The strong form implies $\mathrm{SP}^{\rm w}$, so the chain needs only the $\mathrm{SP}^{\rm w}$ form. The strong form of N3b is not proved, and the wording of node N3b in the proof tree should be changed to the $\mathrm{SP}^{\rm w}$ form.

So node N3b is closed in its $\mathrm{SP}^{\rm w}$ form, as a proved reduction given cited results: Theorems 12.50.13 and 12.50.19, given Theorem A (Theorem 12.32.17, so [CP19, Proposition 4.4] through Theorem 12.21.2), Theorem 12.35.1 (so [CP19, Theorem 1.1] with its sketched clause 2) and Theorem 12.5.7, with $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis of Theorem 12.50.19. Nothing in it bears on termination, which is node N3c.

Lean: none.

Status: proved here, given Theorem 12.54.5, Corollary 12.54.6 and Theorem 12.50.19.

### The agreement condition

By Corollary 12.50.9 and Theorem 12.50.8, the only hypothesis of the relative patching that $\mathrm{SP}^{\rm w}$ and local uniformization do not give is (A$^{\rm w}$)$^{\rm rel}$, which case (c) of Step 6 uses. Theorem 12.50.17 obtains it from one property of the output of Step 3. We isolate this property.

**Definition 12.54.9 (the agreement condition).** Let $M_0$ and $M_1$ be inputs over $Y$ in blowup form, and let $V_2$ be a choice in Step 2 in the wide sense whose bad image $F_1$ is a finite set of closed points of $M_1$.

1. $\mathrm{AG}(V_2)$ is the statement: there is an output $W_1 = \mathrm{Bl}_{H_1} U_1$ of $\mathrm{SP}^{\rm w}$ for the SP-datum $(M_1, U_1, \mathcal{K}|_{U_1})$ of Step 3 such that the morphism $W_1 \to A_1$ is an isomorphism over $A_1 \setminus \alpha^{-1}(F_1)$. Such a $W_1$ *witnesses* $\mathrm{AG}(V_2)$.
2. $\mathrm{AG}(Y)$ is the statement: for every pair $M_0, M_1$ of inputs over $Y$ in blowup form there is a choice $V_2$ in Step 2 in the wide sense whose bad image is a finite set of closed points of $M_1$ and for which $\mathrm{AG}(V_2)$ holds.
3. Let $K/k$ be a function field of transcendence degree 4. $\mathrm{AG}(K)$ is the statement that $\mathrm{AG}(Y)$ holds for every input $Y$ over $k$ with function field $K$. In the same way, $\mathrm{SP}^{\rm w}(K)$ is the statement that $\mathrm{SP}^{\rm w}(Y)$ holds for every such input, and $\mathrm{RelPrinc}^{\rm bl}(K)$ is the statement that every such input has a repair in blowup form. $\mathrm{PS}^{\rm bl}(K)$ is the statement that $\mathrm{PS}(v)$ holds in blowup form for every closed valuation $v$ of $K/k$ (Definition 12.46.1, part 5).

Lean: none.

Status: definition.

The morphism $W_1 \to A_1$ in part 1 exists, because $\mathcal{K} \mathcal{O}_{W_1}$ is invertible. By the argument of Lemma 12.50.1, part 4, with $U_1$ in place of $Y$, it is the blowup $W_1 \cong \mathrm{Bl}_{H_1 \mathcal{O}_{A_1}} A_1$, so it is projective.

**Proposition 12.54.10 (agreement and the inputs $E_t$).** Let $V_2$ be as in Definition 12.54.9, and let $E_t$, for $t \in F_1$, be the inputs of Theorem 12.50.17.

1. If $W_1$ witnesses $\mathrm{AG}(V_2)$, then Construction 12.50.6 with this $V_2$ and this $W_1$ satisfies (A$^{\rm w}$)$^{\rm rel}$, with $\tilde U_2 = \mathrm{Good}(V_2) \setminus \alpha^{-1}(F_1)$.
2. If every $E_t$ has a repair in blowup form, then $\mathrm{AG}(V_2)$ holds.
3. If $\mathrm{AG}(V_2)$ holds, then every $E_t$ has a repair. If also $\mathrm{SP}^{\rm w}$ holds at the SP-datum of the proof of Proposition 12.50.11 for this repair, then $E_t$ has a repair in blowup form.
4. Assume $V(\mathcal{K}') \not\subseteq F_1$, and let $W_1$ be an output of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3. Then there is another output $W_1'$ of $\mathrm{SP}^{\rm w}$ for this SP-datum such that $W_1' \to A_1$ is not an isomorphism over $A_1 \setminus \alpha^{-1}(F_1)$. So the statement "every output of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3 witnesses $\mathrm{AG}(V_2)$" is false whenever $V(\mathcal{K}') \not\subseteq F_1$ and an output exists.

Lean: none.

Status: parts 1 and 4 are proved here. Part 2 is proved here, given Theorem 12.50.17. Part 3 is proved here, given Proposition 12.50.11 for its second claim. Part 4 refutes the strengthening of AG to every output; Example 12.54.11 gives an instance.

*Proof.* 1. The last paragraph of the proof of Theorem 12.50.17 uses only two facts: $W_1 \to A_1$ is an isomorphism over $A_1 \setminus \alpha^{-1}(F_1)$, and $\alpha^{-1}(F_1)$ is closed in $V_2$. The first is the hypothesis. The second holds because $F_1$ is a finite set of closed points of $M_1$. In detail, the rational map $V_2 \dashrightarrow V_3$ is a morphism on $A_1 \setminus \alpha^{-1}(F_1)$, so $\Phi \cap A_1 \subseteq \alpha^{-1}(F_1)$. The set $\alpha^{-1}(F_1)$ misses $L$ by Lemma 12.50.16, so $\tilde U_2$ is open and contains $L$ by property (i) of Construction 12.50.6. Then $\Phi \cap \tilde U_2 \subseteq V_2 \setminus A_1$, which is closed, so $\overline{\Phi \cap \tilde U_2} \cap A_1 = \emptyset$.

2. The proof of Theorem 12.50.17 glues the repairs of the $E_t$ to a good model $Y'^\circ$ that is isomorphic to $\mathrm{Bl}_{\mathcal{K}^\circ} U_1^\circ$ over $U_1^\circ \setminus F_1$, and it localizes to an output $W_1 = Y'$ of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3. By (F3), $W_1 \to A_1$ is an isomorphism over $U_1 \setminus F_1$, that is, over $A_1 \setminus \alpha^{-1}(F_1)$. So $W_1$ witnesses $\mathrm{AG}(V_2)$.

3. Let $W_1$ witness $\mathrm{AG}(V_2)$, let $t \in F_1$, and put $O_t = \mathcal{O}_{M_1, t} = \mathcal{O}_{U_1^\circ, t}$. By Lemma 12.50.12 and (F3), the model of $E_t$ is $A_1 \times_{U_1} \operatorname{Spec} O_t$. The localization $W_1 \times_{U_1} \operatorname{Spec} O_t$ maps to it. This map is projective, by the paragraph after Definition 12.54.9 and (F3), and it is birational. The localization is regular, because its local rings are local rings of $W_1$, and $\mathcal{K}$ is invertible on it. Let $u$ be a point of the punctured spectrum of $O_t$. It is a proper generalization of $t$, so it is not a closed point of $M_1$, and it is not in $F_1$. So $W_1 \to A_1$ is an isomorphism over $\alpha^{-1}(u)$. Hence the localization is a repair of $E_t$. The second claim is Proposition 12.50.11, part 2, applied to $E_t$, whose proof uses $\mathrm{SP}^{\rm w}$ at that one SP-datum.

4. The set $F_1$ is closed in $U_1$ (Lemma 12.50.16), so $V(\mathcal{K}') \setminus F_1$ is a nonempty closed subset of the open set $U_1 \setminus F_1$, and it lies in $M_{1, s}$. It is a nonempty closed subset of the scheme $(U_1 \setminus F_1) \cap M_{1, s}$ of finite type over $\kappa(s)$, so it contains a point $u$ that is closed in $(U_1 \setminus F_1) \cap M_{1, s}$. By Lemma 12.54.2, $u$ is a closed point of $M_1$. The morphism $W_1 \to U_1$ is proper and birational, so it is surjective, and its fibre over $u$ is a nonempty closed subset of $W_1$ of finite type over $\kappa(u)$. Let $x$ be a closed point of this fibre. It is a closed point of $W_1$. Put $W_1' = \mathrm{Bl}_x W_1$, the blowup at the reduced point $x$.

$W_1'$ is integral and regular, because $W_1$ is regular at $x$. The ideal $\mathcal{K} \mathcal{O}_{W_1'}$ is invertible. The morphism $W_1' \to U_1$ is projective and birational, and it is an isomorphism over $U_1 \setminus V(\mathcal{K}')$, because $W_1 \to U_1$ is one there and $x$ lies over $u \in V(\mathcal{K}')$. By Remark 12.50.4, part 1, $W_1' \cong \mathrm{Bl}_H U_1$ with $V(H) \subseteq V(\mathcal{K}')$, so $W_1'$ is an output of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3.

Let $a$ be the image of $x$ in $A_1$. Then $\alpha(a) = u \notin F_1$, so $a \in A_1 \setminus \alpha^{-1}(F_1)$. Suppose that $W_1' \to A_1$ is an isomorphism over an open neighbourhood $O_a$ of $a$. Write $\beta_1 \colon W_1 \to A_1$ and $b \colon W_1' \to W_1$. The inverse of $\beta_1 b$ over $O_a$, composed with $b$, is a section of $\beta_1$ over $O_a$. Since $\beta_1$ is separated, this section is a closed immersion of $O_a$ into $\beta_1^{-1}(O_a)$. It is dominant, and $\beta_1^{-1}(O_a)$ is integral, so the section is a surjective closed immersion onto a reduced scheme, and it is an isomorphism. So $\beta_1$ is an isomorphism over $O_a$, and then $b$ is an isomorphism over $\beta_1^{-1}(O_a)$, which contains $x$. But $\mathcal{O}_{W_1, x}$ is a regular local ring of dimension at least 2, and the fibre of $b$ over $x$ is a projective space of positive dimension. This is a contradiction. $\square$

**Example 12.54.11 (an instance of Proposition 12.54.10, part 4).** Let $X = \mathbb{A}^4_k$, let $s$ be the origin, let $I$ be the ideal of $s$, and let $Y = \mathrm{Bl}_s X_s$. Then $(X, I, s, Y)$ is an input. It is good, since $Y$ is regular and $I \mathcal{O}_Y = \mathcal{O}(-E)$ is invertible, with exceptional divisor $E \cong \mathbb{P}^3_k = Y_s$. So it needs no repair, and we use it only as a place where Construction 12.50.6 can be run. Let $\ell_1$ and $\ell_2$ be two distinct lines in $E$, and put $M_0 = \mathrm{Bl}_{\ell_1} Y$ and $M_1 = \mathrm{Bl}_{\ell_2} Y$. They are inputs over $Y$ in blowup form, with $V(K_0) = \ell_1$ and $V(K_1) = \ell_2$ in $Y_s$. They are regular, as blowups of a regular scheme along regular closed subschemes, and $I$ is invertible on them. So $U_0 = M_0$ and $U_1 = M_1$.

1. Every choice $V_2$ in Step 2 in the wide sense is good. So $A_1 = V_2$ is good, $F_1 = \emptyset$, and the hypothesis of Definition 12.54.9 holds.
2. For every such choice, $V(\mathcal{K}')$ contains the preimage in $M_1$ of $\ell_1 \setminus \ell_2$, a curve. So $V(\mathcal{K}') \not\subseteq F_1$, and Proposition 12.54.10, part 4, applies: some output of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3 does not witness $\mathrm{AG}(V_2)$.
3. For every such choice, $\mathrm{AG}(V_2)$ holds, witnessed by $W_1 = V_2$.
4. If $\ell_1 \cap \ell_2 = \emptyset$, the join $\mathrm{Bl}_{K_0 K_1} Y$ is a choice in the wide sense. If $\ell_1$ and $\ell_2$ meet in one point, as in the research note, a choice exists as soon as $\mathrm{SP}^{\rm w}$ holds at the SP-datum of Step 2. Parts 1 to 3 hold for every choice in both cases.

So the example refutes only the claim that every output of $\mathrm{SP}^{\rm w}$ agrees. It says nothing against AG, which is an existence statement.

Lean: none.

Status: proved here, given Proposition 12.54.10 and Remark 12.50.4.

*Proof.* 1. Since $U_0 = M_0$, the choice is good over all of $M_0$, so $V_2 = \pi^{-1}(U_0)$ is good. Since $U_1 = M_1$, $A_1 = V_2$, and the bad image is empty.

2. The morphism $M_1 \to Y$ is an isomorphism over $Y \setminus \ell_2$. Let $u$ be a point of $M_1$ over a point $y \in \ell_1 \setminus \ell_2$. Over $Y \setminus \ell_2$ the morphism $\alpha \colon V_2 \to M_1$ is identified with $V_2 \to Y$, which factors as $V_2 \to M_0 \to Y$. The morphism $\pi \colon V_2 \to M_0$ is proper and birational, so it is surjective. The fibre of $M_0 \to Y$ over $y$ is a projective plane over $\kappa(y)$, because $\ell_1$ is a regular closed subscheme of codimension 3. So the fibre of $\alpha$ over $u$ maps onto a projective plane, and $\alpha$ is not an isomorphism over any neighbourhood of $u$. By Lemma 12.50.1, part 4, $V_2 = \mathrm{Bl}_{\mathcal{K}} M_1$. If $\mathcal{K}$ were invertible at $u$, this blowup would be an isomorphism over a neighbourhood of $u$. So $\mathcal{K}$ is not invertible at $u$. On the regular scheme $U_1 = M_1$ the non-invertible locus of $\mathcal{K}$ is $V(\mathcal{K}')$, so $u \in V(\mathcal{K}')$.

3. The scheme $A_1 = V_2$ is regular and integral, $\mathcal{K} \mathcal{O}_{V_2}$ is invertible, and $V_2 \to U_1$ is projective, birational, and an isomorphism over $U_1 \setminus V(\mathcal{K}')$, where $\mathcal{K}$ is invertible. By Remark 12.50.4, part 1, $V_2 \cong \mathrm{Bl}_H U_1$ with $V(H) \subseteq V(\mathcal{K}')$. So $W_1 = V_2$ is an output of $\mathrm{SP}^{\rm w}$ for the SP-datum of Step 3, and $W_1 \to A_1$ is the identity.

4. If $\ell_1 \cap \ell_2 = \emptyset$, then near every point of $Y$ one of $K_0$ and $K_1$ is the unit ideal. So $\mathrm{Bl}_{K_0 K_1} Y$ is locally $\mathrm{Bl}_{\ell_1} Y$ or $\mathrm{Bl}_{\ell_2} Y$. It is regular with $I$ invertible, it is in blowup form, and it dominates $M_0$ and $M_1$ by Lemma 12.50.1, part 3. So it is a choice in the wide sense. In general, Step 2 of Construction 12.50.6 produces a choice from an output of $\mathrm{SP}^{\rm w}$ at its SP-datum. The proofs of parts 1 to 3 use only that $V_2$ is a choice in the wide sense. $\square$

**Theorem 12.54.12 (what Remark 12.50.10 is equivalent to).** Let $k$ be a field, and let $K/k$ be a function field of transcendence degree 4.

1. Let $Y$ be an input over $k$. If $\mathrm{SP}^{\rm w}(Y)$ holds, $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ holds for every closed point $\nu$ of $\mathcal{V}_s$, and $\mathrm{AG}(Y)$ holds, then $Y$ has a repair in blowup form.
2. $\mathrm{RelPrinc}^{\rm bl}(K)$ holds if and only if $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$ hold.
3. So the implication "$\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give $\mathrm{RelPrinc}^{\rm bl}(K)$" is equivalent to the implication "$\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give $\mathrm{AG}(K)$".

Remark 12.50.10 is about plain $\mathrm{LU}^{\rm rel}$ over all of $k$. Part 3 restates it over one function field, with $\mathrm{PS}^{\rm bl}(K)$ in place of plain local uniformization. Under $\mathrm{SP}^{\rm w}$ the plain form and the blowup form of $\mathrm{LU}^{\rm rel}$ are equivalent (Proposition 12.50.11, part 1), so the restatement agrees with the remark.

Lean: none.

Status: parts 1 to 3 are proved here, given Theorem 12.54.5, Corollary 12.54.6, Proposition 12.54.10, Lemma 12.54.4, Theorems 12.50.5, 12.50.8, 12.50.14 and 12.50.17, and Lemma 12.46.3. The implication in part 3 is open. Its conclusion follows from $\mathrm{RelPrinc}^{\rm bl}(K)$, so it cannot be refuted without refuting $\mathrm{RelPrinc}^{\rm bl}(K)$.

*Proof.* 1. Let $M_0, M_1$ be inputs over $Y$ in blowup form. $\mathrm{AG}(Y)$ gives a choice $V_2$ in the wide sense, whose bad image is a finite set of closed points of $M_1$, and an output $W_1$ that witnesses $\mathrm{AG}(V_2)$. By Proposition 12.54.10, part 1, Construction 12.50.6 with these choices satisfies (A$^{\rm w}$)$^{\rm rel}$. Steps 3 to 6 use only that $V_2$ is a choice in the wide sense (the paragraph after Construction 12.50.6), so Theorem 12.50.8 with $\mathrm{SP}^{\rm w}(Y)$ gives $\mathrm{Fund}^{\rm rel}(M_0, M_1)$. Theorem 12.50.5, part 1, gives the repair. This part needs neither Theorem 12.54.5 nor Corollary 12.54.6, because $\mathrm{AG}(Y)$ supplies the model $V_2$.

2. Assume $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$, and let $Y$ be an input with function field $K$. Every input over $Y$ has function field $K$, so $\mathrm{SP}^{\rm w}(Y)$ holds. Let $\nu$ be a closed point of $\mathcal{V}_s$. By Lemma 12.54.4, $\nu$ is a closed valuation of $K/k$ and $(X, s)$ is a regular closed center of $\nu$, so $\mathrm{PS}^{\rm bl}(K)$ gives $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$. Part 1 gives a repair in blowup form.

Conversely, assume $\mathrm{RelPrinc}^{\rm bl}(K)$. Then $\mathrm{RelPrinc}(K)$ holds, because a blowup along a coherent ideal is projective.
- $\mathrm{SP}^{\rm w}(K)$: the proof of Theorem 12.50.14, part 1, applies Theorem 12.32.22 to a base $(U^\circ, L^\circ)$ with function field $K$, and Theorem 12.32.22 calls $\mathrm{RelPrinc}$ only at inputs with the function field of its base (the table in the proof of Lemma 12.46.3).
- $\mathrm{PS}^{\rm bl}(K)$: let $v$ be a closed valuation of $K/k$, $(X', s')$ a regular closed center of $v$, and $Y'$ an input with this base. It has function field $K$, so it has a repair in blowup form, and Theorem 12.50.5, part 2, gives $\mathrm{LU}^{\rm rel}_{\rm bl}(v, Y')$.
- $\mathrm{AG}(K)$: let $Y$ be an input with function field $K$, and $M_0, M_1$ inputs over $Y$ in blowup form. Step 2 of Construction 12.50.6, with $\mathrm{SP}^{\rm w}(K)$, gives a choice $V_2$. Theorem 12.54.5 and Corollary 12.54.6 give a choice $V_2^{\rm bl}$ in the wide sense whose bad image is a finite set of closed points of $M_1$. Its inputs $E_t$ have function field $K$, so they have repairs in blowup form, and Proposition 12.54.10, part 2, gives $\mathrm{AG}(V_2^{\rm bl})$.

3. This follows from part 2. $\square$

So node N3a, in its $\mathrm{SP}^{\rm w}$ form, is reduced to the agreement condition, and it stays open. Proposition 12.54.10, part 4, shows that $\mathrm{SP}^{\rm w}$ alone cannot supply AG, since AG needs a particular output. We do not decide whether the strong form of strong principalization over the closed fibre (Remark 12.50.4, part 3) supplies AG. We see no reason why it would: its compatibility clause controls the outputs on open subsets, while AG asks that one output agrees with $A_1$ over the good part of $A_1$ above $V(\mathcal{K}') \setminus F_1$, which is a property of the output itself.

**Proposition 12.54.13 (the agreement condition from the $E$-branches).** Let $k$ be a field and $K/k$ a function field of transcendence degree 4, and assume $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$. Let $\mathcal{C}$ be the class of inputs over $k$ with function field $K$, and $\mathcal{C}_0$ its subclass of good inputs. Let $\sigma^E$ be a strategy, in the sense of Proposition 12.50.24, that sends each $\mathbf{Y} \in \mathcal{C} \setminus \mathcal{C}_0$ to the following reduction, with all choices fixed. Run the proof of Theorem 12.50.5, part 1, with $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ from $\mathrm{PS}^{\rm bl}(K)$ and Lemma 12.54.4. At each of the $r - 1$ pairs run Theorem 12.50.8. Answer every call of $\mathrm{SP}^{\rm w}$ by the hypothesis $\mathrm{SP}^{\rm w}(K)$, choose $V_2$ by Step 2, Theorem 12.54.5 and Corollary 12.54.6, and choose $W_1$ by Theorem 12.50.17. The descendants are the inputs $E_t$ of all the pairs. Let $\mathrm{N3c}^E(K)$ be the statement that every tree $T_{\sigma^E}(\mathbf{Y})$ is finite.

1. The reduction of $\sigma^E$ is bl-sound, and its descendants are finitely many members of $\mathcal{C}$.
2. Every node of $T_{\sigma^E}(\mathbf{Y})$ below the root is a *blowup input* $(X', J, t, \mathrm{Bl}_J X' \times_{X'} \operatorname{Spec} \mathcal{O}_{X', t})$. Here $X' = U_1^\circ$ is an integral regular quasi-projective 4-fold over $k$, $J = \mathcal{K}^\circ$ is a nonzero coherent ideal, and $t$ is a closed point of $V(J')$ that is a good point of an input $M_1$ over the parent. Its base ring strictly dominates the base ring of the parent.
3. $\mathrm{N3c}^E(K)$ implies $\mathrm{RelPrinc}^{\rm bl}(K)$ and $\mathrm{AG}(K)$.
4. Let $\sigma$ be a strategy whose reductions are the reductions (R3) of Theorem 12.50.19 and which *extends* $\sigma^E$: at every node it makes the same choices of outputs of $\mathrm{SP}^{\rm w}$, of $V_2$ and of $W_1$ as $\sigma^E$, so that its descendants are those of $\sigma^E$ together with the inputs $D_t$ of its calls of $\mathrm{SP}^{\rm w}$. If every tree $T_\sigma(\mathbf{Y})$ is finite, then $\mathrm{N3c}^E(K)$ holds for $\sigma^E$. No locality axiom (A3) is used.

Lean: none.

Status: proved here, given Theorem 12.50.23, part 1, Proposition 12.50.24, Theorems 12.50.17 and 12.50.19, Theorem 12.54.12 and Lemma 12.54.4.

*Proof.* 1. If every $E_t$ has a repair in blowup form, Theorem 12.50.17 gives (A$^{\rm w}$)$^{\rm rel}$ at each pair, Theorem 12.50.8 gives $\mathrm{Fund}^{\rm rel}$, and Theorem 12.50.5, part 1, gives a repair in blowup form. Each pair has finitely many $E_t$, by Corollary 12.54.6, and there are finitely many pairs. The base $U_1^\circ$ of $E_t$ has function field $K$.

2. This is the definition of $E_t$ in Theorem 12.50.17, with $t \in F_1 \subseteq V(\mathcal{K}') \cap U_1$, and the last claim of that theorem.

3. Every tree is finite. Proposition 12.50.24, (2) implies (1), gives an invariant $\iota$, the height of the tree, with (A1), (A2) and strict descent, and $\Lambda_0 = \{\bot, 0\}$. A good input is its own repair in blowup form, with $K_M = \mathcal{O}_Y$. The induction of the proof of Theorem 12.50.23, part 1, with $\tau = \mathrm{bl}$ and the bl-sound reductions of part 1, gives $\mathrm{RelPrinc}^{\rm bl}(K)$. Theorem 12.54.12, part 2, gives $\mathrm{AG}(K)$.

4. With the same choices, the children of a node in $T_{\sigma^E}(\mathbf{Y})$ are among its children in $T_\sigma(\mathbf{Y})$. So $T_{\sigma^E}(\mathbf{Y})$ is a subtree of $T_\sigma(\mathbf{Y})$ with the same root, and it is finite. Proposition 12.50.24 does not involve (A3). $\square$

The proviso in part 4 matters. Node N3c asks for some strategy with finite trees. In the full regress the outputs of $\mathrm{SP}^{\rm w}$ come from Theorem 12.50.13 through repairs at the $D_t$, while $\sigma^E$ takes them from the hypothesis. Different outputs give different models $V_2$, different sets $F_1$ and different inputs $E_t$. So N3c implies $\mathrm{N3c}^E$ only for a strategy that makes the same choices as $\sigma^E$. $\mathrm{N3c}^E$ is useful only together with $\mathrm{SP}^{\rm w}(K)$, which is itself open and is the $D$-part of the same regress. So $\mathrm{N3c}^E$ is a first test case for a candidate invariant, and it does not replace N3c.

### The chain from N2 and N3c to Target T8

**Theorem 12.54.14 (the chain from N2 and N3c to T8).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4. Let $\mathcal{C}$ be the class of inputs over $k$ with function field $K$, and $\mathcal{C}_0$ its subclass of good inputs. Assume these two statements.

- $\mathrm{N2}^{\rm bl}(K)$: $\mathrm{PS}^{\rm bl}(K)$, that is, $\mathrm{PS}(v)$ in blowup form for every closed valuation $v$ of $K/k$.
- $\mathrm{N3c}(K)$: there is a strategy $\sigma$, in the sense of Proposition 12.50.24 with $\tau = \mathrm{bl}$, that sends each member of $\mathcal{C} \setminus \mathcal{C}_0$ to a reduction (R3) of Theorem 12.50.19 with fixed choices, such that every tree $T_\sigma(\mathbf{Y})$ is finite.

Then $\mathrm{RelPrinc}^{\rm bl}(K)$, $\mathrm{RelPrinc}(K)$, $\mathrm{K1}(K)$, $\mathrm{K2}(K)$ and $\mathrm{Fund}_4(K)$ hold, and every variety $X$ of dimension 4 over $k$ with function field $K$ and with $\mathrm{H}_k(X)$ has a regular modification $X' \to X$ that is projective. If $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}(K)$ hold for every function field $K/k$ of transcendence degree 4, then $\mathrm{T8}(k)$ holds.

Lean: none.

Status: proved here, given the results cited in the table below, with $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}(K)$ as hypotheses. Arrows 2 and 6 rest on Theorem 12.35.1, so on clause 2 of [CP19, Theorem 1.1], which [CP19] proves only by a sketch.

*Proof.* The arrows are these.

| # | Arrow | Reference | Status |
|---|---|---|---|
| 1 | $\mathrm{N2}^{\rm bl}(K)$ gives $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ for every input $Y$ in $\mathcal{C}$ and every closed point $\nu$ of its $\mathcal{V}_s$ | Lemma 12.54.4; Definition 12.46.1, part 5, and the paragraph after it | proved here |
| 2 | at every member of $\mathcal{C} \setminus \mathcal{C}_0$, (R3) is a bl-sound reduction with finitely many descendants, all in $\mathcal{C}$ | Theorem 12.50.19 with Theorem 12.54.5 and Corollary 12.54.6, and Theorems 12.50.5, 12.50.8, 12.50.13 and 12.50.17; the hypothesis of (R3) is arrow 1 | proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results; it rests on Theorem 12.35.1 (Remark 12.54.8) |
| 3 | $\mathrm{N3c}(K)$ with arrows 1 and 2 gives $\mathrm{RelPrinc}^{\rm bl}(K)$ | Proposition 12.50.24, (2) implies (1); Theorem 12.50.23, part 1, with $\tau = \mathrm{bl}$; (A4) holds because a good input is its own repair in blowup form; Remark 12.50.20 | proved here |
| 4 | $\mathrm{RelPrinc}^{\rm bl}(K)$ gives $\mathrm{RelPrinc}(K)$ | a blowup along a coherent ideal is projective; the proof of Theorem 12.50.14, part 2 | proved here |
| 5 | $\mathrm{RelPrinc}(K)$ gives $\mathrm{K1}(K)$ | Theorem 12.32.22, restricted to $K$ by Lemma 12.46.3 | proved, given cited results |
| 6 | $\mathrm{RelPrinc}(K)$ gives $\mathrm{K2}(K)$ | Corollary 12.36.17, restricted to $K$ by Lemma 12.46.3 | proved, given cited results; it rests on Theorem 12.35.1 |
| 7 | $\mathrm{K1}(K)$ and $\mathrm{K2}(K)$ give $\mathrm{Fund}_4(K)$ | Theorem 12.13.17; Lemma 12.46.3 | proved, given cited results |
| 8 | $\mathrm{Fund}_4(K)$ gives a projective regular modification of every $X$ of dimension 4 over $k$ with $k(X) = K$ and $\mathrm{H}_k(X)$ | Theorem 12.13.16; Lemma 12.46.3, last sentence | proved, given cited results |
| 9 | $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}(K)$ for every $K$ give $\mathrm{T8}(k)$ | arrows 1 to 8 for each $K$; Conjecture 12.1.1 is a statement about each $X$, and each $X$ has one function field | proved here |

On arrow 1: a closed point $\nu$ of $\mathcal{V}_s$ is a closed valuation of $K/k$ with regular closed center $(X, s)$ (Lemma 12.54.4), and the input $(X, I, s, f)$ has this base. So $\mathrm{PS}(\nu)$ in blowup form gives $\mathrm{LU}^{\rm rel}(\nu, Y)$ in blowup form, which is $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ (Definition 12.50.3, part 4).

On arrow 2: the reduction (R3) at an input needs $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of its $\mathcal{V}_s$, which arrow 1 supplies, and the model of Corollary 12.54.6, which Theorem 12.54.5 supplies. Its descendants $D_t$ and $E_t$ have bases with function field $K$, so they lie in $\mathcal{C}$. The inputs $D_t$ of the call of Proposition 12.50.11 in Corollary 12.54.6 are those of Theorem 12.50.19, item 1.

On arrow 3: by Proposition 12.50.24, the finiteness of the trees gives an invariant $\iota$ with (A1) and (A2), strict descent along the strategy, and $\Lambda_0 = \{\bot, 0\}$. With $\mathcal{C}_0$ the good inputs, (A4) holds. (A5) holds by the reductions (R3) of the strategy, which are bl-sound by arrow 2. Theorem 12.50.23, part 1, gives a repair in blowup form of every member of $\mathcal{C}$. $\square$

There are three variants.

- *Plain N2.* If $\mathrm{PS}(v)$ is assumed only in its plain form, each $\mathrm{LU}^{\rm rel}(\nu, Y)$ is converted to $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ by Proposition 12.50.11, part 1. Each conversion uses $\mathrm{SP}^{\rm w}$ at one SP-datum. As in Theorem 12.50.23, part 3, the inputs $D_t$ of Theorem 12.50.13 for these data are added to the descendants, and $\mathrm{N3c}(K)$ must be asked for the enlarged trees. The conclusion is the same.
- *The statement $(\mathrm{PATCH})(K)$.* $\mathrm{N3c}(K)$ for the trees of the plain variant implies $(\mathrm{PATCH})(K)$ of Definition 12.46.1, part 9. Together with $\mathrm{H}(K)$, $(\mathrm{PT1})(K)$ and $(\mathrm{PW2})(K)$, Theorem 12.46.11 then gives $\mathrm{RelPrinc}(K)$ and the rest.
- *With $\mathrm{SP}^{\rm w}$ assumed.* $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{N3c}^E(K)$ give $\mathrm{RelPrinc}^{\rm bl}(K)$ (Proposition 12.54.13). Here $\mathrm{N3c}^E(K)$ is weaker than $\mathrm{N3c}(K)$ for strategies with the same choices, but $\mathrm{SP}^{\rm w}(K)$ is itself open, and by Theorem 12.50.13 it is the $D$-part of the regress.

After this section, the open inputs of the chain are node N2, through its open leaves N2b, N2d and N2e, and node N3c, in its tree form without (A3). Two background items go with this list. First, clause 2 of [CP19, Theorem 1.1] is proved in [CP19] only by a sketch, and the chain uses it at arrows 2 and 6 through Theorem 12.35.1. Second, node N3b is closed only in its $\mathrm{SP}^{\rm w}$ form (Remark 12.54.8). Conjecture 12.50.18 is no longer on the list. The conversion of step 6 and the agreement condition are absorbed into the trees.

Section 12.56 shows that the two hypotheses of Theorem 12.54.14 are not independent. $\mathrm{N3c}(K)$ alone gives $\mathrm{RelPrinc}^{\rm bl}(K)$ by direct induction on the finite trees, and then Theorem 12.54.12 gives $\mathrm{N2}^{\rm bl}(K)$. So the hypothesis $\mathrm{N2}^{\rm bl}(K)$ is redundant, and $\mathrm{N3c}(K)$ is equivalent to $\mathrm{RelPrinc}^{\rm bl}(K)$ (Theorem 12.56.7). Arrow 3 and Proposition 12.54.13, part 3, use the height of the proof of Proposition 12.50.24, which needs the correction of Remark 12.56.8; with it, both hold as stated. Section 12.56 restates the proof tree with $\mathrm{RelPrinc}^{\rm bl}(K)$ as its core (Remark 12.56.17).

### What remains

**Problem 12.54.15 (the agreement condition, the $E$-branches and the risk in [CP19]).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4.

1. *The agreement condition.* Prove that $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give $\mathrm{AG}(K)$. By Proposition 12.54.10 it is enough, for each pair $M_0, M_1$ over each input with function field $K$, to give repairs in blowup form at the finitely many inputs $E_t$ of Theorem 12.50.17 for the choice $V_2^{\rm bl}$ of Corollary 12.54.6. These are blowup inputs whose base point is a good point of $M_1$. By Theorem 12.54.12 this is equivalent to the open statement of Remark 12.50.10.
2. *The first test case for N3c.* Prove $\mathrm{N3c}^E(K)$ for some strategy $\sigma^E$ of Proposition 12.54.13. If the witnesses, the outputs of $\mathrm{SP}^{\rm w}$, $V_2$ and $W_1$ may be chosen freely, then under $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ this statement is equivalent to $\mathrm{RelPrinc}^{\rm bl}(K)$ (Proposition 12.56.9). So ask for it with the choices of a named supply, as in $\mathrm{N3c}^{\rm fix}(K, S)$, or of a canonical rule, as in $\mathrm{N3c}^{\rm can}(K)$ (Definition 12.56.11). A smaller first step is a single example in which the $E$-tree of a non-good input has height at least 2 and is shown to be finite. The base rings strictly increase along every branch (Proposition 12.54.13, part 2), and this is the only general fact known about the branches. For a free supply the smaller step is trivial, and an explicit toric supply has an infinite call tree (Remark 12.58.22 and Theorem 12.58.13).
3. *The risk in [CP19].* Check clause 2 of [CP19, Theorem 1.1], which [CP19] proves only by a sketch in Proposition 4.6, Step 4, or prove Theorem 12.54.5 without it. For the second route, Step R4 needs a projective regular modification of $(P_1)_{S_2}$ that is an isomorphism over $(P_1)_{S_2} \times_P G'$. A proof from clause 1 of [CP19, Theorem 1.1] and [CP19, Proposition 4.4] alone would remove the risk from node N3b, but not from arrow 6 of Theorem 12.54.14.

Lean: none.

Status: open.

### Exercises

1. Show that a prime $\mathfrak{p}$ of height 3 of $A$ is a closed point of the punctured spectrum $X_s^*$ and is not a closed point of $\operatorname{Spec} A$. Conclude that $\operatorname{Spec} A$ is not a Jacobson scheme. Hint: $A / \mathfrak{p}$ is a local domain of dimension 1, so $V(\mathfrak{p}) = \{\mathfrak{p}, \mathfrak{m}_A\}$.
2. In the setting of Lemma 12.54.3, show that a point $x \in P_s$ is a closed point of $P$ if and only if $\dim \mathcal{O}_{P, x} = 4$. Hint: $x$ is closed in $P$ if and only if it is closed in $P_s$, and in the finite type $\kappa(s)$-scheme $P_s$ this holds if and only if $\kappa(x)$ is finite over $\kappa(s)$.
3. Show that the set $U^+$ in the paragraph after Corollary 12.54.6 is open, and that $\mathrm{SP}^{\rm w}$ at the smaller SP-datum $(V_2^+, U^+, \mathfrak{K} \mathcal{O}_{U^+})$ still gives a choice with bad image in $F^+$. Hint: $(\alpha h)^{-1}(F^+)$ is closed, because $F^+$ is a finite set of closed points of $M_1$; a point of $\mathrm{Good}(V_2^+)$ over $U_1 \setminus F^+$ lies in $U^+$.
4. In Example 12.54.11 with $\ell_1 \cap \ell_2 = \emptyset$ and $V_2 = \mathrm{Bl}_{K_0 K_1} Y$, show that $V(\mathcal{K}')$ is the preimage of $\ell_1$ in $M_1$. Hint: over a neighbourhood of $\ell_1$ in $Y$ that misses $\ell_2$, $M_1 = Y$ and $V_2 = \mathrm{Bl}_{\ell_1} Y$; over a neighbourhood of $\ell_2$ that misses $\ell_1$, $V_2 = M_1$.
5. Let $R$ be a regular local ring of dimension $d \ge 2$ with maximal ideal $\mathfrak{m}$. Show that $\mathrm{Bl}_{\mathfrak{m}} \operatorname{Spec} R \to \operatorname{Spec} R$ is not an isomorphism. Hint: the fibre over the closed point is $\operatorname{Proj}$ of $\bigoplus_n \mathfrak{m}^n / \mathfrak{m}^{n+1}$, a polynomial ring in $d$ variables over $R / \mathfrak{m}$, so it is $\mathbb{P}^{d-1}$.
6. Show that in the proof of Theorem 12.54.12, part 1, the condition that $F_1$ consists of closed points of $M_1$, and not only of points closed in $U_1$, is used. Hint: Proposition 12.54.10, part 1, needs $\alpha^{-1}(F_1)$ to be closed in $V_2$, so that $\tilde U_2$ is open and $V_2 \setminus A_1$ is the right closed set.

### What this section does not prove

- It does not prove $\mathrm{AG}(K)$, and it does not prove that $\mathrm{SP}^{\rm w}$ and local uniformization give $\mathrm{RelPrinc}$. Remark 12.50.10 stays open, in the equivalent form of Theorem 12.54.12, part 3.
- It does not prove $\mathrm{SP}^{\rm w}(K)$, $\mathrm{N3c}(K)$ or $\mathrm{N3c}^E(K)$, and it gives no invariant with (A3).
- It does not prove node N2 or any of its open leaves.
- It does not remove the dependence of Theorem 12.54.5 on Theorem 12.35.1, so on clause 2 of [CP19, Theorem 1.1].
- It does not give the blowup form of $V_2^+$ without a call of $\mathrm{SP}^{\rm w}$.
- It does not decide whether the strong form of strong principalization over the closed fibre supplies AG, and it does not prove node N3b in that strong form.
- Nothing in this section is in Lean.

### Status

- Lemma 12.54.1: proved here, given [EGA2, Corollaire 4.5.4], [EGA4, 1.8.4], [Har, Chapter II, Exercise 5.15], [Mat, Theorem 20.3] and [Stacks, Tag 0805].
- Lemma 12.54.2: proved here, given [AM69, Propositions 5.7 and 7.9].
- Lemma 12.54.3: proved here, given [Stacks, Tag 02JU] and [Har, Chapter II, Exercise 3.20].
- Lemma 12.54.4: proved here, given [AM69, Theorem 5.21 and Proposition 7.9].
- Theorem 12.54.5: proved here, given Theorem 12.5.7, Theorem 12.35.1 (so [CP19, Theorem 1.1] with its sketched clause 2, [CP19, Proposition 4.4] and [CJS20, Theorem 0.1]), Lemmas 12.54.1 to 12.54.3, [EGA4, Scholie 7.8.3], [Mat, Theorem 23.8], [AM69, Proposition 5.12] and [Stacks, Tags 0BCL and 0C4P]. It proves Conjecture 12.50.18.
- Corollary 12.54.6: proved here, given Proposition 12.50.11, Theorem 12.35.2 and Theorem 12.50.13. The paragraph after it is a heuristic, with no claim.
- Remark 12.54.7: a comparison of proofs. Its claims are those of Theorem 12.54.5.
- Remark 12.54.8: proved here, given Theorem 12.54.5, Corollary 12.54.6 and Theorem 12.50.19. Theorem 12.50.19 is a proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results. It keeps $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis (node N2), and it depends on Theorem 12.35.1.
- Definition 12.54.9: definition.
- Proposition 12.54.10: parts 1 and 4 are proved here; part 2 is proved here, given Theorem 12.50.17; part 3 is proved here, given Proposition 12.50.11 for its second claim. Part 4 shows that the strengthening of AG to every output of $\mathrm{SP}^{\rm w}$ is false.
- Example 12.54.11: proved here, given Proposition 12.54.10 and Remark 12.50.4.
- Theorem 12.54.12: parts 1 to 3 are proved here, given the results listed in its status line. The implication in part 3, which is Remark 12.50.10, is open.
- Proposition 12.54.13: proved here, given Theorem 12.50.23, Proposition 12.50.24, Theorems 12.50.17 and 12.50.19, Theorem 12.54.12 and Lemma 12.54.4. $\mathrm{N3c}^E(K)$ is open.
- Theorem 12.54.14: proved here, given the results in its table, with $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}(K)$ as hypotheses, which are open. Arrows 2 and 6 rest on the sketched clause 2 of [CP19, Theorem 1.1].
- Problem 12.54.15: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The note said that Theorem 12.50.19 no longer has conditions. It keeps $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis, and it now rests on Theorem 12.35.1, so its status is a proved reduction given cited results (Remark 12.54.8). (2) Node N3b is closed only in its $\mathrm{SP}^{\rm w}$ form, and the strong-form wording of the proof tree should become the $\mathrm{SP}^{\rm w}$ form. (3) In Step R4 the integrality of $\tilde Q$ comes from the integral clause of Theorem 12.35.1, and Corollary 12.35.8, which gives only regularity, is not used. (4) The citation [EGA2, Corollaire 4.5.4] was checked in its exact form, and [EGA2, 4.5.10 (i)] is cited for the step from very ample over an affine base to ample. (5) In Example 12.54.11, $F_1 = \emptyset$, $\mathrm{AG}(V_2)$ holds with $W_1 = V_2$, and the curve in $V(\mathcal{K}')$ is found for every choice in the wide sense; the hypothesis of Proposition 12.54.10, part 4, is weakened to $V(\mathcal{K}') \not\subseteq F_1$. (6) Theorem 12.54.12 says that it restates Remark 12.50.10 per function field with $\mathrm{PS}^{\rm bl}$, and that part 1 does not need Theorem 12.54.5. (7) Proposition 12.54.13 carries the proviso that the strategy for N3c makes the same choices as $\sigma^E$. (8) The open list after Theorem 12.54.14 names the sketched clause of [CP19] and the form in which N3b is closed.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Theorem 12.54.5 is the proof of Theorem 12.36.14, Propositions 12.36.12 and 12.36.13, carried over to a base of dimension 4. The two changes are Lemma 12.54.1, which makes Lemma B independent of a base field, and Lemma 12.54.2, which replaces the Jacobson property of varieties by that of the closed fibre. The agreement condition is the relative form of the condition (RB$_A^{\rm w}$) of Definition 12.26.5, in the form of Theorem 12.36.5 with a finite bad set. The induction scheme used in Proposition 12.54.13 and Theorem 12.54.14 is that of Section 12.50.

- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II, Publ. Math. IHÉS 8 (1961). Used: Corollaire 4.5.4 (a finite set in a scheme with an ample sheaf lies in an affine open set) in Lemma 12.54.1, the convention 4.5.3 on ample sheaves, and 4.5.10 (i) (very ample over an affine base implies ample) for every scheme of Theorem 12.54.5.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: 1.8.4 (the theorem of Chevalley) in Lemma 12.54.1, and Scholie 7.8.3 (excellent rings are universally catenary, have open regular loci and finite normalizations) in the Conventions and in Theorem 12.54.5.
- [Stacks] The Stacks Project Authors, The Stacks Project. Used: Tag 0805 (blowup and flat base change) in Lemma 12.54.1 and Remark 12.54.7, Tag 02JU (the dimension formula) in Lemma 12.54.3, Tag 0BCL (proper with a relatively ample sheaf is projective) and Tag 0C4P (composites of projective morphisms) in Theorem 12.54.5, and Tag 081T through Theorem 12.35.2 in Corollary 12.54.6.
- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Proposition 7.9 (the lemma of Zariski) and Proposition 5.7 in Lemma 12.54.2, Proposition 5.12 (integral closure commutes with localization) in Theorem 12.54.5, and Theorem 5.21 (extension of valuation rings) in Lemma 12.54.4.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Exercise 3.20 (dimension of an integral scheme of finite type over a field) in the Conventions and Lemma 12.54.3, Exercise 4.9 (composites of projective morphisms) in Theorem 12.54.5, and Exercise 5.15 (extension of coherent sheaves) in Lemma 12.54.1.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Theorem 20.3 (regular local rings are factorial) in Lemma 12.54.1, and Theorem 23.8 (the criterion of Serre for normality) in Step R1 of Theorem 12.54.5.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: through Theorem 12.35.1 in Step R4 of Theorem 12.54.5. Clause 2 of Theorem 1.1 is proved there only by a sketch, in Proposition 4.6, Step 4.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer, 2020. Used: Theorem 0.1, through Theorem 12.35.1.
