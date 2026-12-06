---
title: "The Galois descent"
nodes: [SG0000001H]
sources: [Mat, EP, KN13]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The Galois descent

Corollary 14.10.20 reduces the step $\mathrm{G}(p)$ to two descents for the valuations of reduced type. Section 14.12 studies the first descent, along a $p$-th root of a constant. This section studies the second descent, $\mathrm{D}^{\mathrm{Gal}}_4(p)$ and its reduced form $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$: the descent of local uniformization along a finite Galois extension $k_2/k$ of a perfect field. Proposition 14.10.4 shows that the group $H = \operatorname{Gal}(k_2/k)$ acts with trivial inertia. So the descent has no quotient singularity, and the difficulty is of another kind. Remark 14.10.5 calls it a problem of the type of patching for the finitely many extensions of $\nu$ to $F_2 = F[k_2]$. This section makes that remark more exact.

The main tool is the decomposition group $H_{\nu_2}$ of the chosen extension $\nu_2$. Proposition 14.13.3 computes it from the residue field: it is the group of $k_2$ over the field $k_{\mathrm{dec}}$ of the elements of $k_2$ whose residues lie in $\kappa_\nu$. Proposition 14.13.10 splits each instance of the descent into two instances: an inert instance, where $\nu$ has exactly one extension, and a split instance, where the residue field does not grow. Theorem 14.13.6 is a descent criterion. A blow-up of the model over $k_2$ descends to $k$ if its ideal is stable under $H_{\nu_2}$ and is not contained in the centers of the conjugates of $\nu_2$. So the split directions of $H$ cost only an isolation condition, and the inert directions cost only equivariance. Neither condition is known to hold in transcendence degree 4, and $\mathrm{D}^{\mathrm{Gal}}_4(p)$ stays open. Definition 14.13.15 and Question 14.13.17 state the open core in its smallest form. The last subsection shows that ramification theory gives nothing here (Proposition 14.13.18), that the inert half is equivariant local uniformization and nothing more (Proposition 14.13.19), and that for a solvable group the inert half reduces to groups of prime order (Proposition 14.13.20). Question 14.13.22 asks for the step that would remove the solvable hypothesis.

### Setting

We keep the setting of Sections 14.5 and 14.10. The prime $p$ is fixed, $k$ is a perfect field of characteristic $p$, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$. The field $k_2$ is a finite Galois extension of $k$ inside $\bar k$, with group $H$. We put $F_2 = F[k_2]$, and $\nu_2$ is an extension of $\nu$ to $F_2$. For a subring $R$ of a field and a valuation $\mu$ of that field with $R \subseteq \mathcal{O}_\mu$, the *center* of $\mu$ on $R$ is the prime ideal $\mathfrak{m}_\mu \cap R$.

An *affine model of $\nu$ over $k$* is a finitely generated $k$-algebra $A$ with $\operatorname{Frac} A = F$ and $A \subseteq \mathcal{O}_\nu$. A uniformizing model for $Z$ (Section 14.5) is an affine model that contains $Z$ and is regular at its center. For an affine model $A$ we write $x$ for the center of $\nu$ on $A$, $A_2 = A[k_2] \subseteq F_2$, and $x_2$ for the center of $\nu_2$ on $A_2$.

An *instance* of $\mathrm{D}^{\mathrm{Gal}}_n(p)$ is a tuple $(k, k_2, F, \nu, \nu_2, Z)$ as in Definition 14.10.2, part 2. The instance *holds* if the existence of a uniformizing model over $k_2$ for $Z$ of $\nu_2$ implies the existence of a uniformizing model over $k$ for $Z$ of $\nu$.

**Lemma 14.13.1 (the constants of $F$).** Let $(k, k_2, F, \nu, \nu_2, Z)$ be an instance of $\mathrm{D}^{\mathrm{Gal}}_n(p)$, and let $k_F$ be the algebraic closure of $k$ in $F$. Put $L = k_2 k_F \subseteq \bar k$. Then $k_F$ is perfect and algebraically closed in $F$, $L/k_F$ is a finite Galois extension, and $F[L] = F_2$. If the instance $(k_F, L, F, \nu, \nu_2, Z)$ holds, then the instance $(k, k_2, F, \nu, \nu_2, Z)$ holds. So $\mathrm{D}^{\mathrm{Gal}}_n(p)$ holds if and only if it holds for the instances in which $k$ is algebraically closed in $F$.

Status: elementary, given Corollary 14.5.8 and [Mat, Theorems 9.3 and 23.7].

Lean: this statement is not in Lean.

*Proof.* By Corollary 14.5.8, $k_F$ is a finite extension of $k$ and is algebraically closed in $F$. A finite extension of a perfect field is perfect. If $k_2$ is the splitting field over $k$ of a separable polynomial $P$, then $L$ is the splitting field of $P$ over $k_F$, so $L/k_F$ is finite and Galois. Since $k_F \subseteq F$, we have $F[L] = F[k_2] = F_2$.

Let $A$ be a uniformizing model over $k_2$ for $Z$ of $\nu_2$, with center $\mathfrak{q}$. Put $A_L = A[L] \subseteq F_2$. It is a finitely generated $L$-algebra with $\operatorname{Frac} A_L = F_2$ and $Z \subseteq A_L$, and $A_L \subseteq \mathcal{O}_{\nu_2}$, because $L$ is integral over $k$. The map $\pi \colon A \otimes_{k_2} L \to A_L$ is onto. Its kernel $P$ is a prime ideal, because $A_L$ is a domain, and $P$ is a minimal prime ideal: $A \otimes_{k_2} L$ is integral over $A$, a prime ideal inside $P$ also meets $A$ in $0$, and prime ideals over the same prime ideal are incomparable [Mat, Theorem 9.3]. Let $\mathfrak{q}_L$ be the center of $\nu_2$ on $A_L$, and let $Q = \pi^{-1}(\mathfrak{q}_L)$. The map $A_{\mathfrak{q}} \to (A \otimes_{k_2} L)_Q$ is flat and local, and its closed fibre is a localization of $\kappa(\mathfrak{q}) \otimes_{k_2} L$, which is a finite product of fields, because $L/k_2$ is finite and separable. By [Mat, Theorem 23.7 (ii)], $(A \otimes_{k_2} L)_Q$ is regular. A regular local ring is a domain, so its only minimal prime ideal is $0$, and $P (A \otimes_{k_2} L)_Q = 0$. So $(A_L)_{\mathfrak{q}_L} = (A \otimes_{k_2} L)_Q$ is regular, and $A_L$ is a uniformizing model over $L$ for $Z$ of $\nu_2$.

If the instance over $k_F$ holds, it gives a uniformizing model $B$ over $k_F$ for $Z$ of $\nu$. Since $k_F$ is finite over $k$, $B$ is a finitely generated $k$-algebra, so it is a uniformizing model over $k$ for $Z$. $\square$

From now on we assume that $k$ is algebraically closed in $F$. By Proposition 14.5.16, the map $F \otimes_k k_2 \to F_2$ is an isomorphism, restriction to $k_2$ identifies $\operatorname{Gal}(F_2/F)$ with $H$, and $H$ acts on $F_2$ through the second factor.

### The decomposition group

**Definition 14.13.2 (decomposition group and decomposition field).** The *decomposition group* of $\nu_2$ is $H_{\nu_2} = \{\sigma \in H : \sigma(\mathcal{O}_{\nu_2}) = \mathcal{O}_{\nu_2}\}$. The *decomposition field* of $\nu_2$ is the set $k_{\mathrm{dec}}$ of the $\lambda \in k_2$ for which there is an $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu_2}$. We put $F_{\mathrm{dec}} = F[k_{\mathrm{dec}}]$ and $\nu_{\mathrm{dec}} = \nu_2|_{F_{\mathrm{dec}}}$.

Status: definition.

The field $k_2$ lies in $\mathcal{O}_{\nu_2}$, because it is integral over $k$, and $k_2 \cap \mathfrak{m}_{\nu_2} = 0$, because each nonzero element of $k_2$ has an inverse in $k_2$. So the residue map is an injective homomorphism $k_2 \to \kappa_{\nu_2}$. We write $\operatorname{res}(\lambda)$ for the residue of $\lambda$ and $\operatorname{res}(k_2)$ for the image of $k_2$. The set $k_{\mathrm{dec}}$ is the inverse image of the subfield $\kappa_\nu$ of $\kappa_{\nu_2}$, so it is a field with $k \subseteq k_{\mathrm{dec}} \subseteq k_2$. For $\sigma \in H$, the ring $\sigma(\mathcal{O}_{\nu_2})$ is the valuation ring of the valuation $\nu_2 \circ \sigma^{-1}$, and $\sigma(\mathcal{O}_{\nu_2}) \cap F = \sigma(\mathcal{O}_{\nu_2} \cap F) = \mathcal{O}_\nu$, because $\sigma$ fixes $F$. So $\nu_2 \circ \sigma^{-1}$ extends $\nu$. We call these valuations the *conjugates* of $\nu_2$.

**Proposition 14.13.3 (the decomposition group).** Assume that $k$ is algebraically closed in $F$.

1. $H_{\nu_2} = \operatorname{Gal}(k_2/k_{\mathrm{dec}})$.
2. The value groups of $\nu_2$ and $\nu$ are equal. The residue field $\kappa_{\nu_2}$ is generated over $\kappa_\nu$ by $\operatorname{res}(k_2)$, and $[\kappa_{\nu_2} : \kappa_\nu] = [k_2 : k_{\mathrm{dec}}] = |H_{\nu_2}|$. The extension $\kappa_{\nu_2}/\kappa_\nu$ is Galois, and the action of $H_{\nu_2}$ on $\kappa_{\nu_2}$ gives an isomorphism $H_{\nu_2} \to \operatorname{Gal}(\kappa_{\nu_2}/\kappa_\nu)$.
3. The extensions of $\nu$ to $F_2$ are the conjugates of $\nu_2$. Two conjugates $\nu_2 \circ \sigma^{-1}$ and $\nu_2 \circ \tau^{-1}$ are equal if and only if $\sigma H_{\nu_2} = \tau H_{\nu_2}$. So $\nu$ has exactly $[k_{\mathrm{dec}} : k]$ extensions to $F_2$.
4. The map $F_{\mathrm{dec}} \otimes_{k_{\mathrm{dec}}} k_2 \to F_2$ is an isomorphism, and $\operatorname{Gal}(F_2/F_{\mathrm{dec}})$ is $H_{\nu_2}$. The valuation $\nu_2$ is the only extension of $\nu_{\mathrm{dec}}$ to $F_2$. The value group of $\nu_{\mathrm{dec}}$ is the value group of $\nu$, and $\kappa_{\nu_{\mathrm{dec}}} = \kappa_\nu$.
5. $\nu$ has exactly one extension to $F_2$ if and only if $k_{\mathrm{dec}} = k$, if and only if $H_{\nu_2} = H$. $\nu$ has exactly $[k_2 : k]$ extensions if and only if $k_{\mathrm{dec}} = k_2$, if and only if $\operatorname{res}(k_2) \subseteq \kappa_\nu$, if and only if $H_{\nu_2} = 1$.

Status: elementary, given the fundamental inequality [EP, Section 3.3]. Parts 1 to 3 are the classical theory of the decomposition group in a new form; part 3 also follows from the conjugacy of extensions [EP, Theorem 3.2.15]. We give a proof that uses only the fundamental inequality.

Lean: step 1 of the proof, the inclusion $H_{\nu_2} \subseteq \operatorname{Gal}(k_2/k_{\mathrm{dec}})$, is `Singularity.T0GaloisDescent.fix_of_mem_decField` (tamnd/singularity-lean#1126). The field $k_{\mathrm{dec}}$ of Definition 14.13.2 is `Singularity.T0GaloisDescent.decField`, with $k \subseteq k_{\mathrm{dec}} \subseteq k_2$ in `inf_le_decField` and `decField_le`. In the Lean form, $F$, $k_2$ and $\mathcal{O}_{\nu_2}$ are a subfield, a subfield and a valuation ring of $F_2$, and $\sigma \in H_{\nu_2}$ is the hypothesis $\sigma(b) \in \mathcal{O}_{\nu_2} \Leftrightarrow b \in \mathcal{O}_{\nu_2}$. Steps 2 to 4 and parts 1 to 5 are not in Lean, because they use the fundamental inequality.

*Proof.* Step 1. Let $\sigma \in H_{\nu_2}$ and $\lambda \in k_{\mathrm{dec}}$, with $a \in \mathcal{O}_\nu$ and $\lambda - a \in \mathfrak{m}_{\nu_2}$. Then $\sigma(\mathfrak{m}_{\nu_2}) = \mathfrak{m}_{\nu_2}$ and $\sigma(a) = a$, so $\sigma(\lambda) - a \in \mathfrak{m}_{\nu_2}$, and $\sigma(\lambda) - \lambda \in \mathfrak{m}_{\nu_2} \cap k_2 = 0$. So $H_{\nu_2} \subseteq \operatorname{Gal}(k_2/k_{\mathrm{dec}})$, and $|H_{\nu_2}| \le [k_2 : k_{\mathrm{dec}}]$.

Step 2. The field $\operatorname{res}(k_2)$ is isomorphic to $k_2$ over $k$, so it is the splitting field over $k$ of a separable polynomial $P \in k[X]$. Let $M$ be the subfield of $\kappa_{\nu_2}$ that $\kappa_\nu$ and $\operatorname{res}(k_2)$ generate. Then $M$ is the splitting field of $P$ over $\kappa_\nu$, so $M/\kappa_\nu$ is Galois. Restriction gives an injective homomorphism $\operatorname{Gal}(M/\kappa_\nu) \to \operatorname{Gal}(\operatorname{res}(k_2)/k)$, because $\operatorname{res}(k_2)$ generates $M$ over $\kappa_\nu$. An element of $\operatorname{res}(k_2)$ that is fixed by the image is fixed by $\operatorname{Gal}(M/\kappa_\nu)$, so it lies in $\operatorname{res}(k_2) \cap \kappa_\nu$, which is the image of $k_{\mathrm{dec}}$. So the image is $\operatorname{Gal}(\operatorname{res}(k_2)/\operatorname{res}(k_{\mathrm{dec}}))$, and $[M : \kappa_\nu] = [k_2 : k_{\mathrm{dec}}]$.

Step 3. For $\sigma \in H$, the map $\sigma$ is an isomorphism from $\mathcal{O}_{\nu_2}$ onto $\sigma(\mathcal{O}_{\nu_2})$ that fixes $\mathcal{O}_\nu$. So all the conjugates have the same ramification index $e = (\Gamma_{\nu_2} : \Gamma_\nu)$ and the same residue degree $f = [\kappa_{\nu_2} : \kappa_\nu]$. By the definition of $H_{\nu_2}$, the conjugates $\nu_2 \circ \sigma^{-1}$ and $\nu_2 \circ \tau^{-1}$ have the same valuation ring if and only if $\tau^{-1}\sigma \in H_{\nu_2}$. So there are exactly $[H : H_{\nu_2}]$ distinct conjugates. The fundamental inequality for the extension $F_2/F$ of degree $|H|$ gives $[H : H_{\nu_2}] \cdot e f \le |H|$. So $e f \le |H_{\nu_2}| \le [k_2 : k_{\mathrm{dec}}] = [M : \kappa_\nu] \le f$. So $e = 1$, $f = [k_2 : k_{\mathrm{dec}}] = |H_{\nu_2}|$, $\kappa_{\nu_2} = M$, and $H_{\nu_2} = \operatorname{Gal}(k_2/k_{\mathrm{dec}})$, because the two groups have the same order. This proves part 1 and the first claims of part 2. The conjugates give the sum $[H : H_{\nu_2}] \cdot |H_{\nu_2}| = |H|$ in the fundamental inequality, so there is no other extension. This proves part 3. For part 2, the group $H_{\nu_2}$ acts on $\kappa_{\nu_2}$ and fixes $\kappa_\nu$. If $\sigma \in H_{\nu_2}$ acts as the identity on $\kappa_{\nu_2}$, then $\sigma(\lambda) - \lambda \in \mathfrak{m}_{\nu_2} \cap k_2 = 0$ for each $\lambda \in k_2$, so $\sigma = 1$. So $H_{\nu_2} \to \operatorname{Gal}(\kappa_{\nu_2}/\kappa_\nu)$ is injective, and it is onto, because both groups have order $f$.

Step 4. The map $F \otimes_k k_{\mathrm{dec}} \to F \otimes_k k_2 \cong F_2$ is injective, with image $F_{\mathrm{dec}}$. So $[F_{\mathrm{dec}} : F] = [k_{\mathrm{dec}} : k]$ and $[F_2 : F_{\mathrm{dec}}] = [k_2 : k_{\mathrm{dec}}]$. The map $F_{\mathrm{dec}} \otimes_{k_{\mathrm{dec}}} k_2 \to F_2$ is onto, because its image contains $F$ and $k_2$, and both sides have dimension $[k_2 : k_{\mathrm{dec}}]$ over $F_{\mathrm{dec}}$. So it is an isomorphism, and restriction identifies $\operatorname{Gal}(F_2/F_{\mathrm{dec}})$ with $\operatorname{Gal}(k_2/k_{\mathrm{dec}}) = H_{\nu_2}$. Steps 1 to 3 use only the isomorphism $F \otimes_k k_2 \cong F_2$, so they apply to $k_{\mathrm{dec}}$, $F_{\mathrm{dec}}$, $\nu_{\mathrm{dec}}$ and $\nu_2$ in place of $k$, $F$, $\nu$ and $\nu_2$. The decomposition group of $\nu_2$ in $H_{\nu_2}$ is all of $H_{\nu_2}$, so its decomposition field is $k_{\mathrm{dec}}$. Part 3 gives exactly one extension of $\nu_{\mathrm{dec}}$, and part 2 gives $[\kappa_{\nu_2} : \kappa_{\nu_{\mathrm{dec}}}] = [k_2 : k_{\mathrm{dec}}] = [\kappa_{\nu_2} : \kappa_\nu]$. Since $\kappa_\nu \subseteq \kappa_{\nu_{\mathrm{dec}}} \subseteq \kappa_{\nu_2}$, we get $\kappa_{\nu_{\mathrm{dec}}} = \kappa_\nu$. The value groups satisfy $\Gamma_\nu \subseteq \Gamma_{\nu_{\mathrm{dec}}} \subseteq \Gamma_{\nu_2} = \Gamma_\nu$.

Part 5 follows from parts 1 and 3. $\square$

So the extensions of the constants are unramified in the strongest sense: the value group does not change, and the residue extension is Galois with the decomposition group as its group. The rank, the rational rank $r$ and the number $d$ do not change from $\nu$ to $\nu_{\mathrm{dec}}$ and $\nu_2$. Proposition 14.13.18 adds that the defect is $1$ and that all ramification groups are trivial.

### Models over $k_2$

**Lemma 14.13.4 (the points over the center).** Assume that $k$ is algebraically closed in $F$. Let $A$ be an affine model of $\nu$ over $k$.

1. The map $A \otimes_k k_2 \to A_2$ is an isomorphism, $A_2$ is stable under $H$, and $A_2^H = A$. For each $\sigma \in H$, $A_2$ is an affine model over $k_2$ of $\nu_2 \circ \sigma^{-1}$, with center $\sigma(x_2)$.
2. The prime ideals of $A_2$ over $x$ are pairwise incomparable.
3. Let $y_2$ be a prime ideal of $A_2$ over $x$. Then $A_x$ is regular if and only if $(A_2)_{y_2}$ is regular.
4. Assume condition (C): the image of $k_{\mathrm{dec}}$ in $\kappa(x_2)$ lies in the image of $\kappa(x)$. Then $\sigma(x_2) \ne x_2$ for each $\sigma \in H \setminus H_{\nu_2}$.
5. There is an $a \in \mathcal{O}_\nu$ such that the affine model $A[a]$ satisfies (C). If $A$ satisfies (C), then each affine model $A' \supseteq A$ of $\nu$ over $k$ satisfies (C).

Status: elementary, given Lemma 14.5.15 and [Mat, Theorems 9.3 and 23.7].

Lean: part 4 is `Singularity.T0GaloisDescent.center_ne_of_not_mem_decomposition` (tamnd/singularity-lean#1126), with the main step in `Singularity.T0GaloisDescent.fix_of_residueInBase`. The Lean form takes the inclusion $\operatorname{Gal}(k_2/k_{\mathrm{dec}}) \subseteq H_{\nu_2}$ of Proposition 14.13.3, part 1, as a hypothesis. It states (C) for each $\lambda \in k_{\mathrm{dec}}$ in the form $\lambda s - b \in x_2$ with $b, s \in A_2 \cap F$ and $s \notin x_2$, which (C) implies. Its conclusion is that $\sigma$ does not map $x_2$ into $x_2$. Parts 1, 2, 3 and 5 are not in Lean.

*Proof.* 1. The first two claims are Proposition 14.10.4, part 3. By Lemma 14.5.15, $A_2^H = (A \otimes_k k_2)^H = A$. Since $\sigma(A_2) = A_2$ and $A_2 \subseteq \mathcal{O}_{\nu_2}$, we get $A_2 \subseteq \sigma(\mathcal{O}_{\nu_2})$, and the center of $\nu_2 \circ \sigma^{-1}$ is $\sigma(\mathfrak{m}_{\nu_2}) \cap A_2 = \sigma(x_2)$.

2. $A_2$ is integral over $A$, because it is generated by $k_2$. This is incomparability [Mat, Theorem 9.3].

3. $A_2$ is a free $A$-module, so $A_x \to (A_2)_{y_2}$ is flat and local. Its closed fibre is a localization of $\kappa(x) \otimes_k k_2$, which is a finite product of fields, because $k_2/k$ is separable (proof of Proposition 14.10.4, part 3). So the fibre is a field. [Mat, Theorem 23.7] gives both directions.

4. Let $\sigma \in H$ with $\sigma(x_2) = x_2$. Then $\sigma$ acts on $(A_2)_{x_2}$ and maps $x_2 (A_2)_{x_2}$ to itself, and it fixes $A_x$. Let $\lambda \in k_{\mathrm{dec}}$. By (C) there is $a \in A_x$ with $\lambda - a \in x_2 (A_2)_{x_2}$. Then $\sigma(\lambda) - a \in x_2 (A_2)_{x_2}$, so $\sigma(\lambda) - \lambda \in x_2 (A_2)_{x_2} \cap k_2 = 0$. So $\sigma \in \operatorname{Gal}(k_2/k_{\mathrm{dec}}) = H_{\nu_2}$ by Proposition 14.13.3, part 1.

5. Write $k_{\mathrm{dec}} = k(\theta)$. By definition there is $a \in \mathcal{O}_\nu$ with $\theta - a \in \mathfrak{m}_{\nu_2}$. On $A[a][k_2]$ the element $\theta - a$ lies in the center of $\nu_2$, so the image of $\theta$ in the residue field of that center is the image of $a$. The image of $k_{\mathrm{dec}} = k[\theta]$ is then the image of $k[a]$. If $A \subseteq A'$, the residue fields of the centers of $\nu$ and $\nu_2$ on $A$ and $A_2$ map into those on $A'$ and $A'_2$, compatibly, so (C) passes to $A'$. $\square$

So under (C) the centers of the conjugates of $\nu_2$ on $A_2$ are $[k_{\mathrm{dec}} : k]$ distinct points of the fibre over $x$, and no one of them specializes to another. If $d = 0$, then $x$ is a closed point, and these centers are distinct closed points. Example 14.13.12 shows that (C) can fail, and that then two conjugates have the same center.

**Lemma 14.13.5 (charts along a valuation).** Let $R$ be a domain with fraction field $K$, let $\mu$ be a valuation of $K$ with $R \subseteq \mathcal{O}_\mu$, and let $I \subseteq R$ be a nonzero finitely generated ideal.

1. There is an $f \in I$ with $\mu(f) \le \mu(g)$ for each $g \in I$. We call such an $f$ *$\mu$-minimal* in $I$. Then the chart $R[I/f]$, the subring of $K$ generated by $R$ and the $g/f$ with $g \in I$, lies in $\mathcal{O}_\mu$.
2. Let $C_1 \subseteq C_2 \subseteq \mathcal{O}_\mu$ be subrings, let $c_i$ be the center of $\mu$ on $C_i$, and assume $C_2 \subseteq (C_1)_{c_1}$. Then $(C_2)_{c_2} = (C_1)_{c_1}$.
3. For two $\mu$-minimal elements $f_1$, $f_2$ of $I$, the local rings of $R[I/f_1]$ and $R[I/f_2]$ at the centers of $\mu$ are equal. We write $\mathcal{O}(R, I, \mu)$ for this ring, the local ring at the center of $\mu$ of the blow-up of $\operatorname{Spec} R$ along $I$.
4. Let $I_1, \dots, I_m$ be nonzero finitely generated ideals, and let $f_j$ be $\mu$-minimal in $I_j$. Then $f_1 \cdots f_m$ is $\mu$-minimal in $I_1 \cdots I_m$, and $R[I_1 \cdots I_m/(f_1 \cdots f_m)]$ is the ring generated by the rings $R[I_j/f_j]$.
5. Let $B = R[b_1, \dots, b_m] \subseteq \mathcal{O}_\mu$, and let $h \in R$ be nonzero with $h b_i \in R$ for each $i$. Put $I = (h, h b_1, \dots, h b_m)$. Then $h$ is $\mu$-minimal in $I$, and $R[I/h] = B$.

Status: elementary.

Lean: parts 1, 2 and 4 are in `Singularity.T0GaloisDescent` (tamnd/singularity-lean#1126). Part 1 is `exists_isMinimal` and `chart_le_integer`. Part 2 is `centerLocalization_eq_of_le`, where `centerLocalization v C` is the ring of the fractions $a/s$ with $a, s \in C$ and $\mu(s) = 0$, the local ring at the center when $C \subseteq \mathcal{O}_\mu$; the Lean form does not need $C_2 \subseteq \mathcal{O}_\mu$. Part 4 is `isMinimal_prod` and `chart_prod`, for a finite family of ideals; the chart is the ring that $R$ and the rings $R[I_j/f_j]$ generate, and the Lean form needs only $f_j \in I_j$ and $f_j \ne 0$. Parts 3 and 5 are not in Lean.

*Proof.* 1. Let $g_1, \dots, g_t$ generate $I$, and let $f$ be a $g_j$ of least value. Each $g \in I$ is $\sum r_j g_j$ with $r_j \in R \subseteq \mathcal{O}_\mu$, so $\mu(g) \ge \mu(f)$, and $g/f \in \mathcal{O}_\mu$.

2. The maximal ideal of $(C_1)_{c_1}$ is $c_1 (C_1)_{c_1}$, and it lies in $\mathfrak{m}_\mu$. So an element of $(C_1)_{c_1}$ is a unit there if and only if it is a unit of $\mathcal{O}_\mu$. Each element of $C_2 \setminus c_2$ is a unit of $\mathcal{O}_\mu$ and lies in $(C_1)_{c_1}$, so it is a unit of $(C_1)_{c_1}$, and $(C_2)_{c_2} \subseteq (C_1)_{c_1}$. Conversely $C_1 \subseteq C_2$, and $C_1 \setminus c_1 \subseteq C_2 \setminus c_2$, so $(C_1)_{c_1} \subseteq (C_2)_{c_2}$.

3. Put $C = R[I/f_1, I/f_2]$. The element $f_1/f_2$ lies in $R[I/f_2]$ and has value $0$. So it is a unit of the local ring of $R[I/f_2]$ at the center of $\mu$, as in the proof of part 2, and $g/f_1 = (g/f_2)(f_2/f_1)$ lies in that local ring for each $g \in I$. So part 2 applies to $R[I/f_2] \subseteq C$, and by symmetry to $R[I/f_1] \subseteq C$. Both local rings are equal to the local ring of $C$.

4. The products $g_1 \cdots g_m$ with $g_j \in I_j$ generate $I_1 \cdots I_m$, and $\mu(g_1 \cdots g_m) \ge \mu(f_1 \cdots f_m)$. So, as in part 1, $f_1 \cdots f_m$ is $\mu$-minimal. The element $(g_1 \cdots g_m)/(f_1 \cdots f_m)$ is the product of the $g_j/f_j$, and conversely $g_1/f_1 = (g_1 f_2 \cdots f_m)/(f_1 \cdots f_m)$.

5. We have $\mu(h b_i) = \mu(h) + \mu(b_i) \ge \mu(h)$, so $h$ is $\mu$-minimal, as in part 1. The ring $R[I/h]$ is generated over $R$ by $h/h = 1$ and the $h b_i/h = b_i$. $\square$

Part 5 shows that each affine model $B \supseteq A$ of a valuation is a chart of a blow-up of $\operatorname{Spec} A$ at a minimal element.

### The descent criterion

**Theorem 14.13.6 (the descent criterion).** Assume that $k$ is algebraically closed in $F$. Let $A$ be an affine model of $\nu$ over $k$. Let $I_2 \subseteq A_2$ be a nonzero ideal with two properties.

(a) Equivariance: $\tau(I_2) = I_2$ for each $\tau \in H_{\nu_2}$.

(b) Isolation: $I_2 \not\subseteq \sigma(x_2)$ for each $\sigma \in H \setminus H_{\nu_2}$.

Then there are a nonzero ideal $I$ of $A$ and a $\nu$-minimal $f \in I$ such that $B = A[I/f]$ is an affine model of $\nu$ over $k$ with $A \subseteq B$, and such that the local ring of $B[k_2]$ at the center of $\nu_2$ is $\mathcal{O}(A_2, I_2, \nu_2)$. If $\mathcal{O}(A_2, I_2, \nu_2)$ is regular, then $B$ is regular at its center. In particular, if also $Z \subseteq A$, then $B$ is a uniformizing model over $k$ for $Z$ of $\nu$. If $I_2$ is stable under all of $H$, the same conclusions hold without (b).

Status: elementary, given Lemma 14.5.15, Proposition 14.10.4 and [Mat, Theorem 23.7 (i)]. Condition (C) is not needed. The case of an $H$-stable ideal is a restatement of the problem (Remark 14.13.14, part 4). The content of the theorem is that an ideal stable only under $H_{\nu_2}$ is enough, if it has (b).

Lean: this statement is not in Lean. A Lean proof needs Lemma 14.13.5, the descent of $H$-stable ideals (Lemma 14.5.15 for ideals), and the flat descent of regularity. Lemma 14.5.15 for ideals of $A \otimes_k k_2$ is `Singularity.T0GaloisDescent.ideal_eq_map_comap` (tamnd/singularity-lean#1126), and the flat descent of regularity is `Singularity.Algebra.isRegularLocalRing_of_flat`. The transfer from $A \otimes_k k_2$ to $A_2$ (Proposition 14.10.4, part 3) and parts 3 and 5 of Lemma 14.13.5 are not in Lean.

*Proof.* If $I_2$ is stable under $H$, put $K = I_2$ and go to step 3. In the other case we use steps 1 and 2.

Step 1: an $H$-stable ideal. Let $\rho_1 = 1, \rho_2, \dots, \rho_g$ be representatives of the left cosets $\rho H_{\nu_2}$ of $H_{\nu_2}$ in $H$. By (a), $\rho(I_2)$ depends only on the coset $\rho H_{\nu_2}$. Put $K = \rho_1(I_2) \cdots \rho_g(I_2)$. For $\tau \in H$, the cosets $\tau \rho_i H_{\nu_2}$ are again all the cosets, so $\tau(K) = K$.

Step 2: the local ring of $K$. Let $f_1 \in I_2$ be $\nu_2$-minimal (Lemma 14.13.5, part 1). For $i \ge 2$, the element $\rho_i^{-1}$ is not in $H_{\nu_2}$, so (b) gives $I_2 \not\subseteq \rho_i^{-1}(x_2)$, that is, $\rho_i(I_2) \not\subseteq x_2$. Choose $f_i \in \rho_i(I_2) \setminus x_2$. Then $\nu_2(f_i) = 0$, so $f_i$ is $\nu_2$-minimal in $\rho_i(I_2)$. By Lemma 14.13.5, part 4, $f_1 \cdots f_g$ is $\nu_2$-minimal in $K$, and the chart $C = A_2[K/(f_1 \cdots f_g)]$ is the ring generated by $C_1 = A_2[I_2/f_1]$ and the elements $g/f_i$ with $i \ge 2$ and $g \in \rho_i(I_2)$. Each $f_i$ with $i \ge 2$ lies in $C_1$ and outside the center $c_1$ of $\nu_2$ on $C_1$, so $C_1 \subseteq C \subseteq (C_1)_{c_1}$. By Lemma 14.13.5, parts 2 and 3, $\mathcal{O}(A_2, K, \nu_2) = \mathcal{O}(A_2, I_2, \nu_2)$.

Step 3: descent of the ideal. The ideal $K$ is a $k_2$-subspace of $A_2$ that is stable under $H$. By Lemma 14.5.15, $K = I \otimes_k k_2$ with $I = K^H = K \cap A$, which is an ideal of $A$. It is nonzero and finitely generated, because $A$ is Noetherian. Let $f \in I$ be $\nu$-minimal. Each element of $K$ is a sum $\sum a_j g_j$ with $a_j \in A_2$ and $g_j \in I$, so its value is at least $\nu(f)$. So $f$ is $\nu_2$-minimal in $K$, and Lemma 14.13.5, part 3, gives that $\mathcal{O}(A_2, K, \nu_2)$ is the local ring of $A_2[K/f]$ at the center of $\nu_2$. Since $K = I A_2$, we have $A_2[K/f] = A_2[I/f] = B[k_2]$ with $B = A[I/f]$.

Step 4: descent of regularity. The ring $B$ is a finitely generated $k$-algebra with $\operatorname{Frac} B = F$ and $A \subseteq B \subseteq \mathcal{O}_\nu$, by Lemma 14.13.5, part 1. By Proposition 14.10.4, part 3, $B \otimes_k k_2 \to B[k_2]$ is an isomorphism, so $B[k_2]$ is a free $B$-module. Let $y$ be the center of $\nu$ on $B$ and $y_2$ the center of $\nu_2$ on $B[k_2]$. Then $y_2 \cap B = y$, and $B_y \to B[k_2]_{y_2}$ is flat and local. If $B[k_2]_{y_2} = \mathcal{O}(A_2, I_2, \nu_2)$ is regular, then $B_y$ is regular by [Mat, Theorem 23.7 (i)]. $\square$

The proof uses (b) only to make the conjugate factors $\rho_i(I_2)$, $i \ge 2$, trivial near $x_2$. In this sense the problem for the finitely many conjugates of $\nu_2$ decouples: a modification that is isolated from the conjugate centers can be spread over the orbit without changing it near $x_2$.

**Corollary 14.13.7 (the criterion for models).** Assume that $k$ is algebraically closed in $F$. Let $A$ be an affine model of $\nu$ over $k$. Let $B_2 \supseteq A_2$ be an affine model of $\nu_2$ over $k_2$, and let $R_2$ be its local ring at the center of $\nu_2$. Assume:

(a') $\tau(R_2) = R_2$ for each $\tau \in H_{\nu_2}$;

(b') $B_2 \subseteq (A_2)_{\sigma(x_2)}$ for each $\sigma \in H \setminus H_{\nu_2}$.

Then there is an affine model $B \supseteq A$ of $\nu$ over $k$ such that the local ring of $B[k_2]$ at the center of $\nu_2$ is $R_2$. If $R_2$ is regular and $Z \subseteq A$, then $B$ is a uniformizing model over $k$ for $Z$ of $\nu$.

Status: elementary, given Theorem 14.13.6.

Lean: this statement is not in Lean.

*Proof.* Write $B_2 = A_2[b_1, \dots, b_m]$, and let $D$ be the ideal of the $h \in A_2$ with $h b_i \in A_2$ for each $i$. Let $\sigma \in H \setminus H_{\nu_2}$. By (b'), each $b_i$ has a denominator outside $\sigma(x_2)$, and the product of these denominators lies in $D \setminus \sigma(x_2)$. So $D$ is not contained in any of the finitely many primes $\sigma(x_2)$. The ring $A_2$ is a domain, and $D$ contains the product of nonzero denominators of $b_1, \dots, b_m$, so $D$ is not contained in the prime $(0)$ either. By prime avoidance, applied to the primes $\sigma(x_2)$ and to $(0)$, there is an $h \in D$ outside all of them. In particular $h \ne 0$, also when $H = H_{\nu_2}$. Put $I_0 = (h, h b_1, \dots, h b_m)$. By Lemma 14.13.5, part 5, $h$ is $\nu_2$-minimal in $I_0$ and $A_2[I_0/h] = B_2$.

Put $I_2 = \prod_{\tau \in H_{\nu_2}} \tau(I_0)$. It is stable under $H_{\nu_2}$, so (a) holds. The element $\prod_\tau \tau(h)$ lies in $I_2$. For $\sigma \notin H_{\nu_2}$ and $\tau \in H_{\nu_2}$ we have $\tau^{-1}\sigma \notin H_{\nu_2}$, so $h \notin \tau^{-1}\sigma(x_2)$, that is, $\tau(h) \notin \sigma(x_2)$. Since $\sigma(x_2)$ is prime, $\prod_\tau \tau(h) \notin \sigma(x_2)$, and (b) holds. Each $\tau \in H_{\nu_2}$ preserves $\mathcal{O}_{\nu_2}$, so $\tau(h)$ is $\nu_2$-minimal in $\tau(I_0)$, and $A_2[\tau(I_0)/\tau(h)] = \tau(B_2) \subseteq \tau(R_2) = R_2$ by (a'). By Lemma 14.13.5, part 4, the chart of $I_2$ at $\prod_\tau \tau(h)$ is the ring generated by the $\tau(B_2)$. It contains $B_2$ and lies in $R_2$. By Lemma 14.13.5, parts 2 and 3, $\mathcal{O}(A_2, I_2, \nu_2) = R_2$. Theorem 14.13.6 gives $B$. $\square$

**Corollary 14.13.8 (three special cases).** Assume that $k$ is algebraically closed in $F$. Let $A$ be an affine model of $\nu$ over $k$ with $Z \subseteq A$.

1. The inert case, $H_{\nu_2} = H$. Then $\nu$ has a uniformizing model $B \supseteq A$ over $k$ if and only if $\nu_2$ has a uniformizing model $B_2 \supseteq A_2$ over $k_2$ whose local ring at the center is stable under $H$.
2. The split case, $H_{\nu_2} = 1$. If $\nu_2$ has a uniformizing model $B_2 \supseteq A_2$ over $k_2$ with $B_2 \subseteq (A_2)_{\sigma(x_2)}$ for each $\sigma \ne 1$, then $\nu$ has a uniformizing model $B \supseteq A$ over $k$.
3. Modifications at the center. Assume (C). Let $I_2 \subseteq A_2$ be an ideal that is stable under $H_{\nu_2}$, with radical $x_2$. If $\mathcal{O}(A_2, I_2, \nu_2)$ is regular, then $\nu$ has a uniformizing model $B \supseteq A$ over $k$. In particular this holds if $x_2$ itself is such an ideal, that is, if the blow-up of the center $x_2$ is regular at the center of $\nu_2$.

Status: elementary, given Theorem 14.13.6, Corollary 14.13.7 and Lemma 14.13.4.

Lean: this statement is not in Lean.

*Proof.* 1. If $B_2$ exists, Corollary 14.13.7 applies, and (b') is empty. Conversely, if $B$ exists, then $B[k_2]$ is a uniformizing model over $k_2$ of $\nu_2$ by Proposition 14.10.4, part 3, it contains $A_2$, and it is stable under $H$. Each $\tau \in H = H_{\nu_2}$ preserves $\mathcal{O}_{\nu_2}$, so it preserves the local ring at the center.

2. Corollary 14.13.7, where (a') is empty.

3. Let $\sigma \in H \setminus H_{\nu_2}$. If $I_2 \subseteq \sigma(x_2)$, then $x_2 = \sqrt{I_2} \subseteq \sigma(x_2)$. Both lie over $x$, so $x_2 = \sigma(x_2)$ by Lemma 14.13.4, part 2, and this contradicts Lemma 14.13.4, part 4. So (b) holds, and Theorem 14.13.6 applies. $\square$

In the inert case, part 1 is Proposition 14.5.16 with an $H$-stable local ring in place of an $H$-stable model. The two forms are equivalent, because the ring generated by the conjugates $\tau(B_2)$ is $H$-stable with the same local ring. So in the inert case all of the difficulty is equivariance. In the split case all of the difficulty is isolation.

### The inert and the split descent

**Definition 14.13.9 (the inert and the split descent).** Let $p$ be a prime and $n \ge 0$.

1. $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ is $\mathrm{D}^{\mathrm{Gal}}_n(p)$ for the instances in which $\nu$ has exactly one extension to $F_2$.
2. $\mathrm{D}^{\mathrm{spl}}_n(p)$ is the statement: for each perfect field $k$ of characteristic $p$, each function field $F/k$ of transcendence degree $n$ with $k$ algebraically closed in $F$, each valuation $\nu$ of $F/k$, each finite separable extension $k_1$ of $k$ inside $\bar k$, each extension $\nu_1$ of $\nu$ to $F_1 = F[k_1]$ such that for each $\lambda \in k_1$ there is $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu_1}$, and each finite $Z \subseteq \mathcal{O}_\nu$: if there is a uniformizing model over $k_1$ for $Z$ of $\nu_1$, then there is a uniformizing model over $k$ for $Z$ of $\nu$.
3. For $n = 4$, $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ are the same statements for the valuations $\nu$ of reduced type (Corollary 14.10.20).

Status: definitions.

**Proposition 14.13.10 (Galois descent is inert descent and split descent).** Let $p$ be a prime and $n \ge 0$.

1. Let $(k, k_2, F, \nu, \nu_2, Z)$ be an instance of $\mathrm{D}^{\mathrm{Gal}}_n(p)$ with $k$ algebraically closed in $F$. It holds if and only if the inert instance $(k_{\mathrm{dec}}, k_2, F_{\mathrm{dec}}, \nu_{\mathrm{dec}}, \nu_2, Z)$ of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ and the split instance $(k, k_{\mathrm{dec}}, F, \nu, \nu_{\mathrm{dec}}, Z)$ of $\mathrm{D}^{\mathrm{spl}}_n(p)$ both hold.
2. $\mathrm{D}^{\mathrm{Gal}}_n(p)$ holds if and only if $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ and $\mathrm{D}^{\mathrm{spl}}_n(p)$ both hold.
3. $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ holds if and only if $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ both hold.

Status: elementary, given Proposition 14.13.3, Lemma 14.13.1 and Proposition 14.10.4; part 3 also uses Proposition 13.11.8, with its status, as in the proof of Corollary 14.10.20.

Lean: this statement is not in Lean.

*Proof.* We first note the ascent. Let $k \subseteq k_1 \subseteq k_2$ and let $E$ be a field between $k$ and $k_1$ such that $F[E] \otimes_E k_1 \to F[k_1]$ is an isomorphism. If a valuation of $F[E]$ has a uniformizing model $A$ over $E$ for $Z$, then $A[k_1]$ is a uniformizing model over $k_1$ for $Z$ of each extension of that valuation to $F[k_1]$. The proof of Proposition 14.10.4, part 3, gives this: it uses only that $k_1/E$ is finite and separable, that $k_1$ is integral over $E$, and that the map $F[E] \otimes_E k_1 \to F[k_1]$ is an isomorphism. By Proposition 14.13.3, part 4, and by $F \otimes_k k_2 \cong F_2$, this applies to $F \subseteq F_{\mathrm{dec}}$, to $F_{\mathrm{dec}} \subseteq F_2$ and to $F \subseteq F_2$.

1. Let $P$, $P_{\mathrm{dec}}$ and $P_2$ be the statements that $\nu$, $\nu_{\mathrm{dec}}$ and $\nu_2$ have uniformizing models over $k$, $k_{\mathrm{dec}}$ and $k_2$ for $Z$. The ascent gives $P \Rightarrow P_{\mathrm{dec}} \Rightarrow P_2$. The instance of $\mathrm{D}^{\mathrm{Gal}}_n(p)$ is $P_2 \Rightarrow P$, the inert instance is $P_2 \Rightarrow P_{\mathrm{dec}}$, and the split instance is $P_{\mathrm{dec}} \Rightarrow P$. If $P_2 \Rightarrow P$, then $P_2 \Rightarrow P \Rightarrow P_{\mathrm{dec}}$ and $P_{\mathrm{dec}} \Rightarrow P_2 \Rightarrow P$. Conversely the two implications compose to $P_2 \Rightarrow P$. The inert instance is an instance of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$: $k_{\mathrm{dec}}$ is perfect, $k_2/k_{\mathrm{dec}}$ is Galois, and $\nu_{\mathrm{dec}}$ has exactly one extension to $F_2$ (Proposition 14.13.3, part 4). The split instance is an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ by the definition of $k_{\mathrm{dec}}$.

2. If $\mathrm{D}^{\mathrm{Gal}}_n(p)$ holds, then $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ holds, because it is a special case. For an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$, let $k_2$ be the normal closure of $k_1$ in $\bar k$, and let $\nu_2$ extend $\nu_1$ to $F_2$. The ascent gives a uniformizing model over $k_2$ for $Z$ of $\nu_2$, and $\mathrm{D}^{\mathrm{Gal}}_n(p)$ gives one over $k$ for $Z$ of $\nu$. Conversely, by Lemma 14.13.1 it suffices to prove the instances of $\mathrm{D}^{\mathrm{Gal}}_n(p)$ with $k$ algebraically closed in $F$, and part 1 gives them.

3. The rank, $r$ and $d$ of $\nu_{\mathrm{dec}}$ and of $\nu$ are equal (Proposition 14.13.3, part 4). The direction from $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ is the proof of part 2 for $\nu$ of reduced type: the instances used have the same $\nu$, or $\nu_{\mathrm{dec}}$ in place of $\nu$ when $\nu_{\mathrm{dec}}$ is of reduced type. For the other direction, let $\nu$ be of reduced type. In the reduction of Lemma 14.13.1 and in the two instances of part 1, if a valuation is not of reduced type over its field of constants, then Proposition 13.11.8 gives the needed uniformizing model directly, as in the proof of Corollary 14.10.20. In the other cases the reduced statements apply. $\square$

Part 3 does not change Corollary 14.10.20. It replaces the Galois half $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ by two halves that are each simpler in one respect: the inert half has one valuation and a group that fixes it, and the split half has no residue extension. Proposition 14.13.20 reduces the inert half to groups of prime order when $H$ is solvable, and Corollary 14.20.16 relates the split half to the henselian descent HD of Definition 14.15.8.

### Examples

**Example 14.13.11 (finite fields).** Let $k = \mathbb{F}_p$, $k_2 = \mathbb{F}_{p^m}$, and $F = \mathbb{F}_p(u, v_1, v_2, v_3)$, so $k$ is algebraically closed in $F$. Let $\beta$ generate $\mathbb{F}_{p^e}$ over $\mathbb{F}_p$, with minimal polynomial $P_\beta$ of degree $e$. Choose $y_1, y_2, y_3 \in s\,\mathbb{F}_{p^e}[[s]]$ that are algebraically independent over $\mathbb{F}_{p^e}(s)$. They exist, because $\mathbb{F}_{p^e}[[s]]$ is uncountable and the algebraic closure of $\mathbb{F}_{p^e}(s)$ is countable. The homomorphism $\varphi \colon \mathbb{F}_p[u, v] \to \mathbb{F}_{p^e}[[s]]$ with $u \mapsto \beta + s$ and $v_j \mapsto y_j$ is injective, because $\beta + s$ is transcendental over $\mathbb{F}_{p^e}$. Let $\nu = \operatorname{ord}_s \circ \varphi$. Then $\nu$ has rank one, value group $\mathbb{Z}$ (since $\nu(P_\beta(u)) = 1$), $r = 1$, $d = 0$, and $\kappa_\nu = \mathbb{F}_{p^e}$, because the residue of $u$ is $\beta$.

The residue field $\kappa_{\nu_2}$ is finite and contains $\operatorname{res}(k_2) \cong \mathbb{F}_{p^m}$ and $\kappa_\nu \cong \mathbb{F}_{p^e}$. Two subfields of a finite field meet in the subfield of order $p^{\gcd(e, m)}$. So $k_{\mathrm{dec}} = \mathbb{F}_{p^g}$ with $g = \gcd(e, m)$. By Proposition 14.13.3, $\nu$ has $g$ extensions, each with residue field $\mathbb{F}_{p^{\operatorname{lcm}(e, m)}}$, and $H_{\nu_2}$ is the cyclic group $\operatorname{Gal}(\mathbb{F}_{p^m}/\mathbb{F}_{p^g})$ of order $m/g$. Three cases show all types.

- $e = 1$ (for example $\beta = 0$): the inert case. $\nu$ has one extension, $H_{\nu_2} = H$, and $\kappa_{\nu_2} = \mathbb{F}_{p^m}$.
- $e = m = 2$: the split case. $\nu$ has two extensions, and $H_{\nu_2} = 1$.
- $e = 2$, $m = 4$: a decomposition group of order 2 in $H$ of order 4. $\nu$ has two extensions, each with residue field $\mathbb{F}_{p^4}$.

On $A = \mathbb{F}_p[u, v_1, v_2, v_3]$ the center of $\nu$ is $x = (P_\beta(u), v_1, v_2, v_3)$, with $\kappa(x) = \mathbb{F}_{p^e}$. Over $\mathbb{F}_{p^m}$ the polynomial $P_\beta$ is a product of $g$ irreducible factors $Q_1, \dots, Q_g$, and the points of $A_2$ over $x$ are the $(Q_i(u), v_1, v_2, v_3)$. Condition (C) holds, because $\mathbb{F}_{p^g} \subseteq \mathbb{F}_{p^e} = \kappa(x)$. So the $g$ conjugates of $\nu_2$ have the $g$ distinct centers. This valuation is in the complete case: $F$ lies in the completion $\mathbb{F}_{p^e}((s))$ of $\mathbb{F}_p(u)$, and $\nu$ is an Abhyankar valuation on $\mathbb{F}_p(u)$. So it is not of reduced type, and Proposition 13.11.8 gives it local uniformization. We use it only for the group theory, which depends only on $\kappa_\nu$ and $k_2$. For each valuation $\nu$ of a function field over $k = \mathbb{F}_p$ the same computation gives $k_{\mathrm{dec}} = \mathbb{F}_{p^g}$, where $p^g$ is the order of the finite field $\operatorname{res}(k_2) \cap \kappa_\nu$.

**Example 14.13.12 (two conjugate branches through one point).** Keep Example 14.13.11 with $e = m = 2$, so $P_\beta(u) = u^2 + c_1 u + c_0$ is irreducible over $\mathbb{F}_p$, and the quadratic form $X^2 + c_1 X Y + c_0 Y^2$ is irreducible over $\mathbb{F}_p$. Assume $\operatorname{ord}_s y_j \ge 2$. Put $t = P_\beta(u)$ and $A_0 = \mathbb{F}_p[t, t u, v_1, v_2, v_3]$. Then $\operatorname{Frac} A_0 = F$, $A_0 \subseteq \mathcal{O}_\nu$, and the center of $\nu$ on $A_0$ is $x_0 = (t, tu, v_1, v_2, v_3)$, with $\kappa(x_0) = \mathbb{F}_p$, since $\nu(t) = \nu(tu) = 1$. With $b = tu$ the relation $t^3 = b^2 + c_1 b t + c_0 t^2$ holds. So $\operatorname{Spec} A_0$ is the product of the plane curve $t^3 = b^2 + c_1 b t + c_0 t^2$ and the affine 3-space with coordinates $v_1, v_2, v_3$. The curve has a double point at the origin with the tangent cone $b^2 + c_1 b t + c_0 t^2 = 0$, which is irreducible over $\mathbb{F}_p$.

Condition (C) fails on $A_0$: $k_{\mathrm{dec}} = \mathbb{F}_{p^2}$ and $\kappa(x_0) = \mathbb{F}_p$. Over $\mathbb{F}_{p^2}$ the tangent cone splits as $(b - \beta t)(b - \beta^p t)$. There is one point $x_{0,2}$ of $A_0[k_2]$ over $x_0$, and it is the center of both conjugates of $\nu_2$. The conjugates go out along the two branches $b = \beta t$ and $b = \beta^p t$ of the tangent cone. The ideal $x_{0,2} = x_0 A_2$ is stable under all of $H$. The element $t$ is $\nu_2$-minimal in it, and the chart of $t$ of its blow-up is $\mathbb{F}_{p^2}[u, v_1/t, v_2/t, v_3/t]$, a polynomial ring, so it is regular. Theorem 14.13.6, in its form for $H$-stable ideals, gives the uniformizing model $B = \mathbb{F}_p[u, v_1/t, v_2/t, v_3/t] \supseteq A_0$ of $\nu$, which we can also see directly. Condition (b) fails here, because $x_{0,2}$ is the center of both conjugates, and Corollary 14.13.8, part 3, does not apply, because (C) fails. The blow-up of the center separates the two conjugate centers: on $B$ the center of $\nu$ is $(P_\beta(u), v_1/t, v_2/t, v_3/t)$, with residue field $\mathbb{F}_{p^2}$, and over it there are two points of $B[k_2]$, one for each conjugate. After it, (C) holds, as in Lemma 14.13.4, part 5, with $a = u$.

### What the criterion leaves

**Remark 14.13.13 (patching in miniature).** Let $N_0$ be the set of the conjugates of $\nu_2$, a finite set of valuations of $F_2/k_2$. An $H$-stable ideal of $A_2$ is the same as an ideal of $A$ (Lemma 14.5.15). If its blow-up is regular at the center of one conjugate, it is regular at the centers of all of them, because $H$ permutes them. So, for a fixed affine model $A$, the descent asks for an equivariant form of the simultaneous local uniformization $\mathrm{Sim}(N_0)$ of Definition 12.18.1, on the affine scheme $\operatorname{Spec} A_2$. Two facts make this finite problem simpler than the problem of Section 12.18. First, the centers of the members of $N_0$ on $A_2$ lie over the same point $x$, so they are pairwise incomparable (Lemma 14.13.4, part 2), and under (C) they are distinct. So the obstruction of Lemma 12.18.11, where one center specializes to another, does not occur. Second, Theorem 14.13.6 shows that a modification for $\nu_2$ that is isolated from the other centers spreads over $N_0$ without change near $x_2$. What is left is to find such a modification, and this is not given by local uniformization of $\nu_2$ alone.

**Remark 14.13.14 (why the two conditions are not free).**

1. Isolation. Let $B_2 \supseteq A_2$ be a uniformizing model of $\nu_2$ over $k_2$. By Lemma 14.13.5, part 5, $B_2$ is a chart of the blow-up of an ideal $I_0$ of $A_2$ at a minimal element, and its local ring at the center depends only on $I_0 (A_2)_{x_2}$. An ideal $I'$ with $I' (A_2)_{x_2} = I_0 (A_2)_{x_2}$ lies in the saturation $I_0 (A_2)_{x_2} \cap A_2$. If $I_0$ has an associated prime $\mathfrak{p} \subseteq x_2 \cap \sigma(x_2)$, for example the ideal of a curve through $x_2$ and $\sigma(x_2)$, then the saturation lies in a $\mathfrak{p}$-primary component of $I_0$, so it lies in $\sigma(x_2)$, and no such $I'$ satisfies (b). Other ideals can give the same local ring, but we know no general way to find one with (b).
2. Ideals at the center. Corollary 14.13.8, part 3, removes the isolation problem for ideals with radical $x_2$. Let $\nu_2$ have rank one, let $x_2 \ne 0$, and let $f$ be $\nu_2$-minimal in $I_0$. The generators of $x_2$ have positive values, so $\nu_2(g) > \nu_2(f)$ for each $g \in x_2^N$ when $N$ is large. Then $f$ is also $\nu_2$-minimal in $I_0 + x_2^N$, and the chart of $I_0 + x_2^N$ at $f$ contains the chart of $I_0$. But it is larger in general, because $g/f$ with $g \in x_2^N$ need not lie in the local ring of the chart of $I_0$, and then the local ring changes and need not be regular. So we do not know that local uniformization can be done with ideals whose radical is the center. We call this form *punctual local uniformization*. It is not known in transcendence degree 4, and we do not know if it is true for valuations of rank one. Section 14.38 shows what it would give for the split half. For a model with the residue condition, ideals that contain a power of the maximal ideal descend along a split step, the punctual local rings over $k$ and over $k_1$ correspond, and regularity passes in both directions (Theorem 14.38.5, Corollary 14.38.6). Lemma 14.20.17 is the local algebra behind this. So, when $k_\nu$ is finite over $k$, the statement (Pt) of Corollary 14.38.7 moves local uniformization from $k_s$ down to $k$. In rank at least $2$ the punctual form fails: a coarsening of $\nu$ with a singular center blocks it (Proposition 14.39.3), and Example 14.39.13 gives such a valuation on the product of a cuspidal curve and a line. So it can be asked only in rank one, and by Corollary 14.10.20 rank one is enough in transcendence degree 4. This is note 32, Definition 3.5, Example 3.6 and Corollary 3.7, in the form of Sections 14.38 and 14.39.
3. Equivariance. In the inert case, $x_2$ is the only point of $\operatorname{Spec} A_2$ over $x$ (Exercise 2), so $(A_2)_{x_2} = A_x \otimes_k k_2$, and $H$ acts on this local ring with trivial inertia (Proposition 14.10.4, part 1). The two models $B_2$ and $\sigma(B_2)$ are uniformizing models of the same valuation $\nu_2$, because $\nu_2 \circ \sigma^{-1} = \nu_2$. The ring that they generate is a model of $\nu_2$, but we do not know that it is regular at the center (Remark 14.5.17, part 1). An equivariant local uniformization would solve the inert case, and Proposition 14.13.19 shows that it is also necessary: an inert instance holds if and only if $\nu_2$ has an $H$-stable uniformizing model for $Z$, and the $H$-stable models are exactly the rings $A[k_2]$. In characteristic 0 the canonical resolution algorithms are equivariant, but no such algorithm is known in characteristic $p$ in dimension 4.
4. Necessity. Let $B \supseteq A$ be a uniformizing model of $\nu$ over $k$. By Lemma 14.13.5, part 5, $B = A[I/f]$ with $f$ $\nu$-minimal in $I$. The ideal $I A_2$ is stable under $H$, $f$ is $\nu_2$-minimal in it, as in step 3 of the proof of Theorem 14.13.6, and its chart at $f$ is $B[k_2]$, which is regular at the center by Proposition 14.10.4, part 3. So $\nu$ has a uniformizing model $B \supseteq A$ if and only if some $H$-stable ideal of $A_2$ has a regular blow-up at the center of $\nu_2$. This equivalence is a restatement of the problem. The ideal $I A_2$ satisfies (b) only if $I \not\subseteq x$, and then $f \notin x$ and $B \subseteq A_x$, so $A_x$ is already regular. We do not know if the existence of $B$ implies the existence of an ideal with (a) and (b) and a regular blow-up. So we do not claim that the conditions of Theorem 14.13.6 are necessary.

**Definition 14.13.15 (isolated equivariant local uniformization).** $\mathrm{IEU}(p)$ is the statement: for each perfect field $k$ of characteristic $p$, each function field $F/k$ of transcendence degree 4 with $k$ algebraically closed in $F$, each valuation $\nu$ of $F/k$ of reduced type, each finite Galois extension $k_2$ of $k$ inside $\bar k$, each extension $\nu_2$ of $\nu$ to $F_2$, and each affine model $A$ of $\nu$ over $k$ such that $\nu_2$ has a uniformizing model $B_2 \supseteq A_2$ over $k_2$, there is a nonzero ideal $I_2 \subseteq A_2$ with (a) and (b) such that $\mathcal{O}(A_2, I_2, \nu_2)$ is regular.

Status: definition.

**Proposition 14.13.16 (what IEU gives).** Let $p$ be a prime.

1. $\mathrm{IEU}(p)$ and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, 4)$. So $\mathrm{IEU}(p)$, $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ imply $\mathrm{LU}(p, 4)$.
2. Let the data $k$, $F$, $\nu$, $k_2$, $\nu_2$ and $A$ be as in $\mathrm{IEU}(p)$, with $H_{\nu_2} = H$. Then an ideal $I_2$ as in $\mathrm{IEU}(p)$ exists if and only if $\nu$ has a uniformizing model $B \supseteq A$ over $k$.

Status: elementary, given Theorem 14.13.6, the proof of Theorem 14.10.3, part 2, and Corollary 14.10.20, with the status of Proposition 13.11.8.

Lean: this statement is not in Lean.

*Proof.* 1. Let $k$ be perfect, let $F/k$ be a function field of transcendence degree 4, let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. By Corollary 14.5.8 we may replace $k$ by $k_F$, which is perfect, so we may assume that $k$ is algebraically closed in $F$. If $\nu$ is not of reduced type, Proposition 13.11.8 gives a uniformizing model over $k$ for $Z$, as in the proof of Corollary 14.10.20, part 2. Let $\nu$ be of reduced type. Let $G \subseteq \mathcal{O}_\nu$ be a finite set that generates $F$ over $k$. It exists, because for each $g \in F^\times$ one of $g$ and $1/g$ lies in $\mathcal{O}_\nu$. Then $A = k[Z \cup G]$ is an affine model of $\nu$ over $k$. As in the proof of Theorem 14.10.3, part 2, $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ gives a finite Galois extension $k_2$ of $k$ inside $\bar k$, an extension $\nu_2$ of $\nu$ to $F_2$, and a uniformizing model $B_2$ over $k_2$ for $Z \cup G$ of $\nu_2$. Then $B_2 \supseteq A_2$. $\mathrm{IEU}(p)$ gives an ideal $I_2$, and Theorem 14.13.6 gives a uniformizing model $B \supseteq A \supseteq Z$ over $k$ of $\nu$. So $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ holds. The second claim follows by Corollary 14.10.20, part 1.

2. If $I_2$ exists, Theorem 14.13.6 gives $B$. Conversely, if $B$ exists, then Remark 14.13.14, part 4, gives an $H$-stable ideal $I A_2$ with a regular blow-up at the center of $\nu_2$. It has (a), because $H_{\nu_2} = H$, and (b) is empty. $\square$

By part 2, on the inert data $\mathrm{IEU}(p)$ is the statement $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ for the sets $Z$ that generate $F$ over $k$. On the split data, where $H_{\nu_2} = 1$, condition (a) is empty, and $\mathrm{IEU}(p)$ asks only for an isolated modification.

**Question 14.13.17 (the open core).** Does $\mathrm{IEU}(p)$ hold?

Status: open. We do not know if $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ implies $\mathrm{IEU}(p)$ (Remark 14.13.14, part 4). By Proposition 14.13.16, a positive answer and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ give $\mathrm{LU}^{\mathrm{perf}}(p, 4)$, which is what Corollary 14.10.20, part 2, uses $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ for.

Lean: this statement is not in Lean.

So the open part of the Galois half of $\mathrm{G}(p)$ has two pieces (Proposition 14.13.10). The inert piece $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ is, by Corollary 14.13.8, part 1, local uniformization with a local ring that is stable under a group that fixes the valuation and acts with trivial inertia. The split piece $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ is a descent along an extension of the constants that changes neither the value group nor the residue field, and a sufficient condition for it is local uniformization by a modification that is isolated from finitely many conjugate centers over the same point.

Section 14.20 uses the henselization. By Proposition 14.20.2 and Corollary 14.20.3, the split piece is a descent along the extensions of $F$ inside $h(F)$ that constants generate. By Theorem 14.20.7, the inert piece can be replaced by the rational descent $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, where the field of constants is the residue field. Proposition 14.20.9 extends Corollary 14.13.8, part 3, to ideals whose exceptional divisor maps into the closure of the center, and Example 14.20.10 shows a regular blow-up over $k_2$ that has no (b). Question 14.13.17 stays open.

### Ramification, equivariance and the group

This subsection collects what the theory of ramification says about the Galois step, shows that the inert step is a problem of equivariance and nothing more, and reduces the inert step to groups of prime order when $H$ is solvable. It proves note 32, Propositions 3.1, 3.2 and 3.8, and it records Remark 3.9 and the open question of Section 3.4 of that note. We keep the assumption that $k$ is algebraically closed in $F$.

**Proposition 14.13.18 (the Galois step is unramified).** Assume that $k$ is algebraically closed in $F$.

1. Let $A$ be a $k$-subalgebra of $F$. Then $A[k_2] \cong A \otimes_k k_2$ is a free $A$-module of rank $|H|$, and $A \to A[k_2]$ is finite and étale.
2. The value groups of $\nu_2$ and $\nu$ are equal, so $e = 1$. The residue extension $\kappa_{\nu_2}/\kappa_\nu$ is Galois of degree $f = |H_{\nu_2}| = [F_2 : F_{\mathrm{dec}}]$. With the number $g = [k_{\mathrm{dec}} : k]$ of extensions of $\nu$ to $F_2$, we have $g e f = [F_2 : F]$. So the fundamental inequality is an equality, and the defect of $\nu_2$ over $\nu$ is $1$.
3. The inertia group of $\nu_2$ in $\operatorname{Gal}(F_2/F) = H$ is trivial, so the higher ramification groups of $\nu_2$ are trivial too. For each $H$-stable $k_2$-subalgebra $A_2$ of $F_2$, the inertia group of each point of $\operatorname{Spec} A_2$ is trivial.

Status: a collection of earlier results, given Propositions 14.10.4 and 14.13.3 and the fundamental inequality [EP, Section 3.3]. This is note 32, Proposition 3.1.

Lean: part 3 is `Singularity.T0GroundRoutes.eq_refl_of_valuation_inertia` and `Singularity.T0GroundRoutes.eq_refl_of_inertia` (tamnd/singularity-lean#1111). Parts 1 and 2 are not in Lean.

*Proof.* 1. By Proposition 14.10.4, part 3, $A \otimes_k k_2 \to A[k_2]$ is an isomorphism and $A \to A[k_2]$ is étale. A basis of $k_2$ over $k$ is a basis of $A \otimes_k k_2$ over $A$, so $A[k_2]$ is free of rank $[k_2 : k] = |H|$ over $A$.

2. Proposition 14.13.3, parts 2 and 4, gives $e = 1$, the Galois property and $f = |H_{\nu_2}| = [k_2 : k_{\mathrm{dec}}] = [F_2 : F_{\mathrm{dec}}]$. Part 3 of that proposition gives $g = [H : H_{\nu_2}]$, and all extensions have the same $e$ and $f$. So $g e f = [H : H_{\nu_2}] \cdot |H_{\nu_2}| = |H| = [F_2 : F]$. In the fundamental inequality the sum of the products $e f$ over the extensions is at most $[F_2 : F]$, and the defect measures the difference [EP, Section 3.3]. Here there is no difference, so the defect is $1$.

3. The first claim is Proposition 14.10.4, part 2. The higher ramification groups are subgroups of the inertia group. The second claim is Proposition 14.10.4, part 1. $\square$

So the tools of ramification theory have nothing to act on. Tame and wild ramification, the higher ramification groups and the defect are all trivial for an extension of the constants. Abhyankar's lemma removes tame ramification along a divisor with normal crossings, and here there is no ramification to remove. Remark 14.10.5, part 2, makes the same point for quotient singularities, and Proposition 14.38.10 makes it for the split step after henselization. The open part of $\mathrm{D}^{\mathrm{Gal}}_4(p)$ is the choice of a model. A uniformizing model $B_2$ over $k_2$ is in general not of the form $A[k_2]$, and the conjugates $\sigma(B_2)$ need not generate a uniformizing model.

**Proposition 14.13.19 (the inert step is equivariant local uniformization).** Assume that $k$ is algebraically closed in $F$, and let $Z \subseteq \mathcal{O}_\nu$ be finite.

1. The maps $A \mapsto A[k_2]$ and $A_2 \mapsto A_2 \cap F$ are inverse bijections between the affine models of $\nu$ over $k$ and the $H$-stable affine models of $\nu_2$ over $k_2$. A model $A$ contains $Z$ if and only if $A[k_2]$ contains $Z$, and $A$ is regular at its center if and only if $A[k_2]$ is regular at its center.
2. Assume that $\nu_2$ has a uniformizing model over $k_2$ for $Z$. Then the instance $(k, k_2, F, \nu, \nu_2, Z)$ holds if and only if $\nu_2$ has an $H$-stable uniformizing model over $k_2$ for $Z$.
3. Assume that $\nu$ has exactly one extension to $F_2$, and let $A$ be an affine model of $\nu$ over $k$. Then $H$ preserves $\mathcal{O}_{\nu_2}$, the center $x_2$ of $\nu_2$ on $A_2 = A[k_2]$ is the only point of $\operatorname{Spec} A_2$ over $x$, and $(A_2)_{x_2} = A_x \otimes_k k_2$. Its residue field is $\kappa(x) \otimes_k k_2$, a field of degree $|H|$ over $\kappa(x)$, and $H$ acts on $(A_2)_{x_2}$ with trivial inertia. For each uniformizing model $B_2$ of $\nu_2$ over $k_2$ and each $\sigma \in H$, the ring $\sigma(B_2)$ is again a uniformizing model of $\nu_2$.

Status: elementary, given Lemma 14.5.15, Proposition 14.10.4 and [Mat, Theorem 23.7]. Parts 1 and 2 sharpen Proposition 14.5.16 and Proposition 14.10.4, part 4: they do not need the hypothesis that $Z$ generates $F$ over $k$. This is note 32, Proposition 3.2.

Lean: this statement is not in Lean.

*Proof.* 1. Let $A$ be an affine model of $\nu$ over $k$. By Proposition 14.10.4, part 3, $A[k_2] \cong A \otimes_k k_2$, and it is stable under $H$. It is a finitely generated $k_2$-algebra, it lies in $\mathcal{O}_{\nu_2}$, because $k_2$ is integral over $k$, and its fraction field contains $F$ and $k_2$, so it is $F_2$. Choose a basis $1 = c_1, c_2, \dots, c_m$ of $k_2$ over $k$. Under $F_2 \cong F \otimes_k k_2$ an element $\sum_i a_i c_i$ of $A[k_2]$ with $a_i \in A$ lies in $F$ if and only if $a_i = 0$ for $i \ge 2$. So $A[k_2] \cap F = A$.

Conversely, let $A_2$ be an $H$-stable affine model of $\nu_2$ over $k_2$, and put $A = A_2 \cap F$. The fixed field of $H$ in $F_2$ is $F$, so $A = A_2^H$. By Lemma 14.5.15 applied to $V = A_2$, the map $A \otimes_k k_2 \to A_2$ is an isomorphism, so $A_2 = A[k_2]$. Let $b_1, \dots, b_s$ generate $A_2$ over $k_2$, and write $b_j = \sum_i a_{ij} c_i$ with $a_{ij} \in A$. Let $A' \subseteq A$ be the $k$-algebra that the $a_{ij}$ generate. Then $A' \otimes_k k_2 \to A \otimes_k k_2$ is onto, because its image contains $k_2$ and all $b_j$. Since $k_2$ is a free $k$-module with $1$ in a basis, this gives $A' = A$. So $A$ is a finitely generated $k$-algebra. The ring $\operatorname{Frac}(A) \otimes_k k_2$ embeds into $F \otimes_k k_2 \cong F_2$. It is a domain of finite dimension over the field $\operatorname{Frac}(A)$, so it is a field, and it contains $A_2$, so its image is $F_2$. Comparing degrees, $|H| \cdot [F : \operatorname{Frac}(A)] = [F_2 : \operatorname{Frac}(A)] = |H|$, so $\operatorname{Frac}(A) = F$. Finally $A \subseteq \mathcal{O}_{\nu_2} \cap F = \mathcal{O}_\nu$. So $A$ is an affine model of $\nu$ over $k$, and the two maps are inverse to each other.

Since $Z \subseteq F$, we have $Z \subseteq A[k_2]$ if and only if $Z \subseteq A[k_2] \cap F = A$. Let $x$ and $x_2$ be the centers of $\nu$ and $\nu_2$ on $A$ and $A_2 = A[k_2]$, so $x_2 \cap A = x$. The map $A_x \to (A_2)_{x_2}$ is a localization of the étale map $A \to A_2$, so it is flat and local, and its closed fibre is a localization of $\kappa(x) \otimes_k k_2$. This ring is a finite product of finite separable field extensions of $\kappa(x)$, so the fibre is a field. By [Mat, Theorem 23.7 (i) and (ii)], $A_x$ is regular if and only if $(A_2)_{x_2}$ is regular.

2. If the instance holds, it gives a uniformizing model $A$ over $k$ for $Z$, and by part 1, $A[k_2]$ is an $H$-stable uniformizing model over $k_2$ for $Z$. Conversely, if $A_2$ is an $H$-stable uniformizing model over $k_2$ for $Z$, then by part 1, $A_2 \cap F$ is a uniformizing model over $k$ for $Z$. The hypothesis on $\nu_2$ is not used, and we state it only to make clear what the instance asks.

3. By Proposition 14.13.3, part 5, $H_{\nu_2} = H$, so $\sigma(\mathcal{O}_{\nu_2}) = \mathcal{O}_{\nu_2}$ and $\sigma(x_2) = \sigma(\mathfrak{m}_{\nu_2}) \cap A_2 = x_2$ for each $\sigma \in H$. By Exercise 2, the points of $\operatorname{Spec} A_2$ over $x$ are the $\sigma(x_2)$, so $x_2$ is the only one. The ring $A_x \otimes_k k_2$ is the localization of $A_2$ at the multiplicative set $A \setminus x$. It is integral over $A_x$, so its maximal ideals lie over $x A_x$, and there is only one, the ideal of $x_2$. So it is local, and it equals $(A_2)_{x_2}$. The ring $\kappa(x) \otimes_k k_2 = (A_x \otimes_k k_2)/x(A_x \otimes_k k_2)$ is a finite product of fields. Its prime ideals correspond to the prime ideals of $A_x \otimes_k k_2$ over $x A_x$, and there is only one. So it is a field, and it is the residue field of $(A_2)_{x_2}$. The action of $H$ has trivial inertia by Proposition 14.10.4, part 1. The last claim holds because $\nu_2 \circ \sigma^{-1} = \nu_2$: the ring $\sigma(B_2)$ is a uniformizing model of $\nu_2 \circ \sigma^{-1}$ (Exercise 5 of Section 14.10). $\square$

So an inert instance asks for an equivariant local uniformization: $H$ acts on $F_2$, fixes $\nu_2$ and acts with trivial inertia on each $H$-stable model, and the instance asks to replace a uniformizing model by an $H$-stable one. This is a restatement and not a reduction to a smaller problem. The only input is $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, and its models are not canonical, so no functoriality makes them stable under $H$. Remark 14.13.14, part 3, discusses this case.

**Proposition 14.13.20 (solvable groups).** Let $p$ be a prime and $n \ge 0$.

1. Assume that the instances of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ with $|H|$ prime hold. Then the instances of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ with $H$ solvable hold.
2. Let $k$ be a finite field. If the instances of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ over finite fields with $|H|$ prime hold, then all instances of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ over finite fields hold.
3. Parts 1 and 2 hold for $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ in place of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$, with the status of Proposition 13.11.8.

Status: elementary, given Lemma 14.13.1, Proposition 14.13.3 and Lemma 14.20.1. Part 3 also uses Proposition 13.11.8, with its status, as in the proof of Proposition 14.13.10, part 3. This is note 32, Proposition 3.8.

Lean: this statement is not in Lean. Its abstract form, for a property of finite Galois extensions that holds in prime degree and composes along towers, is planned in tamnd/singularity-lean#1292.

*Proof.* 1. Let $(k, k_2, F, \nu, \nu_2, Z)$ be an instance with $H$ solvable whose hypothesis holds. By Lemma 14.13.1 we may assume that $k$ is algebraically closed in $F$; the field $L$ of that lemma has a group isomorphic to a subgroup of $H$, so it is again solvable, and $\nu$ still has one extension to $F[L] = F_2$. Choose subgroups $H = H_0 \supseteq H_1 \supseteq \dots \supseteq H_r = 1$ such that $H_{i+1}$ is normal in $H_i$ and $H_i/H_{i+1}$ has prime order, and put $K_i = k_2^{H_i}$. Then $k = K_0 \subseteq K_1 \subseteq \dots \subseteq K_r = k_2$, each $K_i$ is perfect, and $K_{i+1}/K_i$ is Galois of prime degree. Put $F^{(i)} = F[K_i]$ and $\nu^{(i)} = \nu_2|_{F^{(i)}}$. By Lemma 14.20.1, $K_i$ is algebraically closed in $F^{(i)}$, and $F^{(i)}/K_i$ is a function field of transcendence degree $n$. Each extension of $\nu^{(i)}$ to $F^{(i+1)}$ extends to a valuation of $F_2$ that extends $\nu$, and there is only one such valuation. So $\nu^{(i)}$ has exactly one extension to $F^{(i+1)}$, and $(K_i, K_{i+1}, F^{(i)}, \nu^{(i)}, \nu^{(i+1)}, Z)$ is an instance of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ with a group of prime order. The hypothesis gives a uniformizing model over $K_r$ for $Z$ of $\nu^{(r)} = \nu_2$. The instance for $i = r - 1$ gives one over $K_{r-1}$ for $Z$ of $\nu^{(r-1)}$, and so on down to $K_0 = k$.

2. A finite extension of a finite field is cyclic, so $H$ is solvable, and all the fields $K_i$ in the proof of part 1 are finite. Part 1 applies.

3. Run the proof of part 1 for $n = 4$ and $\nu$ of reduced type. If $\nu^{(i)}$ is not of reduced type over $K_i$, then Proposition 13.11.8 gives a uniformizing model over $K_i$ for $Z$ directly, as in the proof of Corollary 14.10.20. Otherwise the reduced instance applies. $\square$

In the inert case Proposition 14.13.3, part 2, identifies $H$ with $\operatorname{Gal}(\kappa_{\nu_2}/\kappa_\nu)$. So if $\kappa_\nu$ is a finite field, then $H$ is cyclic in each inert instance for $\nu$, whatever $k$ is, and part 1 applies.

**Remark 14.13.21 (Weil restriction).** One can try to make a model stable under $H$ by Weil restriction. Let $A_2$ be an affine model of $\nu_2$ over $k_2$, and let $X = \mathrm{R}_{k_2/k}(\operatorname{Spec} A_2)$ be its Weil restriction, the affine $k$-scheme with $X(T) = \operatorname{Hom}_{k_2}(A_2, T \otimes_k k_2)$ for each $k$-algebra $T$. Then $X \times_k \operatorname{Spec} k_2 \cong \prod_{\sigma \in H} \operatorname{Spec} \sigma(A_2)$, where $\sigma$ runs over $H$ and $\operatorname{Spec} \sigma(A_2)$ is the conjugate scheme. The inclusion $A_2 \subseteq F_2 = F \otimes_k k_2$ is a point of $X(F)$. The closure of its image is $\operatorname{Spec}$ of the image of the coordinate ring of $X$ in $F$. After the base change to $k_2$, this image is the subring of $F_2$ that all the $\sigma(A_2)$ generate. So Weil restriction gives the ring generated by the conjugates, which is the $H$-stable model of Remark 14.5.17, part 1, and Remark 14.13.14, part 3. Whether this ring is regular at the center of $\nu_2$ is the open question. Weil restriction gives no new model. This is note 32, Remark 3.9. The Weil restriction is classical, and we sketch only the computation.

When $H$ is not solvable, Sylow subgroups give a weaker reduction. Let $\ell_1, \dots, \ell_s$ be the primes that divide $|H|$, let $P_j$ be a Sylow $\ell_j$-subgroup of $H$, and put $K^{(j)} = k_2^{P_j}$. The group $P_j$ is solvable, so in an inert instance whose hypothesis holds, the prime degree instances give uniformizing models over each $K^{(j)}$ (Proposition 14.13.20, part 1, for $K^{(j)} \subseteq k_2$). The degrees $[K^{(j)} : k] = [H : P_j]$ have greatest common divisor $1$.

**Question 14.13.22 (coprime degrees).** Let $k$ be perfect, let $F/k$ be a function field with $k$ algebraically closed in $F$, let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Let $K_1, \dots, K_s$ be finite extensions of $k$ inside $\bar k$ whose degrees over $k$ have greatest common divisor $1$, and let $\nu_j$ be extensions of $\nu$ to $F[K_j]$. If each $\nu_j$ has a uniformizing model over $K_j$ for $Z$, does $\nu$ have a uniformizing model over $k$ for $Z$?

Status: open. For divisors, cycles and Chow groups the analogous question has a positive answer through the transfer: the composition of pull-back and push-forward along an extension of degree $d$ is multiplication by $d$. Regularity of a local ring has no transfer of this kind, and we know no approach. A positive answer and the prime degree inert instances would give $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ for all groups. This is the open question of note 32, Section 3.4.

Lean: this statement is not in Lean.

### Exercises

1. In Example 14.13.11, show that $P_\beta$ has exactly $\gcd(e, m)$ irreducible factors over $\mathbb{F}_{p^m}$, each of degree $e/\gcd(e, m)$. Hint: the roots of $P_\beta$ are $\beta^{p^i}$, $0 \le i < e$, and the factors over $\mathbb{F}_{p^m}$ correspond to the orbits of the map $z \mapsto z^{p^m}$ on these roots.
2. In Lemma 14.13.4, show that the points of $\operatorname{Spec} A_2$ over $x$ are the $\sigma(x_2)$, $\sigma \in H$. Hint: if $y_2$ lies over $x$ and differs from all $\sigma(x_2)$, use part 2 and prime avoidance to find $b \in y_2$ outside all $\sigma(x_2)$, and consider $\prod_{\sigma \in H} \sigma(b) \in A$.
3. Show that under (C) the number of points of $\operatorname{Spec} A_2$ over $x$ is $[k_{\mathrm{dec}} : k]$. Hint: use Exercise 2 and Lemma 14.13.4, part 4, and show that $H_{\nu_2}$ fixes $x_2$.
4. In Example 14.13.12, show that $A_0$ is not regular at $x_0$. Hint: the relation $t^3 - b^2 - c_1 b t - c_0 t^2$ lies in the square of the maximal ideal of $\mathbb{F}_p[t, b]$ at the origin, and $\dim A_0 = 4$.
5. Show by an example that Lemma 14.13.5, part 3, fails if $f_2$ is not $\mu$-minimal. Hint: $R = k[a, b]$, $I = (a, b)$, and $\mu$ monomial with $\mu(a) < \mu(b)$; then $a/b \notin \mathcal{O}_\mu$.
6. In the proof of Theorem 14.13.6, show that the sum $\sum_i \rho_i(I_2)$ is also $H$-stable, and explain why the proof uses the product. Hint: compare the charts of a sum and of a product at a minimal element.

### What this section does not prove

- It does not prove $\mathrm{D}^{\mathrm{Gal}}_4(p)$ or $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, and it does not prove the inert or the split half. $\mathrm{G}(p)$ and Target T0 stay open.
- It does not prove that the isolation condition (b) or the equivariance condition (a) can be met. $\mathrm{IEU}(p)$ is open (Question 14.13.17).
- It does not prove that the conditions of Theorem 14.13.6 are necessary, and it does not prove that $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ implies $\mathrm{IEU}(p)$ (Remark 14.13.14, part 4).
- It does not prove punctual local uniformization (Remark 14.13.14, part 2).
- It does not prove the instances of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_4(p)$ with $|H|$ prime, not even over a finite field, and it does not answer Question 14.13.22. Proposition 14.13.20 is a reduction only.
- It does not use Weil restriction to produce a new model (Remark 14.13.21).
- It does not use the henselization. Section 14.20 uses it. The field $F_{\mathrm{dec}}$ is the decomposition field of $\nu_2$ in $F_2/F$, so it is $F_2 \cap F^h$ for the henselization inside a suitable algebraic closure [EP, Section 5.2]. We do not use this, and we know no descent of local uniformization along finite subextensions of $F^h/F$. Results in the other direction exist: [KN13, Theorem 1.9] moves local uniformization up from a rational function field $K(T)$ to a function field $F$ that lies in the absolute inertia field of $K(T)$.

### Status

All the numbered statements except the definitions, the remarks and Questions 14.13.17 and 14.13.22 are proved here in full, from Section 14.5, Proposition 14.10.4, Lemma 14.20.1, the fundamental inequality [EP, Section 3.3] and [Mat]. Proposition 14.13.10, part 3, Proposition 14.13.16, part 1, and Proposition 14.13.20, part 3, also depend on Proposition 13.11.8, with its status. Questions 14.13.17 and 14.13.22 are open. Propositions 14.13.18 to 14.13.20 and Question 14.13.22 are note 32, Section 3, of the research notes. In Lean, step 1 of the proof of Proposition 14.13.3 is `Singularity.T0GaloisDescent.fix_of_mem_decField` (tamnd/singularity-lean#1126), and Proposition 14.13.18, part 3, is Proposition 14.10.4, parts 1 and 2 (tamnd/singularity-lean#1111). The abstract form of Proposition 14.13.20 is planned in tamnd/singularity-lean#1292. The other statements are not in Lean. Good Lean targets, in order of size:

1. $H_{\nu_2} \subseteq \operatorname{Gal}(k_2/k_{\mathrm{dec}})$ (Proposition 14.13.3, step 1). Done: `Singularity.T0GaloisDescent.fix_of_mem_decField` (tamnd/singularity-lean#1126).
2. Lemma 14.13.5, parts 2 and 4: the local ring of a chart along a valuation, and the chart of a product of ideals.
3. The descent of $H$-stable ideals: an $H$-stable ideal of $A \otimes_k k_2$ is $I \otimes_k k_2$ with $I = K \cap A$ (Lemma 14.5.15 for ideals).
4. Theorem 14.13.6, from 2, 3 and the flat descent of regularity.
5. Lemma 14.13.4, part 4, under condition (C).
6. The solvable reduction of Proposition 14.13.20, in its abstract form for a property of finite Galois extensions (tamnd/singularity-lean#1292).

### Notes and references

The decomposition and inertia groups of an extension of valuations are classical, and the proof of Proposition 14.13.3 follows the usual pattern of the fundamental inequality. The descent criterion and the split into inert and split instances are written for this section. Charts of blow-ups at an element of least value are a standard tool in the theory of local uniformization. The last subsection follows note 32, Section 3, of the research notes. Abhyankar's lemma and the higher ramification groups are mentioned after Proposition 14.13.18 only to say that they do not apply, and we do not cite a source for them. Weil restriction of scalars in Remark 14.13.21 is classical.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 9.3, incomparability for integral extensions, in Lemmas 14.13.1 and 14.13.4; Theorem 23.7 (i) and (ii), the descent and ascent of regularity along flat local homomorphisms, in Lemmas 14.13.1 and 14.13.4 and Theorem 14.13.6.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 3.3, the fundamental inequality, in Proposition 14.13.3; Theorem 3.2.15, the conjugacy of extensions, as an alternative proof of Proposition 14.13.3, part 3; Section 5.2, the henselization as the fixed field of the decomposition group, in a remark only.
- [KN13] F.-V. Kuhlmann and J. Novacoski, Henselian elements, with an appendix by H. Knaf, arXiv:1311.6155, 2013. Used: Theorem 1.9, in a remark only, as an ascent result that contrasts with the descent studied here.
