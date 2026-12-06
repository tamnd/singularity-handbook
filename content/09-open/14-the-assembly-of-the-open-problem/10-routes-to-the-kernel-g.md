---
title: "Routes to the kernel G"
nodes: [SG0000001H]
sources: [KK05, KK09, KK26, Cut20, CP08, CP19, Tem13, Tem17, dJ96, ILO14, RG71, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Routes to the kernel G

The step $\mathrm{G}(p) = \mathrm{G}_4(p)$ of Definition 14.5.2 asks to move local uniformization in transcendence degree 4 from algebraically closed fields to all fields of characteristic $p$. It is Conjecture 13.11.7, and it is open for each prime $p$ (Remark 3.43.13, Remark 14.5.17). This section tests six routes to $\mathrm{G}(p)$. For each route we state what it proves, the step where it stops in transcendence degree 4, and the smaller open statement that it leaves. We also prove some partial results. Given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, the step $\mathrm{G}(p)$ is equivalent to two descents: one descent along a single $p$-th root of a constant, and one descent along a Galois extension of a perfect field (Theorem 14.10.3, Corollary 14.10.20). A Galois extension of the constants acts freely, so it makes no quotient singularity, tame or wild (Proposition 14.10.4). The descent along a $p$-th root of a constant is the quotient by a vector field. At a fixed regular model it holds if and only if the model is flat over its ring of constants, and it holds if and only if the vector field, after a scaling, does not vanish at the center (Propositions 14.10.10 and 14.12.5). When the residue field of $\nu$ is separable over $k$, each step of degree $p$ is inert, and this class is stable along the towers of the proof (Lemma 14.10.22). A recent theorem of Knaf and Kuhlmann [KK26] turns local uniformization at rational places into a statement of the model theory of large fields, and so gives a test for $\mathrm{G}(p)$ (Proposition 14.10.23). No result of this section proves $\mathrm{G}(p)$ or one of its layers.

### Setting

We keep the setting of Section 14.5. The prime $p$ is fixed, $k$ is a field of characteristic $p$, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$. We use the algebraic closure $\Omega$ of $F$, the algebraic closure $\bar k$ of $k$ in $\Omega$, the fields $F[k']$ for $k \subseteq k' \subseteq \bar k$, and the uniformizing models of Section 14.5. We write $k^{\mathrm{perf}}$ for the perfect closure of $k$ in $\bar k$. It is the set of the elements $c \in \bar k$ with $c^{p^e} \in k$ for some $e \ge 0$. We use the forms $\mathrm{LU}(p, n)$, $\mathrm{LU}^{\mathrm{perf}}(p, n)$ and $\mathrm{LU}^{\mathrm{ac}}(p, n)$ of Definition 14.5.1.

*The inseparable step.* Let $a \in k$ with $a \notin k^p$, let $\alpha \in \bar k$ with $\alpha^p = a$, and let $k' = k(\alpha)$. The polynomial $X^p - a$ is irreducible over $k$, so $[k' : k] = p$. Put $F' = F[k']$. Then $F' = F(\alpha)$, and $F'^p = F^p(a) \subseteq F$. So $F'/F$ is purely inseparable, and $\nu$ has exactly one extension $\nu'$ to $F'$. If $a \in F^p$, then $\alpha \in F$ and $F' = F$. If $a \notin F^p$, then $X^p - a$ is irreducible over $F$, $[F' : F] = p$, and the map $F \otimes_k k' \to F'$ is an isomorphism, because it is onto and both sides have degree $p$ over $F$.

Assume $a \notin F^p$. Then $F' = F[X]/(X^p - a)$, and the derivative $d/dX$ maps the ideal $(X^p - a)$ into itself, because the derivative of $X^p - a$ is $0$. So there is exactly one derivation $D'$ of $F'$ with $D'(F) = 0$ and $D'(\alpha) = 1$. We call $D'$ the *vector field of the step*. It has four properties.

1. $D'(k') \subseteq k'$. The restriction $D_0$ of $D'$ to $k'$ is the derivation of $k'$ over $k$ with $D_0(\alpha) = 1$.
2. The kernel of $D'$ is $F$. Indeed, for $b = \sum_{j < p} c_j \alpha^j$ with $c_j \in F$ we have $D'(b) = \sum_{1 \le j < p} j c_j \alpha^{j-1}$, and the integers $1, \dots, p - 1$ are units in $F$.
3. $D'^p = 0$. Indeed, $D'^p$ is $F$-linear, and $D'^p(\alpha^j) = j(j-1)\cdots(j-p+1)\alpha^{j-p} = 0$ for $0 \le j < p$, because one factor of the product is $0$.
4. Each derivation $E$ of $F'$ with $E(F) = 0$ is $E = E(\alpha) D'$, because $E$ is $F$-linear and $F' = F[\alpha]$.

### The two descents

**Lemma 14.10.1 (an intermediate field of constants).** Let $k^\infty$ be a field with $k \subseteq k^\infty \subseteq \bar k$, put $F^\infty = F[k^\infty]$, and let $\nu^\infty$ be a valuation of $F^\infty$ that extends $\nu$. Assume that $\nu^\infty$ has local uniformization over $k^\infty$. Let $Z \subseteq \mathcal{O}_\nu$ be finite. Then there is a finite extension $k_2$ of $k$ inside $k^\infty$ with this property: for each finite extension $k_3$ of $k_2$ inside $k^\infty$, there is a uniformizing model over $k_3$ for $Z$ of the valuation $\nu_3 = \nu^\infty|_{F[k_3]}$.

Status: elementary, given [Mat, Theorem 23.7]. For $k^\infty = \bar k$ and $k_3 = k_2$ it is Proposition 14.5.12.

Lean: this statement is not in Lean.

*Proof.* We follow the proofs of Lemma 14.5.11 and Proposition 14.5.12, with $\bar k$ replaced by $k^\infty$. By Lemma 14.5.9, part 5, $F^\infty$ is a function field of transcendence degree $n$ over $k^\infty$, and $k^\infty \subseteq \mathcal{O}_{\nu^\infty}$, because $k^\infty$ is integral over $k$. Choose $f_1, \dots, f_e \in \mathcal{O}_\nu$ that generate $F$ over $k$, and put $Z' = Z \cup \{f_1, \dots, f_e\}$. Let $A^\infty = k^\infty[c_1, \dots, c_m]$ be a uniformizing model over $k^\infty$ for $Z'$ of $\nu^\infty$. As in the proof of Proposition 14.5.12, there is a finite extension $k_1$ of $k$ inside $k^\infty$ with $c_j \in F[k_1]$ for each $j$.

Let $x$ be a transcendence basis of $F/k$. Among the finite extensions $k''$ of $k_1$ inside $k^\infty$, choose $k_2$ such that the integer $[F[k_2] : k_2(x)]$ is minimal. Let $k_3$ be a finite extension of $k_2$ inside $k^\infty$. For each finite extension $k_4$ of $k_3$ inside $k^\infty$, the degree test in the proof of Lemma 14.5.11 gives $[F[k_4] : k_4(x)] \le [F[k_3] : k_3(x)] \le [F[k_2] : k_2(x)]$, and the minimality gives equality. So $F[k_3]$ and $k_4(x)$ are linearly disjoint over $k_3(x)$. Each finite subset of $k^\infty(x)$ lies in some $k_4(x)$, so $F[k_3]$ and $k^\infty(x)$ are linearly disjoint over $k_3(x)$. The rest of the proof of Lemma 14.5.11 applies with $k^\infty$ in place of $\bar k$, because the elements $x$ are algebraically independent over the algebraic extension $k^\infty$ of $k$. So the multiplication map $F[k_3] \otimes_{k_3} k^\infty \to F^\infty$ is injective, with image $F^\infty$.

The proof of Proposition 14.5.12 uses only that $k_2$ contains $k_1$ and has the property of Lemma 14.5.11. So it applies with $k_3$ in place of $k_2$ and $k^\infty$ in place of $\bar k$. The ring $A_3 = k_3[c_1, \dots, c_m, Z']$ is a finitely generated $k_3$-algebra with $\operatorname{Frac} A_3 = F[k_3]$ and $Z \subseteq A_3 \subseteq \mathcal{O}_{\nu_3}$. The map $A_3 \otimes_{k_3} k^\infty \to A^\infty$ is an isomorphism, so the local homomorphism from $A_3$ at its center to $A^\infty$ at its center is flat, and its target is regular. By [Mat, Theorem 23.7 (i)], $A_3$ is regular at its center. $\square$

**Definition 14.10.2 (the two descents).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{D}^{\mathrm{ins}}_n(p)$ is the statement: for each field $k$ of characteristic $p$, each $a \in k \setminus k^p$ with $k' = k(\alpha)$ as in the setting, each function field $F/k$ of transcendence degree $n$, each valuation $\nu$ of $F/k$ with its extension $\nu'$ to $F' = F[k']$, and each finite set $Z \subseteq \mathcal{O}_\nu$: if there is a uniformizing model over $k'$ for $Z$ of $\nu'$, then there is a uniformizing model over $k$ for $Z$ of $\nu$.
2. $\mathrm{D}^{\mathrm{Gal}}_n(p)$ is the same statement for each perfect field $k$ of characteristic $p$ and each finite Galois extension $k_2$ of $k$ inside $\bar k$, in place of $k'$, with $F_2 = F[k_2]$ and an extension $\nu_2$ of $\nu$ to $F_2$ in place of $F'$ and $\nu'$.

Status: definitions. Both statements are special cases of $\mathrm{D}^{\mathrm{c}}_n(p)$ (Definition 14.5.13). Both hold for $n \le 3$, because $\mathrm{LU}(p, n)$ holds for $n \le 3$ (Theorem 13.6.6) and it gives the conclusion of each instance. For $n = 4$ we know no proof of either statement.

Lean: part 1 is `Singularity.General.G7GroundField.DescentInsInDim p n` and part 2 is `Singularity.General.G7GroundField.DescentGalInDim p n`, in `Singularity/General/G7GroundField/Statements.lean` (tamnd/singularity-lean#1276, in Release 0.10.32 of singularity-lean). The statements `Singularity.LocalUniformizationInseparableStep` and `Singularity.LocalUniformizationGaloisStep` of the file `Singularity/Valuation/DegreePTowers.lean` go in the other direction: they move local uniformization up from a field $E$ to an extension $E'$ of degree $p$.

In $\mathrm{D}^{\mathrm{ins}}_n(p)$ only the case $a \notin F^p$ needs a proof. If $a \in F^p$, then $k' \subseteq F$ and $F' = F$, and a uniformizing model over $k'$ is a finitely generated $k$-algebra, because $k'$ is finite over $k$. So it is a uniformizing model over $k$.

**Theorem 14.10.3 (G as two descents).** Let $p$ be a prime and let $n \ge 0$.

1. $\mathrm{LU}^{\mathrm{perf}}(p, n)$ and $\mathrm{D}^{\mathrm{ins}}_n(p)$ imply $\mathrm{LU}(p, n)$. So $\mathrm{D}^{\mathrm{ins}}_n(p)$ implies $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_n(p)$.
2. $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, n)$. So $\mathrm{D}^{\mathrm{Gal}}_n(p)$ implies $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_n(p)$.
3. Assume $\mathrm{LU}^{\mathrm{ac}}(p, n)$. Then $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ both hold.

Status: elementary, given Lemma 14.10.1 and Corollary 14.5.10.

Lean: the easy direction of part 3 is `Singularity.General.G7GroundField.descentInsInDim_and_descentGalInDim_of_groundFieldInDim`, in `Singularity/General/G7GroundField/Implications.lean` (tamnd/singularity-lean#1276, in Release 0.10.32 of singularity-lean). From $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{G}_n(p)$ it gives $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$. Parts 1 and 2 and the other direction of part 3 are not in Lean.

*Proof.* 1. Let $k$, $F/k$, $\nu$ and $Z$ be as in $\mathrm{LU}(p, n)$. Let $\nu^{\mathrm{perf}}$ be the extension of $\nu$ to $F^{\mathrm{perf}} = F[k^{\mathrm{perf}}]$. It is the only extension, because $F^{\mathrm{perf}}/F$ is purely inseparable. By Lemma 14.5.9, part 5, $F^{\mathrm{perf}}$ is a function field of transcendence degree $n$ over the perfect field $k^{\mathrm{perf}}$. So $\mathrm{LU}^{\mathrm{perf}}(p, n)$ gives $\nu^{\mathrm{perf}}$ local uniformization over $k^{\mathrm{perf}}$. Lemma 14.10.1 with $k^\infty = k^{\mathrm{perf}}$ gives a finite extension $k_2$ of $k$ inside $k^{\mathrm{perf}}$ and a uniformizing model over $k_2$ for $Z$ of $\nu_2 = \nu^{\mathrm{perf}}|_{F[k_2]}$.

The extension $k_2/k$ is finite and purely inseparable. Write $k_2 = k(\beta_1, \dots, \beta_m)$ with $\beta_i^{p^{e_i}} \in k$. In the list $\beta_1^{p^{e_1 - 1}}, \dots, \beta_1^{p}, \beta_1, \beta_2^{p^{e_2 - 1}}, \dots, \beta_m$, the $p$-th power of each element lies in the field that $k$ and the earlier elements generate. Remove each element that lies in this field. We get a tower $k = L_0 \subset L_1 \subset \cdots \subset L_N = k_2$ with $L_l = L_{l-1}(\gamma_l)$, $\gamma_l \notin L_{l-1}$ and $a_l = \gamma_l^p \in L_{l-1}$. Then $a_l \notin L_{l-1}^p$: if $a_l = c^p$ with $c \in L_{l-1}$, then $(\gamma_l - c)^p = 0$, so $\gamma_l = c$, which is false.

For $0 \le l \le N$ put $F_l = F[L_l]$ and $\nu_l = \nu_2|_{F_l}$. Then $F_l$ is a function field of transcendence degree $n$ over $L_l$, $F_l = F_{l-1}[L_l]$, and $Z \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_l}$. We show by descending induction on $l$ that $\nu_l$ has a uniformizing model over $L_l$ for $Z$. For $l = N$ this is the choice of $k_2$. Let $l \ge 1$, and assume the claim for $l$. The field $\bar k$ is also an algebraic closure of $L_{l-1}$ in $\Omega$, and $L_l = L_{l-1}(\gamma_l)$ with $\gamma_l^p = a_l \in L_{l-1} \setminus L_{l-1}^p$. So $\mathrm{D}^{\mathrm{ins}}_n(p)$ applies to the field $L_{l-1}$, the element $a_l$, the function field $F_{l-1}/L_{l-1}$, the valuation $\nu_{l-1}$ and the set $Z$. It gives a uniformizing model over $L_{l-1}$ for $Z$ of $\nu_{l-1}$. For $l = 0$ this is a uniformizing model over $k$ for $Z$ of $\nu$. So $\nu$ has local uniformization, and $\mathrm{LU}(p, n)$ holds. The second claim follows: given $\mathrm{D}^{\mathrm{ins}}_n(p)$, the premise of $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_n(p)$ gives its conclusion.

2. Let $k$ be perfect, and let $F/k$, $\nu$ and $Z$ be as in $\mathrm{LU}^{\mathrm{perf}}(p, n)$. Let $\bar\nu$ extend $\nu$ to $\bar F$. By Corollary 14.5.10, $\bar\nu$ is a valuation of the function field $\bar F/\bar k$ of transcendence degree $n$, so $\mathrm{LU}^{\mathrm{ac}}(p, n)$ gives $\bar\nu$ local uniformization over $\bar k$. Lemma 14.10.1 with $k^\infty = \bar k$ gives a finite extension $k_2$ of $k$. Since $k$ is perfect, $k_2/k$ is separable, so its normal closure $k_3$ in $\bar k$ is a finite Galois extension of $k$ that contains $k_2$. Lemma 14.10.1 gives a uniformizing model over $k_3$ for $Z$ of $\nu_3 = \bar\nu|_{F[k_3]}$. Then $\mathrm{D}^{\mathrm{Gal}}_n(p)$ gives a uniformizing model over $k$ for $Z$ of $\nu$. The second claim follows as in part 1.

3. If $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ hold, then part 2 gives $\mathrm{LU}^{\mathrm{perf}}(p, n)$, and part 1 gives $\mathrm{LU}(p, n)$. Conversely, $\mathrm{LU}(p, n)$ gives a uniformizing model over $k$ for $Z$ of $\nu$ in each instance of the two statements. $\square$

So $\mathrm{G}(p)$ is the statement: if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ holds, then $\mathrm{D}^{\mathrm{ins}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal}}_4(p)$ hold. Each descent is one step: one $p$-th root of one constant, or one Galois extension of a perfect field. Section 3.71 gives a different split of the layer $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_4(p)$. It goes up from a Frobenius image of $F$ to $F$ (Theorem 3.71.9), and its open step is equivalent to $\mathrm{LU}(p, 4)$ itself (Corollary 3.71.10 and the paragraph after it). The split of Theorem 14.10.3 goes down along the constants.

### Route 1: Galois descent along the constants

**Proposition 14.10.4 (a Galois extension of the constants acts freely).** Assume that $k$ is algebraically closed in $F$. Let $k_2$ be a finite Galois extension of $k$ inside $\bar k$, with group $H$, and let $F_2 = F[k_2]$. By Proposition 14.5.16, the map $F \otimes_k k_2 \to F_2$ is an isomorphism, and $H$ acts on $F_2$ through the second factor, with fixed field $F$. Let $\nu_2$ extend $\nu$ to $F_2$.

1. Let $A_2 \subseteq F_2$ be a $k_2$-subalgebra with $\sigma(A_2) = A_2$ for each $\sigma \in H$, and let $\mathfrak{q}_2$ be a prime ideal of $A_2$. Let $\sigma \in H$ with $\sigma(\mathfrak{q}_2) = \mathfrak{q}_2$ and $\sigma(b) - b \in \mathfrak{q}_2$ for each $b \in A_2$. Then $\sigma = 1$. So the inertia group of each point of $\operatorname{Spec} A_2$ is trivial.
2. Let $\sigma \in H$ with $\sigma(\mathcal{O}_{\nu_2}) = \mathcal{O}_{\nu_2}$, and assume that $\sigma$ induces the identity on $\kappa_{\nu_2}$. Then $\sigma = 1$. So the inertia group of $\nu_2$ over $\nu$ is trivial.
3. Let $A$ be a $k$-subalgebra of $F$, and put $A_2 = A[k_2]$. Then the map $A \otimes_k k_2 \to A_2$ is an isomorphism, $A_2$ is stable under $H$, and $A \to A_2$ is étale. If $A$ is a uniformizing model over $k$ for $Z$ of $\nu$, then $A_2$ is an $H$-stable uniformizing model over $k_2$ for $Z$ of $\nu_2$.
4. Let $Z \subseteq \mathcal{O}_\nu$ be finite and contain a set of generators of $F$ over $k$. Then there is an $H$-stable uniformizing model over $k_2$ for $Z$ of $\nu_2$ if and only if there is a uniformizing model over $k$ for $Z$ of $\nu$.

Status: elementary, given [Mat, Theorem 23.7]. Parts 1 and 2 are classical facts in a new form.

Lean: parts 1 and 2 are `Singularity.T0GroundRoutes.eq_refl_of_inertia` and `Singularity.T0GroundRoutes.eq_refl_of_valuation_inertia` (tamnd/singularity-lean#1111). Part 1 does not use the hypothesis $\sigma(\mathfrak{q}_2) = \mathfrak{q}_2$. In part 2, the Lean form has the hypothesis $k_2 \subseteq \mathcal{O}_{\nu_2}$, which the proof gets from integrality. Parts 3 and 4 are not in Lean.

*Proof.* 1. For $\lambda \in k_2$ we have $\sigma(\lambda) - \lambda \in \mathfrak{q}_2 \cap k_2$. Each nonzero element of the field $k_2$ is a unit of $A_2$, and a prime ideal contains no unit. So $\mathfrak{q}_2 \cap k_2 = 0$, and $\sigma$ fixes each element of $k_2$. The group $H = \operatorname{Gal}(k_2/k)$ acts faithfully on $k_2$, so $\sigma = 1$.

2. The ring $\mathcal{O}_{\nu_2}$ contains $k_2$, because $k_2$ is integral over $k \subseteq \mathcal{O}_{\nu_2}$. The map $\sigma$ maps the units of $\mathcal{O}_{\nu_2}$ to units, so $\sigma(\mathfrak{m}_{\nu_2}) = \mathfrak{m}_{\nu_2}$. The proof of part 1 with $A_2 = \mathcal{O}_{\nu_2}$ and $\mathfrak{q}_2 = \mathfrak{m}_{\nu_2}$ gives $\sigma = 1$. That proof uses only that $A_2$ contains $k_2$ and that $\sigma(b) - b \in \mathfrak{q}_2$ for each $b \in A_2$, so it applies here, although the other elements of $H$ need not map $\mathcal{O}_{\nu_2}$ to itself.

3. The map $A \otimes_k k_2 \to F \otimes_k k_2$ is injective, because $k_2$ is flat over $k$. Its composite with the isomorphism $F \otimes_k k_2 \to F_2$ is injective, with image $A[k_2]$. The group $H$ acts on the second factor, so $A_2$ is stable under $H$. The map $A \to A_2$ is the base change of $k \to k_2$, which is étale, because $k_2/k$ is finite and separable. Now let $A$ be a uniformizing model over $k$ for $Z$ of $\nu$, with center $\mathfrak{q} = \mathfrak{m}_\nu \cap A$. The ring $A_2$ is a finitely generated $k_2$-algebra. Its fraction field contains $F$ and $k_2$, so it is $F_2$. We have $Z \subseteq A \subseteq A_2$, and $A_2 \subseteq \mathcal{O}_{\nu_2}$, because $A \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_2}$ and $k_2 \subseteq \mathcal{O}_{\nu_2}$. Let $\mathfrak{q}_2 = \mathfrak{m}_{\nu_2} \cap A_2$. Then $\mathfrak{q}_2 \cap A = \mathfrak{q}$, and $A_{\mathfrak{q}} \to (A_2)_{\mathfrak{q}_2}$ is a flat local homomorphism, because $A_2$ is a free $A$-module. Its closed fibre is a localization of $\kappa(\mathfrak{q}) \otimes_k k_2$. Write $k_2 = k[X]/(P)$ with $P$ separable. Then $\kappa(\mathfrak{q}) \otimes_k k_2 = \kappa(\mathfrak{q})[X]/(P)$, and $P$ is a product of distinct irreducible factors over $\kappa(\mathfrak{q})$, so this ring is a finite product of fields. Its localization at a prime ideal is a field, so the closed fibre is regular. The ring $A_{\mathfrak{q}}$ is regular. By [Mat, Theorem 23.7 (ii)], $(A_2)_{\mathfrak{q}_2}$ is regular.

4. If $A$ is a uniformizing model over $k$ for $Z$, then part 3 gives an $H$-stable model over $k_2$. The other direction is Proposition 14.5.16. $\square$

**Remark 14.10.5 (the verdict on route 1).**

1. What it proves. Proposition 14.5.16 descends an $H$-stable uniformizing model from $k_2$ to $k$. Over a perfect field each finite extension of the constants lies in a finite Galois extension, so Theorem 14.10.3, part 2, reduces $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_n(p)$ to the Galois case.
2. No quotient singularity. The usual difficulty of a Galois descent is the quotient singularity at a point with a nontrivial inertia group. It is tame when the order of the inertia group is prime to $p$, and wild when $p$ divides it. Example 14.5.22 gives a tame quotient singularity. Proposition 14.10.4, parts 1 and 2, shows that this does not happen for a Galois extension of the constants: $H$ acts freely, and $A \to A[k_2]$ is étale. So the difference between tame and wild extensions of the constants has no effect. An Artin-Schreier extension of the constants, such as $\mathbb{F}_{p^p}/\mathbb{F}_p$, causes no more difficulty than an extension of degree prime to $p$.
3. Where it stops. Proposition 14.10.4, part 4, shows that the route is a reformulation: an $H$-stable regular model over $k_2$ exists exactly when a uniformizing model over $k$ exists. The input $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ gives a model $A_2$ with no control of $\sigma(A_2)$. The ring $\sigma(A_2)$ is a uniformizing model of the conjugate valuation $\nu_2 \circ \sigma^{-1}$ (Exercise 5). The ring that the models $\sigma(A_2)$, $\sigma \in H$, generate is stable under $H$, but its center can be singular (Remark 14.5.17, part 1). This is a problem of the type of patching, for the finitely many valuations of $F_2$ over $\nu$.
4. What is left. The statement $\mathrm{D}^{\mathrm{Gal}}_4(p)$, and by Corollary 14.10.20 only its reduced form $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$. Over a finite field $k$ the group $H$ is cyclic, and the descent reduces to cyclic steps of prime degree (Exercise 1). We know no proof of a step of this kind in transcendence degree 4.

Status: a summary of Proposition 14.5.16, Proposition 14.10.4 and Remark 14.5.17. It adds no claim.

Lean: this statement is not in Lean.

### The inseparable step and its vector field

In this part we assume $a \notin F^p$, and we use $k'$, $F'$, $\nu'$, $D'$ and $D_0$ of the setting.

**Lemma 14.10.6 (descent along a derivation with a slice).** Let $B$ be a commutative ring with $p \cdot 1 = 0$, let $E \colon B \to B$ be a derivation with $E^p = 0$, and let $x \in B$ with $E(x) = 1$. Put $B_0 = \ker E$. Let $V$ be a $B$-module, and let $\nabla \colon V \to V$ be an additive map with $\nabla(bv) = E(b)v + b\nabla(v)$ for $b \in B$ and $v \in V$, and with $\nabla^p = 0$. Put $V_0 = \ker \nabla$. Then $B_0$ is a subring of $B$, $V_0$ is a $B_0$-submodule of $V$, and each $v \in V$ has exactly one expression $v = \sum_{j=0}^{p-1} x^j v_j$ with $v_j \in V_0$. The coefficients are $v_j = \frac{1}{j!} P(\nabla^j v)$, where $P(u) = \sum_{i=0}^{p-1} \frac{(-x)^i}{i!} \nabla^i(u)$. In particular, with $V = B$ and $\nabla = E$, the ring $B$ is a free $B_0$-module with the basis $1, x, \dots, x^{p-1}$, and $x^p \in B_0$.

Status: elementary. It is the case of one derivation of the classical descent theory for purely inseparable extensions. We give a full proof.

Lean: `Singularity.T0GroundRoutes.constants`, `Singularity.T0GroundRoutes.flatSections`, `Singularity.T0GroundRoutes.existsUnique_expansion`, `Singularity.T0GroundRoutes.coeff_eq_slice`, `Singularity.T0GroundRoutes.slice_flat`, `Singularity.T0GroundRoutes.sliceBasis`, `Singularity.T0GroundRoutes.free_of_slice` and `Singularity.T0GroundRoutes.pow_mem_constants` (tamnd/singularity-lean#1111). The Lean form inverts $j!$ with `Ring.inverse`. The expansion in $V$ does not use $E^p = 0$. Only the basis of $B$ uses it.

*Proof.* We have $E(1) = E(1 \cdot 1) = 2E(1)$, so $E(1) = 0$, and the Leibniz rule shows that $B_0$ is a subring. For $b_0 \in B_0$ and $v_0 \in V_0$ we have $\nabla(b_0 v_0) = E(b_0)v_0 + b_0 \nabla(v_0) = 0$, so $V_0$ is a $B_0$-submodule. The integers $1, \dots, p - 1$ are units in $\mathbb{F}_p \subseteq B$, so the factorials $i!$ with $i < p$ are units. We use two facts. (a) $E(x^j) = jx^{j-1}$ for $j \ge 1$. So $E^m(x^j) = j(j-1)\cdots(j-m+1)x^{j-m}$ for $m \le j$, and $E^m(x^j) = 0$ for $m > j$, because $E^j(x^j) = j!$ is a constant. (b) For $b \in B$ and $u \in V_0$ we have $\nabla(bu) = E(b)u$, so $\nabla^m(bu) = E^m(b)u$.

Existence. Let $u \in V$. For $1 \le i \le p - 1$ we have $E\big(\frac{(-x)^i}{i!}\big) = -\frac{(-x)^{i-1}}{(i-1)!}$. So
$$\nabla P(u) = -\sum_{i=1}^{p-1} \frac{(-x)^{i-1}}{(i-1)!}\nabla^i u + \sum_{i=0}^{p-1} \frac{(-x)^i}{i!}\nabla^{i+1} u = \frac{(-x)^{p-1}}{(p-1)!}\nabla^p u = 0.$$
So $P(u) \in V_0$. Now let $v \in V$. Then
$$\sum_{j=0}^{p-1} \frac{x^j}{j!} P(\nabla^j v) = \sum_{i, j = 0}^{p-1} \frac{x^j (-x)^i}{j!\, i!}\nabla^{i+j} v.$$
The terms with $i + j \ge p$ are $0$, because $\nabla^p = 0$. For $m = i + j \le p - 1$ we have $\frac{1}{i!\,j!} = \binom{m}{i}\frac{1}{m!}$. So the sum is $\sum_{m=0}^{p-1} \frac{x^m}{m!}\big(\sum_{i=0}^{m} \binom{m}{i}(-1)^i\big)\nabla^m v$. The inner sum is $(1 - 1)^m$, which is $0$ for $m \ge 1$ and $1$ for $m = 0$. So the sum is $v$, and $v = \sum_j x^j v_j$ with $v_j = \frac{1}{j!}P(\nabla^j v) \in V_0$.

Uniqueness. Assume $\sum_{j=0}^{p-1} x^j v_j = 0$ with $v_j \in V_0$, not all $0$. Let $m$ be the largest index with $v_m \ne 0$. Apply $\nabla^m$. By (a) and (b), the term with $j < m$ gives $0$, the terms with $j > m$ are $0$, and the term with $j = m$ gives $m!\,v_m$. So $m!\,v_m = 0$, and $v_m = 0$, which is false.

For $V = B$ and $\nabla = E$ the hypotheses hold, and $V_0 = B_0$. Finally $E(x^p) = px^{p-1} = 0$. $\square$

**Lemma 14.10.7 (a finite descent of regularity is flatness).** Let $R_0 \to R'$ be an injective local homomorphism of noetherian local rings. Assume that $R'$ is a finite $R_0$-module and that $R'$ is regular. Then $R_0$ is regular if and only if $R'$ is flat over $R_0$.

Status: elementary, given [Mat, Theorem 23.7 (i)] and the flatness criterion of [Mat, Theorem 23.1].

Lean: this statement is not in Lean.

*Proof.* Assume that $R'$ is flat over $R_0$. A flat local homomorphism is faithfully flat, so [Mat, Theorem 23.7 (i)] shows that $R_0$ is regular. Conversely, assume that $R_0$ is regular, with maximal ideal $\mathfrak{m}_0$. The ring $R'$ is integral over its subring $R_0$, so $\dim R' = \dim R_0$ by the theorems of Cohen-Seidenberg [Mat, Section 9]. The fibre $R'/\mathfrak{m}_0 R'$ is a finite dimensional vector space over $R_0/\mathfrak{m}_0$, so its dimension is $0$. So $\dim R' = \dim R_0 + \dim R'/\mathfrak{m}_0 R'$. The regular local ring $R'$ is Cohen-Macaulay. A local homomorphism from a regular local ring to a Cohen-Macaulay local ring with this equality of dimensions is flat [Mat, Theorem 23.1]. $\square$

**Proposition 14.10.8 (descent of a model that is stable under the vector field).** Let $A'$ be a uniformizing model over $k'$ for $Z$ of $\nu'$ with $D'(A') \subseteq A'$. Then $A = A' \cap F$ is a uniformizing model over $k$ for $Z$ of $\nu$, and the map $A \otimes_k k' \to A'$ is an isomorphism.

Status: elementary, given [Mat, Theorem 23.7 (i)]. It is the analogue of Proposition 14.5.16, with the vector field $D'$ in place of the group $H$.

Lean: this statement is not in Lean.

*Proof.* Apply Lemma 14.10.6 with $B = k'$, $E = D_0$, $x = \alpha$, $V = A'$ and $\nabla = D'|_{A'}$. The hypotheses hold: $D_0^p = 0$ and $D_0(\alpha) = 1$; for $c \in k'$ and $v \in A'$ we have $D'(cv) = D_0(c)v + cD'(v)$; and $D'^p = 0$. The kernel $B_0$ of $D_0$ is $k' \cap F$. It contains $k$, and it is not $k'$, so it is $k$, because $[k' : k] = p$ is prime. The kernel $V_0$ is $A' \cap \ker D' = A' \cap F = A$. So each element of $A'$ is $\sum_{j < p}\alpha^j b_j$ with unique $b_j \in A$. Since $1, \alpha, \dots, \alpha^{p-1}$ is a basis of $k'$ over $k$, the map $A \otimes_k k' \to A'$ is an isomorphism.

The ring $A$ is a finitely generated $k$-algebra. Indeed, let $g_1, \dots, g_t$ generate $A'$ over $k'$, write $g_i = \sum_j \alpha^j a_{ij}$ with $a_{ij} \in A$, and put $C = k[a_{ij}] \subseteq A$. The map $C \otimes_k k' \to A \otimes_k k' = A'$ is injective, because $k'$ is flat over $k$, and it is onto, because its image contains $k'$ and each $g_i$. So $(A/C) \otimes_k k' = 0$, and $A = C$.

We have $Z \subseteq A' \cap F = A$. Let $f \in F$. Write $f = b/c$ with $b, c \in A'$ and $c \ne 0$. Then $c^p \in A' \cap F'^p \subseteq A' \cap F = A$, and $bc^{p-1} = fc^p \in A' \cap F = A$. So $f = bc^{p-1}/c^p \in \operatorname{Frac} A$, and $\operatorname{Frac} A = F$. We have $A \subseteq \mathcal{O}_{\nu'} \cap F = \mathcal{O}_\nu$. Let $\mathfrak{q}' = \mathfrak{m}_{\nu'} \cap A'$ and $\mathfrak{q} = \mathfrak{m}_\nu \cap A = \mathfrak{q}' \cap A$. The map $A_{\mathfrak{q}} \to A'_{\mathfrak{q}'}$ is a flat local homomorphism, because $A'$ is a free $A$-module, and its target is regular. By [Mat, Theorem 23.7 (i)], $A_{\mathfrak{q}}$ is regular. $\square$

**Lemma 14.10.9 (the ring of constants of a model).** Let $A'$ be a finitely generated $k'$-algebra with $\operatorname{Frac} A' = F'$ and $A' \subseteq \mathcal{O}_{\nu'}$. Let $\mathfrak{q}' = \mathfrak{m}_{\nu'} \cap A'$, $A = A' \cap F$ and $\mathfrak{q} = \mathfrak{q}' \cap A$.

1. $b^p \in A$ for each $b \in A'$.
2. $A'$ is a finite $A$-module, and $A$ is a finitely generated $k$-algebra.
3. $\operatorname{Frac} A = F$, $A \subseteq \mathcal{O}_\nu$, and $\mathfrak{q} = \mathfrak{m}_\nu \cap A$.
4. $\mathfrak{q}'$ is the only prime ideal of $A'$ over $\mathfrak{q}$, and $A' \otimes_A A_{\mathfrak{q}} = A'_{\mathfrak{q}'}$. So $R' = A'_{\mathfrak{q}'}$ is a finite module over $R_0 = A_{\mathfrak{q}}$, and $R_0 \to R'$ is an injective local homomorphism.
5. $R_0 = R' \cap F$.

Status: elementary.

Lean: parts 1, 3 and 5 and the first claim of part 4 are `Singularity.T0GroundRoutes.pow_mem_inf`, `Singularity.T0GroundRoutes.exists_frac_inf`, `Singularity.T0GroundRoutes.exists_localization_inf` and `Singularity.T0GroundRoutes.prime_eq_of_inf` (tamnd/singularity-lean#1111), for a subring $A'$ of $F'$ with $F'^p \subseteq F$. Part 2 and the other claims of part 4 are not in Lean.

*Proof.* 1. We have $F'^p = F^p(a) \subseteq F$, so $b^p \in A' \cap F = A$.

2. Let $A' = k'[g_1, \dots, g_t]$, and put $C = k[g_1^p, \dots, g_t^p]$. By part 1, $C \subseteq A$. As a $C$-algebra, $A'$ is generated by $\alpha, g_1, \dots, g_t$, which are roots of the monic polynomials $X^p - a$ and $X^p - g_i^p$ over $C$. So $A'$ is a finite $C$-module. The ring $C$ is noetherian, so its submodule $A$ is a finite $C$-module. So $A$ is a finitely generated $k$-algebra, and $A'$ is a finite $A$-module.

3. The proof of $\operatorname{Frac} A = F$ is the one in the proof of Proposition 14.10.8. We have $A \subseteq \mathcal{O}_{\nu'} \cap F = \mathcal{O}_\nu$ and $\mathfrak{q} = \mathfrak{m}_{\nu'} \cap F \cap A = \mathfrak{m}_\nu \cap A$.

4. Let $P'$ be a prime ideal of $A'$ with $P' \cap A = \mathfrak{q}$. For $b \in P'$ we have $b^p \in P' \cap A = \mathfrak{q} \subseteq \mathfrak{q}'$, so $b \in \mathfrak{q}'$. For $b \in \mathfrak{q}'$ we have $b^p \in \mathfrak{q} \subseteq P'$, so $b \in P'$. So $P' = \mathfrak{q}'$. Put $S = A \setminus \mathfrak{q}$. The ring $S^{-1}A' = A' \otimes_A A_{\mathfrak{q}}$ is integral over $A_{\mathfrak{q}}$, so each of its maximal ideals lies over $\mathfrak{q}A_{\mathfrak{q}}$ [Mat, Section 9], and its trace on $A'$ is a prime ideal over $\mathfrak{q}$. So $S^{-1}A'$ is local, with the maximal ideal $\mathfrak{q}'S^{-1}A'$. So each element of $A' \setminus \mathfrak{q}'$ is a unit of $S^{-1}A'$, and $S^{-1}A' = A'_{\mathfrak{q}'}$. By part 2, it is a finite $A_{\mathfrak{q}}$-module. Both rings lie in $F'$, so the map is injective, and it is local because $\mathfrak{q}' \cap A = \mathfrak{q}$.

5. Each element of $S$ lies in $A' \setminus \mathfrak{q}'$, so $R_0 \subseteq R' \cap F$. Let $y \in R' \cap F$, and write $y = b/s$ with $b \in A'$ and $s \in A' \setminus \mathfrak{q}'$. By part 1, $s^p \in A$, and $s^p \notin \mathfrak{q}'$ because $\mathfrak{q}'$ is prime. So $s^p \in S$. Also $bs^{p-1} = ys^p \in A' \cap F = A$. So $y = bs^{p-1}/s^p \in A_{\mathfrak{q}}$. $\square$

**Proposition 14.10.10 (descent at one model).** Let $A'$ be a uniformizing model over $k'$ for $Z$ of $\nu'$, and let $A$, $\mathfrak{q}$, $R_0$ and $R'$ be as in Lemma 14.10.9.

1. The ring $A$ is a uniformizing model over $k$ for $Z$ of $\nu$ if and only if $R_0$ is regular, and this holds if and only if $R'$ is flat over $R_0$.
2. Assume that there are $g \in F'^\times$ and $x \in R'$ with $gD'(A') \subseteq R'$ such that $gD'(x)$ is a unit of $R'$. Then $R'$ is a free $R_0$-module with the basis $1, x, \dots, x^{p-1}$, and $A$ is a uniformizing model over $k$ for $Z$ of $\nu$.

Status: elementary, given [Mat, Theorem 23.7 (i)] and [Mat, Theorem 23.1]. The converse of part 2 holds at each model: it is Proposition 14.12.5, which uses the theorem of Kimura and Niitsuma. Theorem 14.12.8 gives a form with one fixed vector field at the models that contain a fixed element $\beta$ when the step is monogenic.

Lean: this statement is not in Lean.

*Proof.* 1. By Lemma 14.10.9, $A$ is a finitely generated $k$-algebra with $\operatorname{Frac} A = F$ and $A \subseteq \mathcal{O}_\nu$, and $Z \subseteq A' \cap F = A$. Its local ring at $\mathfrak{m}_\nu \cap A = \mathfrak{q}$ is $R_0$. So $A$ is a uniformizing model if and only if $R_0$ is regular. The ring $R_0$ is a noetherian local ring, $R_0 \to R'$ is an injective local homomorphism, $R'$ is a finite $R_0$-module, and $R'$ is regular. Lemma 14.10.7 gives the second equivalence.

2. Let $E_1 = gD'$. It is a derivation of $F'$ with $E_1(F) = 0$. For $s \in A' \setminus \mathfrak{q}'$ we have $E_1(1/s) = -E_1(s)/s^2 \in R'$. By the Leibniz rule, $E_1(R') \subseteq R'$. Let $u = E_1(x)$. It is a unit of $R'$. Put $E = u^{-1}E_1$. Then $E$ is a derivation of $F'$ with $E(F) = 0$, $E(R') \subseteq R'$ and $E(x) = 1$. The map $E^p$ is again a derivation, by the Leibniz formula for $E^p$, whose binomial coefficients $\binom{p}{i}$ with $0 < i < p$ are $0$ in $F'$. It vanishes on $F$. By property 4 of the setting, $E = E(\alpha)D'$ and $E^p = E^p(\alpha)D'$, and $E(\alpha) \ne 0$ because $E \ne 0$. So $E^p = cE$ with $c = E^p(\alpha)/E(\alpha)$. Then $c = cE(x) = E^p(x) = E^{p-1}(1) = 0$. So $E^p = 0$. The kernel of $E$ on $F'$ is the kernel $F$ of $D'$, so the kernel of $E$ on $R'$ is $R' \cap F = R_0$, by Lemma 14.10.9, part 5. Lemma 14.10.6 with $B = V = R'$ and $\nabla = E$ shows that $R'$ is a free $R_0$-module with the basis $1, x, \dots, x^{p-1}$. So $R'$ is flat over $R_0$, and part 1 applies. $\square$

Part 2 is a statement about a foliation. The derivations $gD'$ with $g \in F'^\times$ that map $R'$ into $R'$ form the foliation of $F'/F$ on $\operatorname{Spec} R'$, and part 2 asks that this foliation is nonsingular at the center. Then $\operatorname{Spec} R_0$ is the quotient of $\operatorname{Spec} R'$ by the foliation, and the quotient is regular. Proposition 14.10.8 is the special case $g = 1$ and $x = \alpha$. In that case the vector field itself is defined on the model, and $R'$ is the base change of $R_0$.

**Proposition 14.10.11 (the inert case).** Assume that the image $\bar a$ of $a$ in $\kappa_\nu$ is not a $p$-th power in $\kappa_\nu$.

1. $a \notin F^p$. For $c_0, \dots, c_{p-1} \in F$ we have $\nu'\big(\sum_j c_j\alpha^j\big) = \min_j \nu(c_j)$.
2. $\mathcal{O}_{\nu'} = \mathcal{O}_\nu[\alpha]$, and it is a free $\mathcal{O}_\nu$-module with the basis $1, \alpha, \dots, \alpha^{p-1}$. The value group of $\nu'$ is $\Gamma$, and $\kappa_{\nu'} = \kappa_\nu(\bar\alpha)$ has degree $p$ over $\kappa_\nu$. Also $D'(\mathcal{O}_{\nu'}) \subseteq \mathcal{O}_{\nu'}$.
3. Let $A' = k'[g_1, \dots, g_t]$ be a finitely generated $k'$-algebra with $\operatorname{Frac} A' = F'$ and $A' \subseteq \mathcal{O}_{\nu'}$. Then $A'^\sharp = k'[D'^j(g_i) : 1 \le i \le t,\ 0 \le j \le p - 1]$ is a finitely generated $k'$-algebra with $A' \subseteq A'^\sharp \subseteq \mathcal{O}_{\nu'}$ and $D'(A'^\sharp) \subseteq A'^\sharp$.
4. So, in this case, there is a uniformizing model over $k$ for $Z$ of $\nu$ if some model $A'$ of this kind with $D'(A') \subseteq A'$ and $Z \subseteq A'$ is regular at its center.

Status: elementary.

Lean: parts 1 and 2 are `Singularity.T0GroundRoutes.pow_ne_of_inert`, `Singularity.T0GroundRoutes.valuation_sum`, `Singularity.T0GroundRoutes.valuation_sum_eq_sup'`, `Singularity.T0GroundRoutes.minpoly_residue`, `Singularity.T0GroundRoutes.sum_mem_iff`, `Singularity.T0GroundRoutes.coeff_unique`, `Singularity.T0GroundRoutes.mem_iff_exists_sum`, `Singularity.T0GroundRoutes.exists_valuation_eq`, `Singularity.T0GroundRoutes.exists_residue_eq_sum` and `Singularity.T0GroundRoutes.derivation_mem` (tamnd/singularity-lean#1111). The Lean form states that $\bar a$ is not a $p$-th power as $\bar a \ne \bar b^p$ for each $b \in \mathcal{O}_{\nu'} \cap F$, states $F' = F(\alpha)$ as the hypothesis that each element of $F'$ is $\sum_{j<p} c_j\alpha^j$ with $c_j \in F$, and states the basis as the existence and the uniqueness of the coefficients. Parts 3 and 4 are not in Lean.

*Proof.* 1. If $a = c^p$ with $c \in F$, then $c$ is a root of $X^p - a$, which has coefficients in $\mathcal{O}_\nu$. The ring $\mathcal{O}_\nu$ is integrally closed, so $c \in \mathcal{O}_\nu$, and $\bar a = \bar c^p$, which is false. So $a \notin F^p$. The residue $\bar\alpha$ of $\alpha$ satisfies $\bar\alpha^p = \bar a$. Since $\bar a \notin \kappa_\nu^p$, the polynomial $X^p - \bar a$ is irreducible over $\kappa_\nu$, so $1, \bar\alpha, \dots, \bar\alpha^{p-1}$ are linearly independent over $\kappa_\nu$. Let $b = \sum_j c_j\alpha^j \ne 0$, and let $m$ be an index with $\nu(c_m) = \min_j \nu(c_j)$. Then $b/c_m = \sum_j (c_j/c_m)\alpha^j$ with $c_j/c_m \in \mathcal{O}_\nu$, and its residue $\sum_j \overline{(c_j/c_m)}\,\bar\alpha^j$ is not $0$, because its coefficient at $j = m$ is $1$. So $\nu'(b/c_m) = 0$, and $\nu'(b) = \nu(c_m)$.

2. Since $\alpha^p = a \in \mathcal{O}_\nu$, we have $\mathcal{O}_\nu[\alpha] = \sum_{j < p}\mathcal{O}_\nu\alpha^j$. By part 1, $b = \sum_j c_j\alpha^j$ lies in $\mathcal{O}_{\nu'}$ if and only if each $c_j$ lies in $\mathcal{O}_\nu$. So $\mathcal{O}_{\nu'} = \mathcal{O}_\nu[\alpha]$, and the sum is direct. Part 1 shows that the value group is $\Gamma$, and the residue of each element of $\mathcal{O}_\nu[\alpha]$ lies in $\kappa_\nu[\bar\alpha] = \kappa_\nu(\bar\alpha)$. Finally $D'\big(\sum_j c_j\alpha^j\big) = \sum_j jc_j\alpha^{j-1} \in \mathcal{O}_\nu[\alpha]$.

3. Let $S$ be the set of the elements $D'^j(g_i)$. It contains each $g_i$. Since $D'^p = 0$, the map $D'$ sends each element of $S$ to an element of $S$ or to $0$. Since also $D'(k') \subseteq k'$, the Leibniz rule gives $D'(k'[S]) \subseteq k'[S]$. By part 2, $S \subseteq \mathcal{O}_{\nu'}$, so $k'[S] \subseteq \mathcal{O}_{\nu'}$.

4. A model $A'$ of this kind that contains $Z$ and is regular at its center is a uniformizing model over $k'$ for $Z$ of $\nu'$ that is stable under $D'$. Proposition 14.10.8 applies. $\square$

In the inert case each model over $k'$ lies in a model that is stable under $D'$. The open part is to make such a model regular at the center. This is the same kind of problem as the $H$-stable model in route 1 when $\nu_2 \circ \sigma = \nu_2$ for each $\sigma$. If $\bar a \in \kappa_\nu^p$, then $\mathcal{O}_{\nu'}$ need not be stable under $D'$. In Example 14.10.12 no uniformizing model over $k'$ of $\nu'$ is stable under $D'$. In that case Proposition 14.10.10, part 2, replaces the stability by a scaled vector field. The inert case holds for each $a$ when $\kappa_\nu$ is separable over $k$ (Lemma 14.10.22), and then Corollary 14.12.9 and Theorem 14.12.14 give the converse of part 4.

### Examples

**Example 14.10.12 (a cusp over $\mathbb{F}_p(t)$).** Let $p$ be odd, $k = \mathbb{F}_p(t)$, $a = t$, $\alpha = t^{1/p}$ and $k' = k(\alpha)$. Let $A = k[x, y]/(y^2 - x^p - t)$ and $F = \operatorname{Frac} A$, so $n = 1$. By Lemma 3.71.2, $A$ is regular, and $A \otimes_k k'$ is not regular.

In $F' = k'(x, y)$ put $u = x + \alpha$. Then $y^2 = u^p$. Put $w = y/u^{(p-1)/2}$. Then $w^2 = y^2/u^{p-1} = u$ and $w^p = y \cdot y^{p-1}/u^{p(p-1)/2} = y$. So $F' = k'(w)$, with $x = w^2 - \alpha$ and $y = w^p$. We have $[F : k(x)] = 2$, because $x^p + t$ is irreducible in $k[x]$ and so not a square in $k(x)$. We have $[F' : k(x)] = [k'(w) : k'(x)] \cdot [k'(x) : k(x)] = 2p$. So $[F' : F] = p$, and $t \notin F^p$. Let $\nu' = \frac{1}{p}\operatorname{ord}_w$ on $F'$ and $\nu = \nu'|_F$. Then $\nu(y) = 1$.

1. $\nu$ has local uniformization over $k$. The ideal $\mathfrak{m}_\nu \cap A$ contains $y$, and $A/(y) \cong k[x]/(x^p + t)$ is a field, so the center is $(y)$. The ring $A_{(y)}$ is regular of dimension 1, so it is a discrete valuation ring with fraction field $F$, dominated by $\mathcal{O}_\nu$. So $A_{(y)} = \mathcal{O}_\nu$. For each finite $Z \subseteq \mathcal{O}_\nu$, the ring $A[Z]$ has the local ring $\mathcal{O}_\nu$ at its center, so it is a uniformizing model.
2. The residue field $\kappa_\nu = k(\bar x)$ has $\bar x^p = -t$, so $\bar a = t = (-\bar x)^p \in \kappa_\nu^p$. This is not the inert case. Indeed, $D'(w) = 1/(2w)$, because $2wD'(w) = D'(x) + D'(\alpha) = 1$. So $\nu'(D'(w)) = -1/p < 0$, and $\mathcal{O}_{\nu'}$ is not stable under $D'$.
3. No uniformizing model over $k'$ of $\nu'$ is stable under $D'$. Let $A'$ be a uniformizing model over $k'$ of $\nu'$ with center $\mathfrak{q}'$, and assume $D'(A') \subseteq A'$. Then $\mathfrak{q}' \ne 0$, because $A'_{\mathfrak{q}'} \subseteq \mathcal{O}_{\nu'} \ne F'$. So $A'_{\mathfrak{q}'}$ is a regular local ring of dimension 1, a discrete valuation ring with fraction field $F'$, and it is dominated by $\mathcal{O}_{\nu'}$. So $A'_{\mathfrak{q}'} = \mathcal{O}_{\nu'}$. The localization $A'_{\mathfrak{q}'}$ is stable under $D'$, which contradicts part 2. In particular, for each uniformizing model $A_1$ over $k$ of $\nu$, the ring $A_1 \otimes_k k'$ is stable under $D'$, so it is not regular at its center. Proposition 14.10.8 does not apply to any model.
4. Proposition 14.10.10, part 2, applies. Let $A' = k'[w]$ and $Z = \{x, y\}$. It is a uniformizing model over $k'$ for $Z$ of $\nu'$, with center $(w)$. Take $g = 2w$ and the element $w$. Then $gD'(w) = 1$ and $gD'(\alpha) = 2w$, so $gD'(A') \subseteq A'$, and $gD'(w)$ is a unit. So $R' = k'[w]_{(w)}$ is a free module over $R_0 = R' \cap F$ with the basis $1, w, \dots, w^{p-1}$, and $A' \cap F$ is a uniformizing model over $k$ for $Z$. By Exercise 2, $A' \cap F = A$.

Status: elementary.

Lean: this statement is not in Lean.

The example has $n = 1$, where $\mathrm{LU}(p, 1)$ holds (Exercise 5 of Section 14.5). It shows the mechanism, not a new case. The models over $k$ never stay regular after the base change to $k'$, and the descent works through a model over $k'$ that is not stable under $D'$.

**Example 14.10.13 (two steps over a field with $[k : k^p] = p^2$).** Let $p$ be odd, $k = \mathbb{F}_p(s, t)$ with $s, t$ algebraically independent over $\mathbb{F}_p$, $\sigma = s^{1/p}$ and $\tau = t^{1/p}$. Then $k^p = \mathbb{F}_p(s^p, t^p)$, and $[k : k^p] = p^2$. Put $k_1 = k(\tau)$ and $k_2 = k(\sigma, \tau)$. This is the tower of Theorem 14.10.3, part 1, with $N = 2$. Let $F = k(x, y, z)$ with $z$ transcendental over $k(x, y)$ and $y^2 = x^p + t$, so $n = 2$. As in Example 14.10.12, with $k(z)$ in place of $k$, we have $F_1 = F[k_1] = k_1(w, z)$ with $w^2 = x + \tau$, $y = w^p$ and $[F_1 : F] = p$. Then $F_2 = F[k_2] = k_2(w, z)$. The element $s$ is not a $p$-th power in $F_1 = k_1(w, z)$, because $F_1^p = k_1^p(w^p, z^p)$, $k_1^p = \mathbb{F}_p(s^p, t)$ does not contain $s$, and the argument of Example 13.11.14 applies. So $[F_2 : F_1] = p$.

Let $\nu_2$ be the monomial valuation of $F_2/k_2$ in $u_1 = w$ and $u_2 = z - \sigma$ with the weights $1$ and $\sqrt 2$. For a polynomial $\sum c_{ij}u_1^iu_2^j$ over $k_2$ its value is the least $i + j\sqrt 2$ with $c_{ij} \ne 0$. Put $\nu_1 = \nu_2|_{F_1}$ and $\nu = \nu_2|_F$. Let $Z = \{x, y, z\}$. The ring $A_2 = k_2[w, z]$ is a uniformizing model over $k_2$ for $Z$ of $\nu_2$, with center $(w, z - \sigma)$.

1. The first step, from $k_2$ to $k_1$. Let $D_\sigma$ be the vector field of the step $F_1 \subset F_2$, with $D_\sigma(\sigma) = 1$. Then $D_\sigma(w) = D_\sigma(z) = 0$, because $w, z \in F_1$. So $D_\sigma(A_2) \subseteq A_2$, and Proposition 14.10.8 applies. It gives the uniformizing model $A_1 = A_2 \cap F_1$ over $k_1$, with $A_2 = A_1 \otimes_{k_1} k_2$. Since $k_1[w, z] \subseteq A_1$ and $k_1[w, z] \otimes_{k_1} k_2 = A_2$, faithful flatness gives $A_1 = k_1[w, z]$. Its center is $(w, z^p - s)$, because $z^p - s = (z - \sigma)^p$ has value $p\sqrt 2$, and $k_1[z]/(z^p - s)$ is a field, because $s \notin k_1^p$. This ideal generates the ideal $(w, (z - \sigma)^p)$ of $A_2$, and not the center $(w, z - \sigma)$. Compare Example 14.5.21.
2. The second step, from $k_1$ to $k$. Let $D_\tau$ be the vector field of the step $F \subset F_1$, with $D_\tau(\tau) = 1$. Then $D_\tau(z) = 0$ and $D_\tau(w) = 1/(2w)$. So $A_1$ is not stable under $D_\tau$, and Proposition 14.10.8 does not apply to $A_1$. Take $g = 2w$ and the element $w$. Then $gD_\tau(w) = 1$, $gD_\tau(\tau) = 2w$ and $gD_\tau(z) = 0$, so $gD_\tau(A_1) \subseteq A_1$. Proposition 14.10.10, part 2, gives the uniformizing model $A_1 \cap F$ over $k$ for $Z$ of $\nu$.

Status: elementary.

Lean: this statement is not in Lean.

The two steps are of the two kinds: the first has a stable model, and the second needs the scaled vector field. The valuation $\nu$ is in the cell $(2, 0)$, where [Cut20, Theorem 1.1] works over $k$ directly. So the example adds no new case.

### Route 2: the inseparable local uniformization of Temkin

**Remark 14.10.14 (the verdict on route 2).**

1. What it proves. Theorem 2.7.15 ([Tem13, Theorem 1.3.2]): for each valuation $\nu$ of $F/k$ and each finite $S \subseteq \mathcal{O}_\nu$, there is a finite purely inseparable extension $F'$ of $F$ such that the extension of $\nu$ to $F'$ has a regular center on an affine model of $F'/k$ that contains $S$. With its full form it gives the Frobenius descent over every field (Theorem 3.71.7).
2. Where it stops. The extension $F'/F$ is an extension of the function field, not of the constants. If $k$ is perfect, then $F[k'] = F$ for each purely inseparable $k'/k$, but $F' \ne F$ in general. To come back to $F$ one needs the statement $\mathrm{D}_n$ of Proposition 13.11.9, and $\mathrm{D}_n$ implies local uniformization over each field in transcendence degree $n$. So this descent is as hard as the problem. Section 3.71 uses the theorem upward: the Frobenius descent and the step of degree $p$ give local uniformization (Theorem 3.71.9), and the open step is again equivalent to $\mathrm{LU}(p, 4)$.
3. What is left. $\mathrm{D}^{\mathrm{ins}}_n(p)$ is the restriction of $\mathrm{D}_n$ to the extensions $F' = F[k']$ with $k' = k(a^{1/p})$. By Theorem 14.10.3, part 1, it is enough for $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_n(p)$. The constant case has two facts that the general case does not have: the slice $\alpha$ of the vector field is a unit of each model over $k'$, and the base change $A \otimes_k k'$ of each model over $k$ is stable under $D'$. Propositions 14.10.8 and 14.10.10 use these facts. We do not know if $\mathrm{D}^{\mathrm{ins}}_4(p)$ is easier than $\mathrm{D}_4$.

Status: a summary of the cited results and of Theorem 14.10.3. It adds no claim.

Lean: this statement is not in Lean. Theorem 2.7.15 is `Singularity.localUniformization_inseparable`.

### Route 3: Cossart and Piltant over fields that are not closed

**Remark 14.10.15 (the verdict on route 3).**

1. What it proves. [CP19, Theorem 1.1] resolves the reduced separated quasi-excellent schemes of dimension at most 3. So it gives local uniformization in transcendence degree at most 3 over every field (Theorem 13.6.6), with no passage through a perfect field or through $\bar k$. The earlier work [CP08] works over a field $k$ with $[k : k^p]$ finite (Remark 3.71.11 and Lemma 13.6.7). So $\mathrm{G}_m(p)$, $\mathrm{D}^{\mathrm{ins}}_m(p)$ and $\mathrm{D}^{\mathrm{Gal}}_m(p)$ hold for $m \le 3$.
2. Where it stops. The method is absolute. It does not descend, so it gives no tool for $\mathrm{G}$ as such. Its invariants and its main step [CP19, Theorem 1.5], a covering step of degree $p$ of a regular local ring of dimension 3 (Remark 3.71.11), are proved in dimension 3. In dimension 4 the corresponding step is the step of degree $p$ of Volume 5, Definition 4.3.1, which is equivalent to $\mathrm{LU}(p, 4)$ given the Frobenius descent and dimensions 2 and 3 (Theorem 3.71.9, part 3).
3. What is left. The route gives nothing smaller than $\mathrm{LU}(p, 4)$ for $\mathrm{G}$ itself. Through arrow (b) it removes all valuations with $d \ge 1$ over every field (Corollary 13.5.7). So in $\mathrm{D}^{\mathrm{ins}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal}}_4(p)$ only valuations with $d = 0$ are left (Corollary 14.10.20).

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean.

### Route 4: Knaf and Kuhlmann

**Proposition 14.10.16 (the theorem of Knaf and Kuhlmann as two descents).** Let $p$ be a prime and let $n \ge 0$. Let $\mathrm{D}^{\mathrm{sep}}_n(p)$ be the statement: for each field $K$ of characteristic $p$, each function field $E/K$ of transcendence degree $n$, each finite separable extension $E'$ of $E$, each valuation $\mu$ of $E/K$ with an extension $\mu'$ to $E'$, and each finite set $Z \subseteq \mathcal{O}_\mu$: if there is a uniformizing model over $K$ for $Z$ of $\mu'$, then there is a uniformizing model over $K$ for $Z$ of $\mu$. Then $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{D}^{\mathrm{sep}}_n(p)$ and $\mathrm{D}^{\mathrm{ins}}_n(p)$ both hold.

Status: a consequence of [KK09, Theorem 1.2], with its status, and of the tower in the proof of Theorem 14.10.3.

Lean: this statement is not in Lean.

*Proof.* If $\mathrm{LU}(p, n)$ holds, it gives the conclusion of each instance of both statements. Conversely, assume both statements. Let $k$, $F/k$, $\nu$ and $Z$ be as in $\mathrm{LU}(p, n)$, and let $\tilde\nu$ extend $\nu$ to $\Omega$. By [KK09, Theorem 1.2] there are a finite purely inseparable extension $K'$ of $k$ and a finite separable extension $F'$ of $F[K']$, both inside $\Omega$, such that the pair formed by $\tilde\nu|_{F'}$ and $Z$ is smoothly $K'$-uniformizable. So there is a $K'$-model $X$ of $F'$ that is smooth over $K'$ at the center $\xi$ of $\nu' = \tilde\nu|_{F'}$, with $Z \subseteq \mathcal{O}_{X, \xi}$. The field $K'$ lies in $\bar k$, because it is algebraic over $k$.

We pass to the affine form. Let $\operatorname{Spec} C$ be an affine open neighbourhood of $\xi$ in $X$. The local ring $C_\xi$ is regular, because $X$ is smooth over a field at $\xi$, and $C \subseteq C_\xi \subseteq \mathcal{O}_{\nu'}$, because $\xi$ is the center of $\nu'$. Put $C' = C[Z] \subseteq C_\xi$. Each element of $C'$ outside $\mathfrak{m}_{\nu'}$ is not in the maximal ideal of $C_\xi$, because $\mathcal{O}_{\nu'}$ dominates $C_\xi$, so it is a unit of $C_\xi$. So the local ring of $C'$ at $\mathfrak{m}_{\nu'} \cap C'$ is $C_\xi$, and $C'$ is a uniformizing model over $K'$ for $Z$ of $\nu'$.

The field $F'$ is a function field of transcendence degree $n$ over $K'$, and it is a finite separable extension of $F[K']$. So $\mathrm{D}^{\mathrm{sep}}_n(p)$, with $K = K'$, $E = F[K']$, $E' = F'$ and $\mu = \tilde\nu|_{F[K']}$, gives a uniformizing model over $K'$ for $Z$ of $\mu$. The extension $K'/k$ is finite and purely inseparable. The tower argument in the proof of Theorem 14.10.3, part 1, with $K'$ in place of $k_2$, gives a uniformizing model over $k$ for $Z$ of $\nu$. $\square$

**Remark 14.10.17 (the verdict on route 4).**

1. What it proves. [KK05] gives local uniformization of Abhyankar places over each field when the residue field extension is separable, and [Cut20, Theorem 1.1] removes this condition (Theorem 13.7.8). [KK09, Theorem 1.5] gives the complete case with a separable residue field (Theorem 13.8.2 and Proposition 13.11.8, part 3). [KK09, Theorem 1.2] gives local uniformization after a finite purely inseparable extension $K'$ of the constants and a finite separable extension $F'$ of $F[K']$. By [KK09], $F'/F[K']$ can be chosen Galois, or such that the residue field extension of $F'/F$ is purely inseparable and the quotient of the value groups of $F'$ and $F$ is a finite $p$-group [KK09, Corollary 1.3]. Proposition 14.10.16 puts it in the language of this section.
2. Where it stops. The inseparable part of the theorem of Knaf and Kuhlmann is an extension of the constants, and it is exactly the tower of $\mathrm{D}^{\mathrm{ins}}_n(p)$. The separable part is an extension of the function field, not of the constants. A Galois group of $F'/F[K']$ fixes $K'$, so Proposition 14.10.4 does not apply. Its inertia groups can be nontrivial, and tame and wild quotient singularities can appear (Example 14.5.22). By Proposition 14.10.16, $\mathrm{D}^{\mathrm{sep}}_n(p)$ together with $\mathrm{D}^{\mathrm{ins}}_n(p)$ is equivalent to $\mathrm{LU}(p, n)$, so it is as hard as the problem.
3. What is left. The route gives the same inseparable descent $\mathrm{D}^{\mathrm{ins}}_4(p)$ as Theorem 14.10.3, and no reduction for the separable part.

Status: a summary of the cited results and of Proposition 14.10.16. It adds no claim.

Lean: this statement is not in Lean. Theorem 13.7.8 has the Lean form `Singularity.LocalUniformizationAbhyankarInseparable` as a cited hypothesis, and the complete case is `Singularity.LocalUniformizationCompleteCase`.

### Route 5: the relative setting and arrow (b)

**Remark 14.10.18 (the verdict on route 5).**

1. What it proves. Lemma 13.4.2 and Lemma 14.5.7 change the ground field inside $\mathcal{O}_\nu$, with the same regular local ring. Arrow (b) (Theorem 13.4.5) replaces $k$ by a field $k''$ of transcendence degree $d$ over $k$ inside $\mathcal{O}_\nu$, and lowers the transcendence degree by $d$. With Theorem 13.6.6 and the reduction to rank one this gives local uniformization over every field in transcendence degree 4 for each valuation with $d \ge 1$ or rank at least 2 (Corollary 13.5.7). The new field $k''$ is not perfect when $d \ge 1$ (Remark 13.4.8), and this is why $\mathrm{G}$ quantifies over all fields (Remark 14.5.6).
2. Where it stops. When $d = 0$, the residue field is algebraic over $k$, and no element of $\mathcal{O}_\nu$ can enter the ground field to lower the transcendence degree. The smooth form of the relative setting does not help either: a center that is smooth over $k$ stays smooth after each base change, but smooth centers do not exist in general over a field that is not perfect (Remark 13.4.8, Remark 3.71.3). Regularity does not go up along an inseparable extension of the ground field (Lemma 3.71.2 and Example 14.10.12).
3. What is left. The valuations of rank one with $d = 0$ and $1 \le r \le 3$, outside the complete case with a separable residue field (Proposition 14.5.18). Corollary 14.10.20 restricts both descents to them.

Status: a summary of the cited results with their status. It adds no claim.

Lean: this statement is not in Lean. Arrow (b) is `Singularity.hasLocalUniformization_of_trdeg_le_trdeg_residueField_add`, and Lemma 13.4.2 is `Singularity.HasLocalUniformization.of_intermediateField`.

### Route 6: alterations

**Remark 14.10.19 (the verdict on route 6).**

1. What it proves. Each variety over a field has a regular alteration (Theorem 2.3.8, [dJ96]). For a prime $\ell \ne p$, the degree can be chosen prime to $\ell$ (Theorem 2.3.9, Gabber [ILO14]). Over a perfect field, the degree can be chosen a power of $p$ (Theorem 2.3.10, [Tem17]). Let $X$ be a model of $F/k$ on which $\nu$ has a center $\xi$ with $Z \subseteq \mathcal{O}_{X, \xi}$, and let $X' \to X$ be a regular alteration with function field $F'$. By the valuative criterion of properness, each extension $\nu'$ of $\nu$ to $F'$ has a center $\xi'$ on $X'$ over $\xi$. So $\nu'$ has a regular center on a model of $F'$ whose local ring contains $Z$. This is local uniformization after a finite extension of the function field.
2. Where it stops. The extension $F'/F$ is an extension of the function field, so the descent is of the type $\mathrm{D}^{\mathrm{sep}}_n(p)$, $\mathrm{D}^{\mathrm{ins}}_n(p)$ and $\mathrm{D}_n$, which is as hard as the problem (Proposition 14.10.16, Proposition 13.11.9). At a fixed center where the map is finite, Lemma 14.10.7 says that the descent of regularity is exactly the flatness of the map. An alteration is not flat in general. The degree does not help: the map from the plane to the quadric cone in Example 14.5.22 has degree 2, which is prime to $p$, and it is not flat at the vertex (Exercise 6). Flattening by blowing up exists [RG71], but it changes $X'$, and the new $X'$ need not be regular.
3. What is left. Nothing smaller than $\mathrm{LU}(p, 4)$. The descent of the constant step in Proposition 14.10.10 is the one case where the flatness can be checked, through the vector field.

Status: a summary of the cited results with their status, and of Lemma 14.10.7. It adds no claim.

Lean: this statement is not in Lean.

### The smallest open form of G

**Corollary 14.10.20 (the reduced descents).** Let $p$ be a prime. A valuation $\nu$ of a function field $F/k$ of transcendence degree 4 is *of reduced type* if it has rank one, $d = 0$ and $1 \le r \le 3$, and $(F, \nu)$ is not in the complete case with $\kappa_\nu/k$ separable. Let $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ be the statements $\mathrm{D}^{\mathrm{ins}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal}}_4(p)$ for the valuations $\nu$ of reduced type.

1. $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ and $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ imply $\mathrm{LU}(p, 4)$.
2. $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, 4)$.
3. $\mathrm{G}(p)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies both $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$.
4. An instance of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ with $a \notin F^p$ holds if $\nu'$ has a uniformizing model over $k'$ for $Z$ that is flat over its ring of constants at the center, in particular if a scaled vector field $gD'$ is nonsingular at the center of such a model (Proposition 14.10.10). In the inert case it holds if a model over $k'$ for $Z$ that is stable under $D'$ is regular at its center (Proposition 14.10.11).

Status: a consequence of Theorem 14.10.3 and Proposition 13.11.8, with its status.

Lean: this statement is not in Lean.

*Proof.* 1. Run the proof of Theorem 14.10.3, part 1, with $n = 4$. At the step from $L_l$ to $L_{l-1}$, the valuation $\nu_{l-1}$ of the function field $F_{l-1}/L_{l-1}$ of transcendence degree 4 is of reduced type or not. If it is not, then it is trivial, or it has $\rho \ge 2$ or $d \ge 1$, or it is in the cell $(4, 0)$, or it is in the complete case with a separable residue field. Note that a nontrivial valuation has $r \ge 1$, and $r \le 4$ by Lemma 13.10.1. In each of these cases Proposition 13.11.8 gives a uniformizing model over $L_{l-1}$ for $Z$ of $\nu_{l-1}$ directly. If it is of reduced type, then $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ applies.

2. Run the proof of Theorem 14.10.3, part 2, with $n = 4$. If $\nu$ is not of reduced type over the perfect field $k$, then Proposition 13.11.8 gives the model directly. Otherwise $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ applies.

3. If $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies both reduced descents, then parts 2 and 1 show that $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies $\mathrm{LU}(p, 4)$, which is $\mathrm{G}(p)$. Conversely, $\mathrm{G}(p)$ and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ give $\mathrm{LU}(p, 4)$, which gives the conclusion of each instance.

4. This is Proposition 14.10.10, parts 1 and 2, and Proposition 14.10.11, part 4. $\square$

Section 14.13 refines the Galois half. By Proposition 14.13.10, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ holds if and only if its inert half and its split half both hold, and by Proposition 14.13.16 the statement $\mathrm{IEU}(p)$ of Definition 14.13.15 can replace $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ in part 2. These results do not change the status of Corollary 14.10.20 or of row G: the Galois half stays open.

Section 14.20 compares the two halves with the residue field. By Theorem 14.20.7, part 4, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, the Galois half is equivalent to the rational descent $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, for valuations with $\kappa_\nu = k$, together with the split descent $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, and by Corollary 14.20.3 the split descent is a descent along extensions of $F$ inside the henselization. When $\kappa_\nu$ is finite over $k$, Corollary 14.20.8 reduces the split step to Iso($F_s/F$) for one extension $F_s/F$ of degree $[\kappa_\nu : k]$. For the inseparable half, Example 14.20.14 gives a residual step with $\bar a \in \kappa^p$ of reduced type. The status of Corollary 14.10.20 and of row G does not change.

The end of this section adds two results. Lemma 14.10.22 shows that the instances of $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ with $\kappa_\nu/k$ separable are all inert, so for them part 4 above is an equivalence (Theorem 14.12.14). Proposition 14.10.23 shows that a large imperfect field that is not existentially closed in a function field of transcendence degree 4 with a rational place would refute $\mathrm{G}(p)$, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$.

**Remark 14.10.21 (the six routes).** The table gives one line for each route.

| Route | What it proves | Where it stops in dimension 4 | What it leaves |
|---|---|---|---|
| 1. Galois descent along the constants | an $H$-stable model descends; the action is free, so no quotient singularity (Proposition 14.10.4) | an $H$-stable regular model exists only when the conclusion holds | $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ |
| 2. Temkin [Tem13] | local uniformization after a purely inseparable extension of $F$ | the extension is of $F$; its descent $\mathrm{D}_n$ is as hard as the problem | $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ for the constant part |
| 3. Cossart and Piltant | local uniformization in dimension at most 3 over each field | the invariants and the covering step are of dimension 3 | no descent; it removes $d \ge 1$ through arrow (b) |
| 4. Knaf and Kuhlmann | the Abhyankar cell, the complete case, and uniformization after $K'/k$ and $F'/F[K']$ | the separable extension is of $F$, with inertia | $\mathrm{D}^{\mathrm{ins}}_4(p)$, and $\mathrm{D}^{\mathrm{sep}}_4(p)$, which is as hard as the problem |
| 5. Relative setting, arrow (b) | each valuation with $d \ge 1$ or rank at least 2 | $d = 0$; no smooth centers | rank one, $d = 0$, $1 \le r \le 3$ |
| 6. Alterations | uniformization after a finite extension of $F$ of controlled degree | the descent is flatness, and alterations are not flat | nothing smaller than $\mathrm{LU}(p, 4)$ |

So the smallest open form of $\mathrm{G}(p)$ that this section reaches is Corollary 14.10.20, part 3: given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, the descent along one $p$-th root of one constant and the Galois descent over a perfect field, both for valuations of rank one with $d = 0$ and $1 \le r \le 3$ outside the complete case with a separable residue field. The inseparable half is the regularity of the quotient by the vector field $D'$ at the center, and Proposition 14.10.10 proves it when the vector field can be made nonsingular there.

Status: a summary of the results of this section. It adds no claim.

Lean: this statement is not in Lean.

### Separable residue fields

The inert case of Proposition 14.10.11 is not rare. It holds for every step when the residue field is separable over $k$, and this class of valuations is stable along the towers of Theorem 14.10.3. The class contains the rational places, with $\kappa_\nu = k$, which Proposition 14.10.23 uses.

Recall that a field extension $L/k$ is *separable* if $L$ and $k^{1/p}$ are linearly disjoint over $k$, that is, if $L \otimes_k k^{1/p}$ is a domain. By the criterion of MacLane this holds if and only if $L \otimes_k k^{1/p^e}$ is a domain for each $e \ge 1$ [Mat, Section 26]. For an algebraic extension this is the usual notion. A finite separable extension of a separable extension is separable [Mat, Section 26]. A subfield of a separable extension is separable. If $L/k$ is separable, then $L \cap k^{1/p} = k$, because an element $c \in L \cap k^{1/p}$ outside $k$ gives the nonzero nilpotent $c \otimes 1 - 1 \otimes c$ of $L \otimes_k k^{1/p}$.

**Lemma 14.10.22 (separable residue fields).** Assume that $\kappa_\nu$ is separable over $k$.

1. $k \cap \kappa_\nu^p = k^p$.
2. Let $a \in k \setminus k^p$ and $k' = k(\alpha)$ as in the setting. Then $\bar a \notin \kappa_\nu^p$, so the step is in the inert case of Proposition 14.10.11, and $a \notin F^p$. The residue field of $\nu'$ is $\kappa_{\nu'} = \kappa_\nu(\bar\alpha)$, the map $\kappa_\nu \otimes_k k' \to \kappa_{\nu'}$ is an isomorphism, and $\kappa_{\nu'}$ is separable over $k'$.
3. Let $k_2$ be a finite separable extension of $k$ inside $\bar k$, and let $\nu_2$ be an extension of $\nu$ to $F_2 = F[k_2]$. Then $\kappa_{\nu_2}$ is a finite separable extension of $\kappa_\nu$, and it is separable over $k_2$.
4. So the class of the valuations whose residue field is separable over the field of constants is stable along each tower of steps of degree $p$ as in the proof of Theorem 14.10.3, part 1, and along each finite separable extension of the constants. Each step of degree $p$ in such a tower is inert.

Status: elementary. Part 2 is note 32, Lemma 4.5, and parts 3 and 4 are note 32, Theorem 4.6 (a). Volume 10, Lemma 7.3.7 and Theorem 7.3.8, part 1, give the same proofs.

Lean: the claim $\bar a \notin \kappa_\nu^p$ of part 2 is `Singularity.T0InseparableDescent.inert_of_isSeparable`, with `Singularity.T0InseparableDescent.pow_ne_of_isSeparable` and `Singularity.T0InseparableDescent.inert_of_isSeparable'` (tamnd/singularity-lean#1121; see Lemma 14.12.1, part 2). The other claims are not in Lean. They are planned in tamnd/singularity-lean#1291.

*Proof.* 1. Let $c \in k$ with $c = b^p$ for some $b \in \kappa_\nu$. Then $b \in \kappa_\nu \cap k^{1/p}$, and this is $k$ because $\kappa_\nu/k$ is separable. So $c \in k^p$. The other inclusion is clear.

2. The residue map is injective on $k$, so $\bar a = a$ in $\kappa_\nu$. By part 1, $a \notin \kappa_\nu^p$, so $\bar a \notin \kappa_\nu^p$. Proposition 14.10.11, part 1, gives $a \notin F^p$, and part 2 gives $\kappa_{\nu'} = \kappa_\nu(\bar\alpha)$, of degree $p$ over $\kappa_\nu$. The polynomial $X^p - a$ is irreducible over $\kappa_\nu$, so $\kappa_\nu \otimes_k k' = \kappa_\nu[X]/(X^p - a)$ is a field of degree $p$ over $\kappa_\nu$, and its map onto $\kappa_\nu(\bar\alpha)$ is an isomorphism. Separability is stable under base change of the ground field: $(\kappa_\nu \otimes_k k') \otimes_{k'} k'^{1/p}$ is a subring of $\kappa_\nu \otimes_k k^{1/p^2}$, because $k'^{1/p} \subseteq k^{1/p^2}$ and $\kappa_\nu$ is flat over $k$, and $\kappa_\nu \otimes_k k^{1/p^2}$ is a domain by the criterion of MacLane. So $\kappa_{\nu'}$ is separable over $k'$.

3. Let $\theta$ be a primitive element of $k_2/k$, and let $f \in k[X]$ be its minimal polynomial. It is separable. Let $F^h$ be a henselization of $(F, \nu)$ inside a henselization of $(F_2, \nu_2)$, with valuation ring $\mathcal{O}^h$ and residue field $\kappa_\nu$. Let $g$ be the minimal polynomial of $\theta$ over $F^h$. It is a monic factor of $f$, and its coefficients are integral over $k$, so $g \in \mathcal{O}^h[X]$. The reduction $\bar g$ divides the reduction of $f$, which is $f$ itself, viewed in $\kappa_\nu[X]$. So $\bar g$ is separable. If $\bar g$ were a product of two monic factors of positive degree, these would be coprime, and Hensel's lemma would factor $g$ over $\mathcal{O}^h$. So $\bar g$ is irreducible, and the residue field of $F^h(\theta)$ contains $\kappa_\nu(\bar\theta)$, which is separable of degree $\deg g = [F^h(\theta) : F^h]$ over $\kappa_\nu$. By the fundamental inequality the residue field of $F^h(\theta)$ is $\kappa_\nu(\bar\theta)$. The field $F^h(\theta)$ is a henselization of $(F_2, \nu_2)$, with the same residue field as $\nu_2$. So $\kappa_{\nu_2} = \kappa_\nu(\bar\theta)$ is finite separable over $\kappa_\nu$. A finite separable extension of a separable extension is separable, so $\kappa_{\nu_2}$ is separable over $k$. Since $k_2/k$ is separable and algebraic, $k_2 = k(k_2^p)$, so $k_2^{1/p} = k_2(k^{1/p})$, and $k_2 \otimes_k k^{1/p} \to k_2^{1/p}$ is an isomorphism, because $k_2/k$ is separable. So $\kappa_{\nu_2} \otimes_{k_2} k_2^{1/p} = \kappa_{\nu_2} \otimes_k k^{1/p}$, and this ring is a domain. So $\kappa_{\nu_2}$ is separable over $k_2$.

4. Apply parts 2 and 3 at each step. In a tower as in the proof of Theorem 14.10.3, part 1, the step from $L_{l-1}$ to $L_l$ is of the form of part 2 over $L_{l-1}$, with $a_l \in L_{l-1} \setminus L_{l-1}^p$. $\square$

Part 2 is the case of Lemma 14.12.1, part 2, in which $\kappa_\nu/k$ is separable, together with the residue field after the step. Exercise 7 of Section 14.12 is the case of part 4 for a tower of steps of degree $p$. Theorem 14.12.14 uses part 4 to show that, on this class, $\mathrm{D}^{\mathrm{ins}}_n(p)$ is the existence of a uniformizing model over $k'$ that is stable under $D'$, and that regular and smooth centers are the same.

### Existential closedness after Knaf and Kuhlmann 2026

A recent preprint of Knaf and Kuhlmann [KK26] links local uniformization at a rational place to the model theory of large fields. We read the full text of the first version on arXiv (31 May 2026). We state their two results, the consequence for $\mathrm{G}(p)$, and the relation to the inseparable descent.

A field $K$ is *large* if each smooth curve over $K$ that has a $K$-rational point has infinitely many $K$-rational points. By [KK26, Section 2], following Pop, this holds if and only if, in each smooth $K$-variety $V$, the set $V(K)$ is empty or Zariski dense. For a field extension $L/K$, the field $K$ is *existentially closed* in $L$ if each existential sentence in the language of rings with parameters from $K$ that holds in $L$ also holds in $K$. A place of a function field $F/K$ is *rational* if it is the identity on $K$ and its residue field is $K$. In the language of this handbook, a rational place is a valuation $\nu$ of $F/K$ with $\kappa_\nu = K$. In [KK26] a rational place *admits local uniformization* if there is a model of $F/K$ (an integral separated $K$-scheme of finite type with function field $F$) on which its center is a regular point. This is the conclusion of local uniformization in the sense of Section 14.5 for the empty set $Z$ only.

The two results are these. We quote them from [KK26, Theorem 2 and Theorem 5], in our notation.

1. [KK26, Theorem 2] Take a large field $K$ and a function field $F/K$ which admits a rational place. Then there is a finite purely inseparable extension $K'/K$ such that $K''$ is existentially closed in the compositum $F.K''$ for every algebraic extension $K''/K'$.
2. [KK26, Theorem 5] For a function field $F$ over a large field $K$ the following conditions are equivalent: (1) there exists a rational place admitting local uniformization; (2) $K$ is existentially closed in $F$.

By [KK26], the implication from (1) to (2) was stated before in an earlier paper of Kuhlmann (Theorem 19 of the paper that [KK26] cites as Ku20), with a proof that has a gap, and [KK26] gives a new proof. For perfect $K$, the conclusion of result 1 holds with $K' = K$ [KK26, Theorem 1], which [KK26] cites from Theorem 17 of the same paper of Kuhlmann. The proof of result 1 takes a smooth affine model $V = \operatorname{Spec} A$ of $F/K$, which exists because a function field with a rational place is a regular extension [KK26, Lemma 9]. It uses that the perfect hull $K^{1/p^\infty}$ is large and that $K^{1/p^\infty}$ is existentially closed in $F.K^{1/p^\infty}$ by the perfect case. So $V$ has a point $q$ with values in $K^{1/p^\infty}$, and $K'$ is the residue field $A/\mathfrak{p}$ of its image $\mathfrak{p}$ in $V$. The proof of (1) implies (2) shrinks the model to its smooth locus, which contains the regular $K$-rational center, and uses that $K$ is large.

**Proposition 14.10.23 (a test from model theory).** Let $p$ be a prime and let $n \ge 0$.

1. If $\mathrm{LU}(p, n)$ holds, then each large field $K$ of characteristic $p$ is existentially closed in each function field $F/K$ of transcendence degree $n$ that has a rational place.
2. Let $K$ be a large field of characteristic $p$, and let $F/K$ be a function field of transcendence degree 4 with a rational place such that $K$ is not existentially closed in $F$. Then $\mathrm{LU}(p, 4)$ fails. If $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ holds, then $\mathrm{G}(p)$ fails. If $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ holds, then $\mathrm{D}^{\mathrm{ins}}_4(p)$ fails. Such a field $K$ is not perfect.

Status: a consequence of [KK26, Theorem 5], the implication from (1) to (2), and of [KK26, Theorem 1] for the last claim, with their status. [KK26] is a preprint (arXiv:2606.01310v1). We read the statements and the proofs in that version. The proofs use results of Pop, of Fried and Jarden, of Jarden and Roquette, and of Kuhlmann that [KK26] cites, and we did not read these [U for these inputs].

Lean: this statement is not in Lean.

*Proof.* 1. Let $\nu$ be a rational place of $F/K$. By $\mathrm{LU}(p, n)$ with $Z = \emptyset$, there is a uniformizing model $A$ over $K$ of $\nu$. Then $\operatorname{Spec} A$ is a model of $F/K$ in the sense of [KK26], and the center $\mathfrak{m}_\nu \cap A$ of $\nu$ is a regular point of it. So $\nu$ admits local uniformization in the sense of [KK26], and [KK26, Theorem 5], (1) implies (2), shows that $K$ is existentially closed in $F$.

2. By part 1 with $n = 4$, $\mathrm{LU}(p, 4)$ fails. By Definition 14.5.2, $\mathrm{G}(p)$ and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ give $\mathrm{LU}(p, 4)$, so $\mathrm{G}(p)$ fails if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ holds. By Theorem 14.10.3, part 1, $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ and $\mathrm{D}^{\mathrm{ins}}_4(p)$ give $\mathrm{LU}(p, 4)$, so $\mathrm{D}^{\mathrm{ins}}_4(p)$ fails if $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ holds. If $K$ were perfect, [KK26, Theorem 1] would show that $K$ is existentially closed in $F$. $\square$

So a failure of existential closedness over a large imperfect field in transcendence degree 4 would refute the inseparable half of $\mathrm{G}(p)$, given the perfect case. We know no such failure. Part 1 needs only the form of local uniformization with $Z = \emptyset$ at rational places, which is weaker than $\mathrm{LU}(p, n)$.

**Remark 14.10.24 (the field $K'$ and the inseparable descent).** Let $K$ be large, and let $\nu$ be a rational place of $F/K$.

1. Along the tower of the proof of Theorem 14.10.3, part 1, $\nu$ stays a rational place. Its residue field $K$ is separable over $K$, so by Lemma 14.10.22, part 4, each step is inert and the residue field after a step of degree $p$ is the new field of constants. By Corollary 14.12.9, part 3, and Theorem 14.12.14, the descent along each step is the existence of a uniformizing model over the larger field that is stable under the vector field $D'$ of the step. Volume 10, Theorem 7.4.8, writes out this reduction for rational places (note 32, Theorem 5.5), together with the Galois part.
2. The field $K'$ of [KK26, Theorem 2] has another origin. It is the residue field of a closed point of a smooth model $V$, the image of a point with values in $K^{1/p^\infty}$. Over each algebraic extension $K''$ of $K'$, the points of $V \times_K K''$ over this closed point are smooth and $K''$-rational, and the proof uses them to get dense $K''$-rational points. It does not give a uniformizing model at $\nu$ or at its extension to $F.K'$, and it does not descend a model along a step of degree $p$.
3. Assume that some rational place of $F/K$ admits local uniformization in the sense of [KK26]. Then the proof of [KK26, Theorem 5], run over each algebraic extension $K''$ of $K$, gives the conclusion of [KK26, Theorem 2] with $K' = K$. Here one uses that $K''$ is large (this is used in the proof of [KK26, Theorem 2], with a reference to Pop) and that a regular $K$-rational point stays smooth and rational after the base change to $K''$. So the extension $K'/K$ of [KK26, Theorem 2] is needed only when no rational place of $F/K$ admits local uniformization in this sense. By Proposition 14.10.23 this does not happen if $\mathrm{LU}(p, n)$ holds. We do not know a direct link between $[K' : K]$ and the length of the tower that Lemma 14.10.1 gives for $\nu$.

Status: a remark. Part 1 is proved by the cited results of this section and Section 14.12. Parts 2 and 3 read the proofs of [KK26, Theorems 2 and 5], with their status.

Lean: this statement is not in Lean.

### Exercises

1. Let $k$ be a finite field and $k_2$ a finite extension of $k$ of degree $m$ inside $\bar k$. Show that $k_2/k$ is a tower of cyclic extensions of prime degree. Deduce that, for finite fields $k$, part 2 of Theorem 14.10.3 needs $\mathrm{D}^{\mathrm{Gal}}_n(p)$ only for cyclic extensions of prime degree. Hint: the Galois group is cyclic of order $m$; use a chain of divisors of $m$ and the tower argument in the proof of part 1. Each field of the tower is finite, so it is perfect.
2. In Example 14.10.12, show that $k'[w] \cap F = k[x, y]$. Hint: $k'[w]$ is integral over $k[x, y]$, because $w^2 = x + \alpha$ and $\alpha^p = t$. A regular domain is normal, and $k[x, y]$ is regular by Lemma 3.71.2.
3. Let $E$ be a derivation of $F'$ with $E(F) = 0$, and assume that $E(x) = 1$ for some $x \in F'$. Show that $E^p = 0$ and that $F'$ has the basis $1, x, \dots, x^{p-1}$ over $F$. Hint: the proof of Proposition 14.10.10, part 2, and Lemma 14.10.6.
4. Let $k = \mathbb{F}_p(t)$, $F = k(x)$ and $\nu = \operatorname{ord}_x$. Show that $\bar t \notin \kappa_\nu^p$, so that Proposition 14.10.11 applies, and that $\mathcal{O}_{\nu'} = k'[x]_{(x)}$ with $k' = k(t^{1/p})$. Show that $k'[x]$ is stable under $D'$, and find the model that Proposition 14.10.8 gives.
5. In Proposition 14.10.4, let $\sigma \in H$ and let $A_2$ be a uniformizing model over $k_2$ for $Z$ of $\nu_2$. Show that $\sigma(A_2)$ is a uniformizing model over $k_2$ for $Z$ of $\nu_2 \circ \sigma^{-1}$. Show that the group of the $\sigma \in H$ with $\nu_2 \circ \sigma = \nu_2$ acts faithfully on $\kappa_{\nu_2}$. Hint: $\sigma$ fixes $Z \subseteq F$; use part 2.
6. Let $p \ne 2$. Show that $k[x, y]$ is a finite module over $C = k[x^2, xy, y^2]$, that only one maximal ideal of $k[x, y]$ lies over the vertex $\mathfrak{n} = (x^2, xy, y^2)$, and that the localization of $k[x, y]$ at the origin is not flat over $C_{\mathfrak{n}}$. Deduce from Lemma 14.10.7 a second proof that $C_{\mathfrak{n}}$ is not regular (Example 14.5.22). Hint: the generic rank is 2, and $k[x, y]/(x^2, xy, y^2)$ has dimension 3 over $k$.
7. Show that each instance of $\mathrm{D}^{\mathrm{ins}}_4(p)$ and of $\mathrm{D}^{\mathrm{Gal}}_4(p)$ with $d \ge 1$ holds. Hint: Corollary 13.5.7.

### What this section does not prove

- It does not prove $\mathrm{G}(p)$ for any prime $p$, and it does not prove either of its two layers.
- It does not prove $\mathrm{D}^{\mathrm{ins}}_4(p)$, $\mathrm{D}^{\mathrm{Gal}}_4(p)$, $\mathrm{D}^{\mathrm{sep}}_4(p)$, or the reduced forms of Corollary 14.10.20.
- It does not prove a converse of Proposition 14.10.10, part 2, for an instance. At one model the converse holds (Proposition 14.12.5). We do not know that, when $\nu$ has local uniformization over $k$, there is a regular model over $k'$ on which a scaled vector field is nonsingular at the center, or on which the model is flat over its ring of constants. For the monogenic steps of Section 14.12 such a model exists (Theorem 14.12.8, part 3).
- It does not show that $\mathrm{D}^{\mathrm{ins}}_4(p)$ is easier than the descent $\mathrm{D}_4$ of Proposition 13.11.9, or that $\mathrm{D}^{\mathrm{Gal}}_4(p)$ is easier than $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_4(p)$.
- It gives no method to make an $H$-stable model or a $D'$-stable model regular at the center.
- Lemma 14.10.7 does not apply to an alteration that is not finite at the center, and the section does not treat that case.
- It does not prove the theorems of [KK26]. It uses their statements, read in the first arXiv version, and it does not decide whether a large imperfect field can fail to be existentially closed in a function field of transcendence degree 4 with a rational place.

### Status

- Definition 14.10.2 is a definition. For $n = 4$ we know no proof of $\mathrm{D}^{\mathrm{ins}}_4(p)$, $\mathrm{D}^{\mathrm{Gal}}_4(p)$ or their reduced forms, for any prime $p$.
- Lemmas 14.10.1, 14.10.6, 14.10.7 and 14.10.9, Theorem 14.10.3 and Propositions 14.10.4, 14.10.8, 14.10.10 and 14.10.11 are elementary, given the classical results they cite. They are proved here in full. Lemma 14.10.6 is a case of the classical descent theory for purely inseparable extensions, and parts 1 and 2 of Proposition 14.10.4 are classical. We do not claim any of them as new.
- Proposition 14.10.16 is a consequence of [KK09, Theorem 1.2], with its status.
- Corollary 14.10.20 is a consequence of Theorem 14.10.3 and Proposition 13.11.8, with the status of the cited input of Proposition 13.11.8.
- Lemma 14.10.22 is elementary. It is proved here in full.
- Proposition 14.10.23 is a consequence of [KK26, Theorems 1 and 5], with their status. [KK26] is a preprint. Remark 14.10.24 adds no claim beyond the cited results.
- Examples 14.10.12 and 14.10.13 are elementary. Remarks 14.10.5, 14.10.14, 14.10.15, 14.10.17, 14.10.18, 14.10.19 and 14.10.21 add no claim beyond the cited results and the results of this section.
- Definition 14.10.2, one direction of Theorem 14.10.3, part 3, and Proposition 14.10.11, parts 1 and 2, are in Lean, with the names given at each statement. Lemma 14.10.22, part 2, is in Lean for the claim $\bar a \notin \kappa_\nu^p$ (`Singularity.T0InseparableDescent.inert_of_isSeparable`), and the rest of Lemma 14.10.22 is planned in tamnd/singularity-lean#1291. The other statements of this section are not in Lean.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Cited through Theorem 13.7.8, in Remark 14.10.17.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.2, in Proposition 14.10.16; Corollary 1.3 and Theorem 1.5, in Remark 14.10.17.
- [KK26] H. Knaf and F.-V. Kuhlmann, Large imperfect fields are existentially closed in function fields after finite constant extension, arXiv:2606.01310v1 (31 May 2026), preprint. Used: Theorems 1, 2 and 5, and the definitions of Section 2, in Proposition 14.10.23 and Remark 14.10.24. We read the full text of this version.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Cited through Theorem 13.7.8, in Remark 14.10.17 and Example 14.10.13.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Cited in Remark 14.10.15.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Theorem 1.1, through Theorem 13.6.6; Theorem 1.5, as recorded in Remark 3.71.11, in Remark 14.10.15.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: Theorem 1.3.2, through Theorem 2.7.15 and Proposition 13.11.9, in Remark 14.10.14.
- [Tem17] M. Temkin, Tame distillation and desingularization by p-alterations, Ann. of Math. 186 (2017). Cited through Theorem 2.3.10, in Remark 14.10.19.
- [dJ96] A. J. de Jong, Smoothness, semi-stability and alterations, Publ. Math. IHES 83 (1996). Cited through Theorem 2.3.8, in Remark 14.10.19.
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Travaux de Gabber sur l'uniformisation locale et la cohomologie étale des schémas quasi-excellents, Astérisque 363-364 (2014). Cited through Theorem 2.3.9, in Remark 14.10.19.
- [RG71] M. Raynaud and L. Gruson, Critères de platitude et de projectivité, Invent. Math. 13 (1971). Cited in Remark 14.10.19 for the flattening by blowing up.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 23.7 (i), the descent of regularity along a flat local homomorphism, in Lemmas 14.10.1 and 14.10.7 and Propositions 14.10.8 and 14.10.10; Theorem 23.7 (ii), the ascent of regularity along a flat local homomorphism with a regular closed fibre, in Proposition 14.10.4; Theorem 23.1, the flatness criterion for a Cohen-Macaulay ring over a regular ring, in Lemma 14.10.7 and Proposition 14.10.10; the theorems of Cohen-Seidenberg in Section 9, in Lemmas 14.10.7 and 14.10.9; Section 26, separable field extensions and the criterion of MacLane, in Lemma 14.10.22.
