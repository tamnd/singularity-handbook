---
title: "The descents of G and the residue field"
nodes: [SG0000001H]
sources: [Mat, KK09, Tem13, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The descents of G and the residue field

Corollary 14.10.20 reduces kernel G to two descents for the valuations of reduced type: the inseparable descent $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ along one $p$-th root of a constant, and the Galois descent $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ along a finite Galois extension of a perfect field. Sections 14.12 and 14.13 study the two descents one at a time. This section compares both descents with the residue field $\kappa_\nu$. For the Galois half it uses the henselization $h(F)$ of Section 14.15, which Section 14.13 does not use. The results are these.

1. Each split extension of the constants lies in the henselization (Proposition 14.20.2). So the split descent $\mathrm{D}^{\mathrm{spl}}_n(p)$ of Definition 14.13.9 is the descent of Section 14.15 along the extensions of $F$ inside $h(F)$ that constants generate (Corollary 14.20.3).
2. The constants $\lambda \in \bar k$ whose residues lie in $\kappa_\nu$ form a field $k_s$, the full decomposition field. The residue map is an isomorphism from $k_s$ onto the algebraic closure $k_\nu$ of $k$ in $\kappa_\nu$. The valuation has exactly one extension to $F[\bar k]$ if and only if $k_\nu = k$ (Lemma 14.20.5).
3. The Galois half is a rational descent, over a field of constants that is algebraically closed in the residue field, followed by one split descent (Theorem 14.20.7). For a valuation of reduced type, the rational descent is the case $\kappa_\nu = k$. If $k_\nu$ is finite over $k$, the split descent is the descent of Section 14.15 for one explicit extension $F_s = F[k_s]$ of degree $[k_\nu : k]$, and Iso($F_s/F$) is enough for it (Corollary 14.20.8). Example 14.28.4 shows that $k_\nu$ can be infinite over $k$ for a valuation of reduced type.
4. An ideal with a regular blow-up descends if, at the center of the blow-up, the center of the valuation lies in the support of the exceptional divisor (Proposition 14.20.9). This extends Corollary 14.15.7, part 2, and Corollary 14.13.8, part 3. Example 14.20.10 shows that a natural regular blow-up in a constant split extension can fail (Iso), and that its trace on the model over $k$ can be singular.
5. For the inseparable half, adjoining a $p$-th root to a regular local ring keeps it regular exactly when a test modulo $\mathfrak{m}^2$ holds (Lemma 14.20.12). So a uniformizing model over $k'$ that is stable under the vector field $D'$ exists exactly when some uniformizing model over $k$ stays regular after the base change to $k'$ (Proposition 14.20.13). Example 14.20.14 gives a valuation of reduced type with a residual step and $\bar a \in \kappa^p$. For a set $Z$ of two elements, no uniformizing model over $k'$ for $Z$ is stable under $D'$, and the model of Theorem 14.12.8, with $\beta \ne \alpha$, exists. So (Mono) fails if one puts $D'$ in place of $E_\beta$. Section 14.12 left open whether such a step occurs for a valuation of reduced type.
6. The split descent implies HD($F'/F$) for each extension $F'$ of $F$ inside $h(F)$ that finitely many constants generate, and these statements HD give the split descent for the valuations that have local uniformization over the larger field (Corollary 14.20.16). Along a flat local map with $\mathfrak{m}S = \mathfrak{n}$ and the same residue field, the ideals with radical the maximal ideal correspond, and so do their blow-ups (Lemma 14.20.17). Section 14.38 applies this to the split step.

No case of $\mathrm{D}^{\mathrm{Gal}}_4(p)$ or of $\mathrm{D}^{\mathrm{ins}}_4(p)$ is proved here. The Galois half now rests on two named statements: the rational descent $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ and the split descent $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, and the second one is a descent inside the henselization. The inseparable half still rests on (Mono) and (Sing). Kernel G stays open.

### The setting

We keep the settings of Sections 14.10, 14.12, 14.13 and 14.15. The prime $p$ is fixed. In the Galois part, $k$ is a perfect field of characteristic $p$, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$, valuation ring $\mathcal{O}_\nu$ and residue field $\kappa_\nu$. We fix an algebraic closure $\bar F$ of $F$ and the algebraic closure $\bar k$ of $k$ in $\bar F$. For a field $L$ with $k \subseteq L \subseteq \bar k$ we write $F[L]$ for the subfield of $\bar F$ that $F$ and $L$ generate. By Corollary 14.5.8 and Lemma 14.13.1 we may assume, for the descents, that $k$ is algebraically closed in $F$.

Let $L$ be a field with $k \subseteq L \subseteq \bar k$, and let $\mu$ be a valuation of $F[L]$ that extends $\nu$. Then $L \subseteq \mathcal{O}_\mu$, because $L$ is integral over $k$, and $L \cap \mathfrak{m}_\mu = 0$, because each nonzero element of $L$ has an inverse in $L$. So the residue map $\operatorname{res}_\mu$ is injective on $L$. We identify $k$ with its image in $\kappa_\nu$, and we write $k_\nu$ for the algebraic closure of $k$ in $\kappa_\nu$.

We write $h(F)$ for the henselization of $(F, \nu)$ and $w$ for its valuation, as in Section 14.15. By fact (a) of Section 3.45, $(h(F), w)$ is henselian, and it is an immediate separable algebraic extension of $(F, \nu)$. Henselian means here: if $P \in \mathcal{O}_w[X]$ is monic and its reduction has a simple root $\xi$ in $\kappa_w = \kappa_\nu$, then $P$ has a root in $\mathcal{O}_w$ with residue $\xi$, and only one such root.

In the inseparable part we keep the setting of Section 14.12. The field $k$ has characteristic $p$, $a \in k \setminus k^p$, $\alpha^p = a$, $k' = k(\alpha)$, $F' = F(\alpha)$, and $\nu'$ is the unique extension of $\nu$ to $F'$. When $a \notin F^p$, $D'$ is the vector field of the step: the derivation of $F'$ with $D'(F) = 0$ and $D'(\alpha) = 1$.

### Split extensions inside the henselization

**Lemma 14.20.1 (the constants of $F[L]$).** Assume that $k$ is algebraically closed in $F$. Let $L$ be a field with $k \subseteq L \subseteq \bar k$. Then the map $F \otimes_k L \to F[L]$ is an isomorphism, $L$ is perfect and algebraically closed in $F[L]$, and $F[L]$ is a function field of transcendence degree $n$ over $L$. If $L$ is finite over $k$, then $[F[L] : F] = [L : k]$.

Status: proved here, given Proposition 14.5.16.

Lean: not in Lean.

*Proof.* The field $L$ is algebraic over the perfect field $k$, so it is perfect. First let $L = k_2$ be a finite Galois extension of $k$ with group $H$. By Proposition 14.5.16, as recalled in Proposition 14.10.4, the map $F \otimes_k k_2 \to F_2 = F[k_2]$ is an isomorphism, and $H$ acts on $F_2$ through the second factor with fixed field $F$. Let $M$ be the algebraic closure of $k$ in $F_2$. It is a field with $k_2 \subseteq M$, and each $\sigma \in H$ maps $M$ into $M$. The group $H$ acts faithfully on $M$, because it acts faithfully on $k_2$. The fixed field is $M^H = M \cap F = k$, because $k$ is algebraically closed in $F$. By the theorem of Artin, $[M : k] = |H| = [k_2 : k]$. So $M = k_2$.

Next let $L$ be finite over $k$. Since $k$ is perfect, there is a finite Galois extension $k_2$ of $k$ inside $\bar k$ with $L \subseteq k_2$. The map $F \otimes_k L \to F \otimes_k k_2$ is injective, because $L \to k_2$ is injective and $F$ is flat over $k$. So $F \otimes_k L \to F_2$ is injective. Its image is the $F$-subalgebra generated by $L$. It is a domain of finite dimension $[L : k]$ over $F$, so it is a field, and it is $F[L]$. Let $\lambda \in F[L]$ be algebraic over $L$. Then $\lambda$ is algebraic over $k$, so $\lambda \in k_2$ by the first step. The group $\operatorname{Gal}(k_2/L)$ acts on $F_2 = F \otimes_k k_2$ through the second factor, and it fixes $F \otimes_k L = F[L]$. So $\lambda \in k_2^{\operatorname{Gal}(k_2/L)} = L$.

In general, $L$ is the union of its subfields $L_j$ of finite degree over $k$, and $F \otimes_k L$ is the union of the subrings $F \otimes_k L_j$. The map $F \otimes_k L \to F[L]$ is injective on each of them, so it is injective, and it is onto. Let $\lambda \in F[L]$ be algebraic over $L$. Then $\lambda \in F[L_j]$ for some $j$, and $\lambda$ is algebraic over $L_j$, so $\lambda \in L_j \subseteq L$. Finally, a transcendence basis $x$ of $F/k$ stays algebraically independent over the algebraic extension $L$ of $k$, $F[L]$ is algebraic over $L(x)$, and $F[L]$ is generated over $L$ by finitely many generators of $F$ over $k$. $\square$

**Proposition 14.20.2 (split extensions lie in the henselization).** Assume that $k$ is algebraically closed in $F$. Let $k_1$ be a finite extension of $k$ inside $\bar k$, and let $\nu_1$ be a valuation of $F_1 = F[k_1]$ that extends $\nu$, such that for each $\lambda \in k_1$ there is an $a \in \mathcal{O}_\nu$ with $\lambda - a \in \mathfrak{m}_{\nu_1}$. Then there is an $F$-embedding $\iota \colon F_1 \to h(F)$ with $w \circ \iota = \nu_1$. So $\nu_1$ has the value group $\Gamma$ and the residue field $\kappa_\nu$, and $\iota(F_1)$ is an extension of $F$ of degree $[k_1 : k]$ inside $h(F)$.

Status: proved here, given Lemma 14.20.1, Proposition 14.13.3 and fact (a) of Section 3.45.

Lean: not in Lean.

*Proof.* The field $k_1$ is separable over $k$, because $k$ is perfect. Write $k_1 = k(\theta)$, and let $P \in k[X]$ be the minimal polynomial of $\theta$. By Lemma 14.20.1, $F_1 \cong F \otimes_k k_1$ is a field, so $P$ is irreducible over $F$, and $F_1 \cong F[X]/(P)$.

Choose $a \in \mathcal{O}_\nu$ with $\theta - a \in \mathfrak{m}_{\nu_1}$, and let $\xi \in \kappa_\nu$ be the residue of $a$. Then $\xi$ is the residue of $\theta$, so $P(\xi) = 0$ in $\kappa_\nu$. The element $P'(\theta)$ is a nonzero element of $k_1$, because $P$ is separable, so its residue $P'(\xi)$ is not $0$. So $\xi$ is a simple root of the reduction of $P$. The coefficients of $P$ lie in $k \subseteq \mathcal{O}_w$. Since $h(F)$ is henselian with residue field $\kappa_\nu$, there is $\theta' \in \mathcal{O}_w$ with $P(\theta') = 0$ and residue $\xi$. Let $\iota \colon F_1 \to h(F)$ be the $F$-embedding with $\iota(\theta) = \theta'$, and put $\mu = w \circ \iota$, a valuation of $F_1$ that extends $\nu$.

We show $\mu = \nu_1$. Let $k_2$ be a finite Galois extension of $k$ inside $\bar k$ with $k_1 \subseteq k_2$, with group $H$, and put $F_2 = F[k_2]$. Let $\nu_2$ and $\mu_2$ be valuations of $F_2$ that extend $\nu_1$ and $\mu$. By Proposition 14.13.3, part 3, $\mu_2 = \nu_2 \circ \sigma^{-1}$ for some $\sigma \in H$. We have $\mu(\theta - a) = w(\theta' - a) > 0$, because $\theta'$ and $a$ have the same residue. So $\nu_2(\sigma^{-1}(\theta) - a) > 0$. We also have $\nu_2(\theta - a) > 0$. So $\sigma^{-1}(\theta) - \theta \in \mathfrak{m}_{\nu_2} \cap k_2 = 0$. So $\sigma^{-1}$ fixes $\theta$, so it fixes $k_1$ and $F_1$ pointwise. For $b \in F_1$ we get $\mu(b) = \nu_2(\sigma^{-1}(b)) = \nu_2(b) = \nu_1(b)$.

Since $h(F)$ is an immediate extension of $F$, the value group of $\nu_1$ lies between $\Gamma$ and $\Gamma$, and its residue field lies between $\kappa_\nu$ and $\kappa_\nu$. The degree is $[F_1 : F] = [k_1 : k]$ by Lemma 14.20.1. $\square$

The classical form of this fact is the description of the henselization as the fixed field of a decomposition group in the separable closure [KK09, Section 2, after Lemma 2.1]. Proposition 14.20.2 is its finite part for the constants, and we prove it directly.

**Corollary 14.20.3 (the split descent is a descent inside the henselization).** Let $p$ be a prime and $n \ge 0$.

1. Let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ (Definition 14.13.9, part 2), let $\iota$ be as in Proposition 14.20.2, and put $F' = \iota(F_1)$ and $\nu' = w|_{F'}$. Then $\nu_1$ has a uniformizing model over $k_1$ for $Z$ if and only if $\nu'$ has a uniformizing model for $Z$ in the sense of Section 14.15. So the instance holds if and only if this holds: if $\nu'$ has a uniformizing model for $Z$, then $\nu$ has a uniformizing model over $k$ for $Z$.
2. $\mathrm{D}^{\mathrm{spl}}_n(p)$ holds if and only if this statement holds: for each perfect field $k$ of characteristic $p$, each function field $F/k$ of transcendence degree $n$ with $k$ algebraically closed in $F$, each valuation $\nu$ of $F/k$, each field $k' \subseteq h(F)$ of finite degree over $k$, and each finite $Z \subseteq \mathcal{O}_\nu$, if $\nu' = w|_{F[k']}$ has a uniformizing model for $Z$, then $\nu$ has a uniformizing model over $k$ for $Z$. The same holds for $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ and the valuations of reduced type.

Status: proved here, given Proposition 14.20.2, Lemma 14.20.1, Lemma 14.13.5 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* 1. The map $\iota$ is an isomorphism of valued fields from $(F_1, \nu_1)$ onto $(F', \nu')$ over $F$, so it is enough to compare the models over $k_1$ and over $k$ of $\nu_1$. A finitely generated $k_1$-algebra is a finitely generated $k$-algebra, because $k_1$ is finite over $k$. Conversely, let $B$ be a finitely generated $k$-subalgebra of $\mathcal{O}_{\nu_1}$ with fraction field $F_1$ and $Z \subseteq B$, and assume that the local ring $R$ of $B$ at the center of $\nu_1$ is regular. Then $R$ is factorial [Mat, Theorem 20.3], so it is normal. The field $k_1 \subseteq F_1$ is integral over $k \subseteq R$, so $k_1 \subseteq R$. So $B \subseteq B[k_1] \subseteq R$, and by Lemma 14.13.5, part 2, the local ring of $B[k_1]$ at the center of $\nu_1$ is $R$. So $B[k_1]$ is a uniformizing model over $k_1$ for $Z$.

2. By part 1, each instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ is an instance of the statement. Conversely, let $k' \subseteq h(F)$ be finite over $k$. It is separable over $k$. Choose a $k$-embedding of $k'$ into $\bar k$, with image $k_1$. By Lemma 14.20.1, $F \otimes_k k'$ is a field, so the map $F \otimes_k k' \to F[k']$ is an isomorphism. This gives an isomorphism $F_1 \cong F \otimes_k k_1 \cong F[k']$ over $F$. Let $\nu_1$ be the valuation of $F_1$ that corresponds to $w|_{F[k']}$. Each $\lambda \in k'$ lies in $\mathcal{O}_w$, and its residue lies in $\kappa_w = \kappa_\nu$, so $(k, k_1, F, \nu, \nu_1, Z)$ is an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$. Part 1 applies. The valuation $\nu$ is the same in both statements, so the reduced forms correspond. $\square$

So $\mathrm{D}^{\mathrm{spl}}_n(p)$ is statement 2 of Remark 14.14.16 for one set $Z$ at a time, for the extensions of $F$ inside $h(F)$ that constants generate. For one such extension $F'$, Definition 14.15.8 states the descent for all sets at once, HD($F'/F$), and Corollary 14.15.9 derives it from Iso($F'/F$). Corollary 14.20.16 makes the relation between $\mathrm{D}^{\mathrm{spl}}_n(p)$ and the statements HD($F'/F$) exact.

### The full decomposition field

**Definition 14.20.4 (the full decomposition field).** Assume that $k$ is algebraically closed in $F$, and let $\nu^\infty$ be a valuation of $F^\infty = F[\bar k]$ that extends $\nu$. The *full decomposition field* of $\nu^\infty$ is $k_s = \{\lambda \in \bar k : \operatorname{res}_{\nu^\infty}(\lambda) \in \kappa_\nu\}$. We put $F_s = F[k_s]$ and $\nu_s = \nu^\infty|_{F_s}$.

Status: a definition.

Lean: not in Lean.

**Lemma 14.20.5 (the full decomposition field).** Assume that $k$ is algebraically closed in $F$, and let $\nu^\infty$, $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4.

1. $k_s$ is a field with $k \subseteq k_s \subseteq \bar k$, and $\operatorname{res}_{\nu^\infty}$ maps $k_s$ isomorphically onto $k_\nu$. So $[k_s : k] = [k_\nu : k]$.
2. For each finite Galois extension $k_2$ of $k$ inside $\bar k$, the decomposition field of $\nu_2 = \nu^\infty|_{F[k_2]}$ (Definition 14.13.2) is $k_2 \cap k_s$.
3. $\nu$ has exactly one extension to $F[\bar k]$ if and only if $k_s = k$, if and only if $k_\nu = k$.
4. $\nu_s$ has the value group $\Gamma$ and the residue field $\kappa_\nu$. The field $k_s$ is perfect and algebraically closed in $F_s$, and $F_s/k_s$ is a function field of transcendence degree $n$. The image of $k_s$ in $\kappa_\nu$ is algebraically closed in $\kappa_\nu$, and $\nu^\infty$ is the only extension of $\nu_s$ to $F_s[\bar k] = F[\bar k]$.
5. If $k_\nu$ is finite over $k$, then $k_s$ is finite over $k$, and Proposition 14.20.2 applies to $k_1 = k_s$ and $\nu_1 = \nu_s$. So $F_s$ embeds into $h(F)$ over $F$, compatibly with the valuations, as an extension of degree $[k_\nu : k]$. If $d = 0$, that is, if $\kappa_\nu$ is algebraic over $k$, then $k_\nu = \kappa_\nu$.

Status: proved here, given Proposition 14.13.3, Lemma 14.20.1 and Proposition 14.20.2.

Lean: not in Lean.

*Proof.* 1. The map $\operatorname{res} = \operatorname{res}_{\nu^\infty}$ is an injective homomorphism on $\bar k$, and $k_s$ is the inverse image of the subfield $\kappa_\nu \cap \operatorname{res}(\bar k)$. So $k_s$ is a field, and $k \subseteq k_s$. Each element of $\operatorname{res}(k_s)$ is algebraic over $k$ and lies in $\kappa_\nu$, so $\operatorname{res}(k_s) \subseteq k_\nu$. Let $\beta \in k_\nu$, with minimal polynomial $P \in k[X]$. In $\bar k[X]$ we have $P = \prod_i (X - \lambda_i)$. Applying $\operatorname{res}$ gives $P = \prod_i (X - \operatorname{res}(\lambda_i))$ in $\kappa_{\nu^\infty}[X]$. Since $P(\beta) = 0$, we get $\beta = \operatorname{res}(\lambda_i)$ for some $i$, and then $\lambda_i \in k_s$.

2. By Definition 14.13.2, the decomposition field is the set of $\lambda \in k_2$ with $\operatorname{res}_{\nu_2}(\lambda) \in \kappa_\nu$, and $\operatorname{res}_{\nu_2}$ is the restriction of $\operatorname{res}_{\nu^\infty}$.

3. The second equivalence is part 1. Assume $k_s \ne k$, and let $\lambda \in k_s \setminus k$. Let $k_2$ be a finite Galois extension of $k$ inside $\bar k$ with $\lambda \in k_2$. By part 2, the decomposition field of $\nu_2 = \nu^\infty|_{F[k_2]}$ contains $\lambda$, so it is not $k$. By Proposition 14.13.3, part 5, $\nu$ has at least two extensions to $F[k_2]$, and each of them extends to $F[\bar k]$. Conversely, let $\mu \ne \mu'$ be two extensions of $\nu$ to $F[\bar k]$. Their valuation rings differ, so there is a $b \in F[\bar k]$ that lies in one of them and not in the other. Then $b \in F[k_2]$ for a finite Galois extension $k_2$ of $k$, and $\nu$ has two extensions to $F[k_2]$. By Proposition 14.13.3, parts 3 and 5, the decomposition field of $\nu_2 = \nu^\infty|_{F[k_2]}$ is not $k$, so $k_s \ne k$ by part 2.

4. Let $b \in F_s^\times$. Then $b \in F[k_1]$ for a field $k_1 \subseteq k_s$ of finite degree over $k$. Let $k_2$ be a finite Galois extension of $k$ with $k_1 \subseteq k_2$. By part 2, $k_1$ lies in the decomposition field of $\nu_2 = \nu^\infty|_{F[k_2]}$, so $F[k_1] \subseteq F_{\mathrm{dec}}$. By Proposition 14.13.3, part 4, $\nu_{\mathrm{dec}}$ has the value group $\Gamma$ and the residue field $\kappa_\nu$. So $\nu_s(b) \in \Gamma$, and if $\nu_s(b) \ge 0$, the residue of $b$ lies in $\kappa_\nu$. Lemma 14.20.1 gives the claims on $k_s$ and $F_s$. The image $k_\nu$ of $k_s$ is algebraically closed in $\kappa_\nu$, because $k_\nu$ is the algebraic closure of $k$ in $\kappa_\nu$. The field $\bar k$ is an algebraic closure of the perfect field $k_s$. The full decomposition field of $\nu^\infty$ over $(F_s, \nu_s)$ is $\{\lambda \in \bar k : \operatorname{res}(\lambda) \in \kappa_{\nu_s} = \kappa_\nu\} = k_s$. So part 3, applied to $k_s$, $F_s$ and $\nu_s$, shows that $\nu_s$ has exactly one extension to $F[\bar k]$.

5. The first claim is part 1. The hypothesis of Proposition 14.20.2 holds by the definition of $k_s$, and the degree is $[k_s : k] = [k_\nu : k]$. If $\kappa_\nu$ is algebraic over $k$, then its algebraic closure $k_\nu$ is all of $\kappa_\nu$. $\square$

So the number of extensions of $\nu$ to $F[\bar k]$ is controlled by the constants in the residue field. In particular, the reduced type does not force a unique extension: $k_\nu = \kappa_\nu$ when $d = 0$, and $\kappa_\nu \ne k$ in general.

### The Galois half as a rational descent and a split descent

**Definition 14.20.6 (the rational descent).** Let $p$ be a prime and $n \ge 0$.

1. $\mathrm{D}^{\mathrm{rat}}_n(p)$ is the statement: for each perfect field $K$ of characteristic $p$, each function field $F/K$ of transcendence degree $n$ with $K$ algebraically closed in $F$, each valuation $\nu$ of $F/K$ such that $K$ is algebraically closed in $\kappa_\nu$, and each finite $Z \subseteq \mathcal{O}_\nu$: if the unique extension $\nu^\infty$ of $\nu$ to $F[\bar K]$ (Lemma 14.20.5, part 3) has local uniformization over $\bar K$, then $\nu$ has a uniformizing model over $K$ for $Z$.
2. $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ is the same statement for $n = 4$ and the valuations $\nu$ of reduced type over $K$ (Corollary 14.10.20). For such $\nu$ we have $d = 0$, so $\kappa_\nu$ is algebraic over $K$, and the hypothesis on $\kappa_\nu$ says $\kappa_\nu = K$.

Status: definitions.

Lean: not in Lean.

**Theorem 14.20.7 (the Galois half as a rational descent and a split descent).** Let $p$ be a prime and $n \ge 0$.

1. $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ implies $\mathrm{D}^{\mathrm{rat}}_n(p)$, and $\mathrm{D}^{\mathrm{Gal},\mathrm{in},\mathrm{red}}_4(p)$ implies $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$.
2. $\mathrm{LU}^{\mathrm{ac}}(p, n)$, $\mathrm{D}^{\mathrm{rat}}_n(p)$ and $\mathrm{D}^{\mathrm{spl}}_n(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, n)$.
3. $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ imply $\mathrm{LU}^{\mathrm{perf}}(p, 4)$.
4. Assume $\mathrm{LU}^{\mathrm{ac}}(p, 4)$. Then $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ holds if and only if $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ both hold. So $\mathrm{G}(p)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$.

Status: proved here, given Lemma 14.10.1, Proposition 14.13.3, Lemma 14.20.5 and Corollary 14.5.8. Parts 3 and 4 also use Proposition 13.11.8, with its status, as in the proof of Corollary 14.10.20.

Lean: not in Lean.

*Proof.* 1. Take an instance $(K, F, \nu, Z)$ of $\mathrm{D}^{\mathrm{rat}}_n(p)$ whose hypothesis holds. By Lemma 14.10.1 with $k^\infty = \bar K$, there is a finite extension $K_2$ of $K$ inside $\bar K$ such that for each finite extension $K_3$ of $K_2$ inside $\bar K$ there is a uniformizing model over $K_3$ for $Z$ of $\nu^\infty|_{F[K_3]}$. Let $K_3$ be the Galois closure of $K_2$ over $K$. It is finite and Galois, because $K$ is perfect. Each extension of $\nu$ to $F[K_3]$ extends to $F[\bar K]$, so $\nu$ has exactly one extension to $F[K_3]$. So $(K, K_3, F, \nu, \nu^\infty|_{F[K_3]}, Z)$ is an instance of $\mathrm{D}^{\mathrm{Gal},\mathrm{in}}_n(p)$ whose hypothesis holds, and it gives a uniformizing model over $K$ for $Z$. The valuation $\nu$ is the same, so the reduced forms correspond.

2. Let $k$ be perfect, let $F/k$ be a function field of transcendence degree $n$, let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. By Corollary 14.5.8 we may assume that $k$ is algebraically closed in $F$. Let $\nu^\infty$ be an extension of $\nu$ to $F[\bar k]$. It is a valuation of the function field $F[\bar k]/\bar k$ of transcendence degree $n$, so it has local uniformization over $\bar k$ by $\mathrm{LU}^{\mathrm{ac}}(p, n)$. Let $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4. By Lemma 14.20.5, part 4, $k_s$ is perfect, $F_s/k_s$ is a function field of transcendence degree $n$, $k_s$ is algebraically closed in $F_s$ and in $\kappa_{\nu_s}$, and $\nu^\infty$ is the unique extension of $\nu_s$ to $F_s[\bar k]$. So $\mathrm{D}^{\mathrm{rat}}_n(p)$ applies to $(k_s, F_s, \nu_s, Z_s)$ for each finite $Z_s \subseteq \mathcal{O}_{\nu_s}$, and $\nu_s$ has local uniformization over $k_s$. By Lemma 14.10.1 with $k^\infty = k_s$, there is a field $k_1 \subseteq k_s$ of finite degree over $k$ such that $\nu_1 = \nu_s|_{F[k_1]}$ has a uniformizing model over $k_1$ for $Z$. For each $\lambda \in k_1$, the residue of $\lambda$ lies in $\kappa_\nu$. Choose $a \in \mathcal{O}_\nu$ with the same residue. Then $\lambda - a \in \mathfrak{m}_{\nu^\infty} \cap F[k_1] = \mathfrak{m}_{\nu_1}$. So $(k, k_1, F, \nu, \nu_1, Z)$ is an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ whose hypothesis holds, and it gives a uniformizing model over $k$ for $Z$.

3. Run the proof of part 2 with $n = 4$. If $\nu$ is not of reduced type over $k$, Proposition 13.11.8 gives a uniformizing model over $k$ for $Z$ directly. Otherwise, at the rational step, if $\nu_s$ is not of reduced type over the perfect field $k_s$, Proposition 13.11.8 gives a uniformizing model over $k_s$ for each $Z_s$ directly. If $\nu_s$ is of reduced type over $k_s$, then $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ applies. At the split step, $\nu$ is of reduced type, so $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ applies.

4. If $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ holds, it gives the conclusion of each instance of both statements, because their base fields are perfect. The converse is part 3. For the last claim, if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies the three statements, then part 3 and Corollary 14.10.20, part 1, give $\mathrm{LU}(p, 4)$ from $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, and that is $\mathrm{G}(p)$. Conversely, $\mathrm{G}(p)$ and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ give $\mathrm{LU}(p, 4)$, and it gives the conclusion of each instance. $\square$

So, given $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, the statement $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, the pair of Proposition 14.13.10, part 3, and the pair of Theorem 14.20.7, part 4, are each equivalent to $\mathrm{LU}^{\mathrm{perf}}(p, 4)$. The rational descent is the inert descent at its smallest: the field of constants is algebraically closed in the residue field, and for the reduced type the residue field is the field of constants.

**Corollary 14.20.8 (one extension inside the henselization).** Assume that $k$ is algebraically closed in $F$, let $\nu^\infty$ be as in Definition 14.20.4, and assume that $k_\nu$ is finite over $k$. Let $\iota \colon F_s \to h(F)$ be as in Lemma 14.20.5, part 5, and put $F' = \iota(F_s)$ and $\nu' = w|_{F'}$. So $F'$ is an extension of $F$ of degree $[k_\nu : k]$ inside $h(F)$.

1. If $\nu_s$ has local uniformization over $k_s$, then $\nu'$ has local uniformization on $F'$ in the sense of Section 14.15.
2. If $\nu^\infty$ has local uniformization over $\bar k$ and the instances $(k_s, F_s, \nu_s, Z_s)$ of $\mathrm{D}^{\mathrm{rat}}_n(p)$ hold for each finite $Z_s \subseteq \mathcal{O}_{\nu_s}$, then $\nu'$ has local uniformization on $F'$.
3. In the case of part 2, HD($F'/F$) gives local uniformization of $\nu$ over $k$, and so does Iso($F'/F$).

Status: proved here, given Corollary 14.20.3, Lemma 14.20.5 and Corollary 14.15.9.

Lean: not in Lean.

*Proof.* 1. Let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite. A uniformizing model over $k_s$ for $\iota^{-1}(Z')$ of $\nu_s$ is a finitely generated $k$-algebra, because $k_s$ is finite over $k$, and its image under $\iota$ is a uniformizing model for $Z'$ of $\nu'$. 2. By Lemma 14.20.5, part 4, the data $(k_s, F_s, \nu_s)$ satisfy the hypotheses of $\mathrm{D}^{\mathrm{rat}}_n(p)$, so $\nu_s$ has local uniformization over $k_s$, and part 1 applies. 3. This is Definition 14.15.8 and Corollary 14.15.9. $\square$

So, for a valuation with $k_\nu$ finite over $k$, the Galois descent from $\bar k$ to $k$ reduces to the rational instances over $k_s$ and to the isolation statement Iso($F'/F$) for one explicit extension $F'/F$ inside $h(F)$. For a valuation of reduced type with $\kappa_\nu$ finite over $k$, its degree is $[\kappa_\nu : k]$. Iso($F'/F$) does not follow from the results of this volume, and the next part shows how far the methods of Sections 14.13 and 14.15 go.

### Isolation at the center

**Proposition 14.20.9 (isolation from the exceptional divisor).**

1. In the setting of Section 14.15, let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite with $F' = F(Z')$, let $A$ be adapted to $Z'$, and let $Z \subseteq A$ be finite. Let $I' \subseteq A'$ be a nonzero ideal, let $f$ be $\nu'$-minimal in $I'$, and put $R = \mathcal{O}(A', I', \nu')$. Assume that $R$ is regular and that $\mathfrak{p}'R \subseteq \sqrt{fR}$. Then $\nu$ has a uniformizing model $B \supseteq A$ for $Z$.
2. In the setting of Section 14.13, assume that $k$ is algebraically closed in $F$. Let $A$ be an affine model of $\nu$ over $k$ with $Z \subseteq A$ that satisfies condition (C) of Lemma 14.13.4. Let $I_2 \subseteq A_2$ be a nonzero ideal that is stable under $H_{\nu_2}$, let $f$ be $\nu_2$-minimal in $I_2$, and put $R_2 = \mathcal{O}(A_2, I_2, \nu_2)$. Assume that $R_2$ is regular and that $x_2R_2 \subseteq \sqrt{fR_2}$. Then $\nu$ has a uniformizing model $B \supseteq A$ over $k$.
3. In part 1, the condition $\mathfrak{p}'R \subseteq \sqrt{fR}$ holds if and only if there is an $N \ge 1$ such that $f$ is $\nu'$-minimal in $I' + \mathfrak{p}'^N$ and $\mathcal{O}(A', I' + \mathfrak{p}'^N, \nu') = R$.

Status: proved here, given Theorem 14.15.6, Theorem 14.13.6, Lemma 14.13.4, Lemma 14.13.5 and [Mat, Theorem 9.3].

Lean: not in Lean.

*Proof.* 1. Let $g_1, \dots, g_m$ generate $\mathfrak{p}'$. By the hypothesis there is an $e \ge 1$ with $g_i^e \in fR$ for each $i$. Put $N = m(e - 1) + 1$. Each monomial of degree $N$ in the $g_i$ has an exponent at least $e$, so $\mathfrak{p}'^N \subseteq fR$. Put $J = I' + \mathfrak{p}'^N$. For $g \in \mathfrak{p}'^N$ we have $g/f \in R \subseteq \mathcal{O}_{\nu'}$, so $\nu'(g) \ge \nu'(f)$. So $f$ is $\nu'$-minimal in $J$. Put $C_1 = A'[I'/f]$ and $C_2 = A'[J/f]$. The ring $C_2$ is generated by $C_1$ and the elements $g/f$ with $g \in \mathfrak{p}'^N$, and these lie in $R$. So $C_1 \subseteq C_2 \subseteq R$, and $R$ is the local ring of $C_1$ at the center of $\nu'$. By Lemma 14.13.5, part 2, the local ring of $C_2$ at the center of $\nu'$ is $R$, so $\mathcal{O}(A', J, \nu') = R$ is regular. The ideal $J$ has (Iso): if $J \subseteq \mathfrak{q}$ for another prime $\mathfrak{q}$ over $\mathfrak{p}$, then $\mathfrak{p}'^N \subseteq \mathfrak{q}$, so $\mathfrak{p}' \subseteq \mathfrak{q}$, and this contradicts incomparability [Mat, Theorem 9.3]. Theorem 14.15.6 gives $B$.

2. The same argument with $x_2$ in place of $\mathfrak{p}'$ gives $J = I_2 + x_2^N$ with $\mathcal{O}(A_2, J, \nu_2) = R_2$. The ideal $x_2$ is stable under $H_{\nu_2}$, because each $\tau \in H_{\nu_2}$ maps $\mathcal{O}_{\nu_2}$ and $A_2$ onto themselves. So $J$ has (a). Let $\sigma \in H \setminus H_{\nu_2}$. If $J \subseteq \sigma(x_2)$, then $x_2 \subseteq \sigma(x_2)$. Both primes lie over $x$, so they are equal by Lemma 14.13.4, part 2, and this contradicts Lemma 14.13.4, part 4. So $J$ has (b), and Theorem 14.13.6 gives $B$.

3. One direction is the first half of the proof of part 1. Conversely, if $f$ is $\nu'$-minimal in $J = I' + \mathfrak{p}'^N$ and $\mathcal{O}(A', J, \nu') = R$, then $g/f \in R$ for each $g \in \mathfrak{p}'^N$. So $\mathfrak{p}'^N R \subseteq fR$, and $\mathfrak{p}'R \subseteq \sqrt{fR}$. $\square$

The condition $\mathfrak{p}'R \subseteq \sqrt{fR}$ says that each prime of $R$ that contains $f$ contains $\mathfrak{p}'$. In geometric terms: near the center of $\nu'$ on the blow-up, the exceptional divisor of the chart maps into the closure of the point $\mathfrak{p}'$. If $I'$ has radical $\mathfrak{p}'$, then $\mathfrak{p}'^M \subseteq I'$ for some $M$, and $I'R = fR$, so the condition holds. So part 1 contains Corollary 14.15.7, part 2, and part 2 contains Corollary 14.13.8, part 3. By part 3, the condition is exactly what the device of Remark 14.13.14, part 2, needs. The form of Iso($F'/F$) with this extra condition on $I'$ is the punctual local uniformization of Remark 14.13.14, part 2, and it is open.

**Example 14.20.10 (a regular blow-up through two conjugate centers).** Let $p$ be odd, $k = \mathbb{F}_p$, let $c \in k$ be a nonsquare, $\gamma = \sqrt c$, and $k_1 = k(\gamma) = \mathbb{F}_{p^2}$. Let $F = k(x, y, w)$, so $F_1 = F[k_1] = k_1(x, y, w)$. Put $u = x - \gamma$ and $z = y - \gamma(x^2 - c)$. Then $u, z, w$ are algebraically independent over $k_1$ and $F_1 = k_1(u, z, w)$. Let $\nu_1$ be the monomial valuation of $F_1/k_1$ with $\nu_1(u) = 1$, $\nu_1(z) = 7$ and $\nu_1(w) = 5$, and let $\nu = \nu_1|_F$. The residue of $x$ is $\gamma$, so the residue of each element of $k_1$ lies in $\kappa_\nu$, and $(k, k_1, F, \nu, \nu_1)$ are data of the split descent. The residue field has transcendence degree $2$ over $k$, so $\nu$ is not of reduced type. The example shows only the shape of the problem.

1. Let $A = k[x, y, w]$. Its center is $x = (x^2 - c, y, w)$, because $\nu(x + \gamma) = 0$, $\nu(x^2 - c) = 1$ and $\nu(y) = \min(7, 1) = 1$. The ring $A_1 = A[k_1] = k_1[u, z, w]$ has two primes over $x$: the center $x_1 = (u, z, w)$ of $\nu_1$ and its conjugate $\sigma(x_1) = (x + \gamma, y, w)$.
2. The ideal $I_1 = (z, w)$ has the $\nu_1$-minimal element $w$, and its chart $k_1[u, z, w][z/w] = k_1[u, w, t]$, with $t = z/w$ and $\nu_1(t) = 2$, is a polynomial ring, regular at the center $(u, w, t)$. But $I_1 \subseteq \sigma(x_1)$, because $z = y - \gamma(x + \gamma)u$. So $I_1$ has neither (Iso) nor (b).
3. The trace $I_1 \cap A$ is $(f, w)$ with $f = y^2 - c(x^2 - c)^2 = z \cdot \sigma(z)$ and $\nu(f) = 7 + 1 = 8 > 5 = \nu(w)$. Its chart $A[f/w] \cong k[x, y, w, T]/(wT - f)$ has its center at the maximal ideal $(x^2 - c, y, w, T)$, and $wT - f$ lies in the square of that ideal. So the trace has a blow-up that is singular at the center of $\nu$.
4. The map $k[x]/((x^2 - c)^7) \to k_1[x]/((x - \gamma)^7)$ is injective, and both sides have dimension $14$ over $k$, so it is onto. Choose $g \in k[x]$ with $g \equiv \gamma$ modulo $(x - \gamma)^7$, and put $h = y - g(x)(x^2 - c) \in A$. Then $h - z = (\gamma - g)(x^2 - c)$ has value at least $8$, so $\nu(h) = 7$. The ring $A = k[x, h, w]$ is a polynomial ring, and the chart $A[h/w] = k[x, w, h/w]$ of the ideal $(h, w)$ of $A$ is regular at its center.

So a regular blow-up of the split model over $k_1$ need not be isolated, and its trace on $A$ need not have a regular blow-up. In this example an approximation of $z$ by an element of $A$ repairs it. Example 14.15.10 shows the same effect with a power series in place of the constant $\gamma$.

**Remark 14.20.11 (the rational descent and the literature).** In an instance of the rational descent, $\nu$ has one extension $\nu_2$ to each $F_2 = F[k_2]$, so $H_{\nu_2} = H$, condition (b) of Theorem 14.13.6 is empty, and Proposition 14.13.16, part 2, makes the instance equivalent to the existence of an $H$-stable ideal with a regular blow-up. Temkin calls the problem for a finite valued extension $K/L$ the descent local uniformization [Tem13, Section 1.4]: given an affine model $Y$ of $L$, find a refinement $Y'$ of $Y$ such that $K$ is centered on a regular point of the normalization of $Y'$ in $K$. He notes that for $K/L$ Galois with group $G$ this is equivalent to finding a $G$-equivariant local uniformization of $K$ that refines the normalization of $Y$, and that a toric example of Abhyankar shows that classical simultaneous local uniformization of $K$ and $L$ is impossible in general [Tem13, Section 1.4]. For $K = F_2$ and $L = F$ the descent local uniformization is the rational descent, and the equivariant form is the inert half of $\mathrm{IEU}(p)$. Temkin proves a logarithmic form of simultaneous inseparable uniformization for valuations of height one [Tem13, Theorem 4.1.1]. We know no form of these results that gives $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$. For the split descent, Section 14.21 proves the equivalence of Temkin for Galois extensions inside the henselization: if $k_s/k$ is Galois, then HD($F_s/F$) is equivalent to the equivariant statement EqLU($F_s/F$) (Corollary 14.21.9, Remark 14.21.13).

### Adjoining a p-th root to a regular local ring

**Lemma 14.20.12 (the $p$-th root test).** Let $(R, \mathfrak{m}, K)$ be a regular local ring of characteristic $p$ and dimension $e$, let $b \in R$, and put $S = R[T]/(T^p - b)$. Write $\bar b$ for the image of $b$ in $K$.

1. If $\bar b \notin K^p$, then $S$ is a regular local ring with the maximal ideal $\mathfrak{m}S$.
2. If $\bar b = \bar c^p$ with $c \in R$, then $S$ is a local ring with the maximal ideal $(\mathfrak{m}, T - c)S$, and $S$ is regular if and only if $b - c^p \notin \mathfrak{m}^2$. This condition does not depend on the choice of $c$.

Status: proved here, given [Mat, Section 9].

Lean: part 1 is `Singularity.Algebra.isRegularLocalRing_adjoinRoot_X_pow_sub_C_of_forall_pow_ne` and `Singularity.Algebra.maximalIdeal_adjoinRoot_X_pow_sub_C_of_forall_pow_ne`, and it does not need the characteristic $p$. Part 2 is proved (tamnd/singularity-lean#702). `Singularity.T0ExceptionalPrimes.isLocalRing_adjoinRoot_of_residue_eq_pow` proves that $S$ is a local ring, and `Singularity.T0ExceptionalPrimes.maximalIdeal_adjoinRoot_of_residue_eq_pow` proves that its maximal ideal is $(\mathfrak{m}, T - c)S$. `Singularity.T0ExceptionalPrimes.isRegularLocalRing_adjoinRoot_iff` proves that $S$ is regular if and only if $b - c^p \notin \mathfrak{m}^2$, and `Singularity.T0ExceptionalPrimes.sub_pow_mem_sq_iff` proves that this condition does not depend on the choice of $c$. The Lean statements do not name the dimension $e$. `Singularity.Algebra.ringKrullDim_adjoinRoot_X_pow_sub_C` proves that $S$ has the dimension of $R$.

*Proof.* The ring $S$ is a free $R$-module with the basis $1, T, \dots, T^{p-1}$. So $R \to S$ is injective and $S$ is integral over $R$. So $\dim S = e$, and each maximal ideal of $S$ lies over $\mathfrak{m}$ [Mat, Section 9]. So the maximal ideals of $S$ correspond to the maximal ideals of $S/\mathfrak{m}S = K[T]/(T^p - \bar b)$.

1. The polynomial $T^p - \bar b$ is irreducible over $K$, because $\bar b \notin K^p$. So $S/\mathfrak{m}S$ is a field, $S$ is local with the maximal ideal $\mathfrak{m}S$, and this ideal is generated by $e = \dim S$ elements. So $S$ is regular.

2. In $K[T]$ we have $T^p - \bar b = (T - \bar c)^p$, so $S/\mathfrak{m}S$ is local, and $S$ is local with the maximal ideal $\mathfrak{n} = (\mathfrak{m}, T - c)S$. Put $T' = T - c$ and $b' = b - c^p \in \mathfrak{m}$. Then $T^p - b = T'^p - b'$, so $S = R[T']/(g)$ with $g = T'^p - b'$. Let $N = (\mathfrak{m}, T')R[T']$. We have $N^2 = \mathfrak{m}^2 + \mathfrak{m}T' + T'^2R[T']$, so $N/N^2 \cong \mathfrak{m}/\mathfrak{m}^2 \oplus KT'$ has dimension $e + 1$ over $K$. Since $g \in N$, we get $\mathfrak{n}/\mathfrak{n}^2 \cong N/(N^2 + gR[T'])$. The image of $g$ in $N/N^2$ is the image of $-b'$ in $\mathfrak{m}/\mathfrak{m}^2$, because $T'^p \in N^2$. So $\dim_K \mathfrak{n}/\mathfrak{n}^2$ is $e$ if $b' \notin \mathfrak{m}^2$, and $e + 1$ if $b' \in \mathfrak{m}^2$. Since $\dim S = e$, $S$ is regular if and only if $b' \notin \mathfrak{m}^2$. If $\bar c_1^p = \bar b$ too, then $\bar c_1 = \bar c$, because the Frobenius map of $K$ is injective. So $c_1 = c + \varepsilon$ with $\varepsilon \in \mathfrak{m}$, and $c_1^p = c^p + \varepsilon^p$ with $\varepsilon^p \in \mathfrak{m}^2$. $\square$

Temkin reduces inseparable local uniformization to towers of such extensions and to hypersurfaces of the form $t^p = f(x_1, \dots, x_d)$ [Tem13, Remark 1.3.5, parts (ii) and (iii)]. Lemma 14.20.12 is the test at one point for one such extension.

**Proposition 14.20.13 (stable models and base change).** Assume $a \notin F^p$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. The following are equivalent.

1. There is a uniformizing model $A'$ over $k'$ for $Z$ of $\nu'$ with $D'(A') \subseteq A'$.
2. There is a uniformizing model $A$ over $k$ for $Z$ of $\nu$ such that $A \otimes_k k'$ is regular at the center of $\nu'$.
3. There is a uniformizing model $A$ over $k$ for $Z$ of $\nu$, with local ring $R$ at its center $\mathfrak{q}$ and residue field $\kappa(\mathfrak{q})$, such that $\bar a \notin \kappa(\mathfrak{q})^p$, or $\bar a = \bar c^p$ for some $c \in R$ with $a - c^p \notin \mathfrak{m}_R^2$.

In the inert case, $\bar a \notin \kappa_\nu^p$, each uniformizing model over $k$ satisfies condition 3, so the conclusion of the instance for $Z$ holds if and only if condition 1 holds. This is Corollary 14.12.9, part 3.

Status: proved here, given Proposition 14.10.8, Lemma 14.10.9 and Lemma 14.20.12.

Lean: not in Lean.

*Proof.* Let $A$ be an affine model of $\nu$ over $k$, and put $A' = A[\alpha] \subseteq F'$. Since $a \notin F^p$, the ring $F \otimes_k k' = F[T]/(T^p - a)$ is the field $F'$, and $A \otimes_k k' = A[T]/(T^p - a) \to F'$ is injective with image $A'$. So $A' = \bigoplus_{j < p} A\alpha^j$ and $A' \cap F = A$. By Lemma 14.10.9, part 4, the center $\mathfrak{q}'$ of $\nu'$ on $A'$ is the only prime over $\mathfrak{q}$, and $A'_{\mathfrak{q}'} = A' \otimes_A R = R[T]/(T^p - a)$. By Lemma 14.20.12 with $b = a$, this ring is regular if and only if condition 3 holds for $A$. So conditions 2 and 3 are equivalent.

If condition 1 holds, Proposition 14.10.8 shows that $A = A' \cap F$ is a uniformizing model over $k$ for $Z$ and that $A \otimes_k k' \to A'$ is an isomorphism, so condition 2 holds. If condition 2 holds, then $A' = A[\alpha]$ is a finitely generated $k'$-algebra with fraction field $F'$, it lies in $\mathcal{O}_{\nu'}$, it contains $Z$, and it is regular at its center. It is stable under $D'$, because $D'(\sum_j b_j\alpha^j) = \sum_j jb_j\alpha^{j-1}$ for $b_j \in A$. So condition 1 holds. In the inert case, $\kappa(\mathfrak{q}) \subseteq \kappa_\nu$, so $\bar a \notin \kappa(\mathfrak{q})^p$. $\square$

So the obstruction to the stable form is the difference between a regular model and a model that stays regular after the base change to $k'$, a model that is geometrically regular along $k'/k$. The next example shows that this obstruction occurs for a valuation of reduced type.

**Example 14.20.14 (a residual step with $\bar a \in \kappa^p$ of reduced type).** Let $k = \mathbb{F}_p(s, t)$ with $s$ and $t$ algebraically independent over $\mathbb{F}_p$, and put $\tau = t^{1/p}$, $\sigma = s^{1/p}$, $a = t$, $\alpha = \tau$ and $k' = k(\tau)$. Then $[k(\tau, \sigma) : k] = p^2$. The field $k(x)$ is countable and $x k[[x]]$ is not, so there are $\psi_1, \psi_2, \psi_3 \in x k[[x]]$ that are algebraically independent over $k(x)$. In the field $k(\tau, \sigma)((x))$, with the valuation $\operatorname{ord}_x$, put $y = \tau + \sigma x$ and $z_i = \psi_i$. Let $F = k(x, y, z_1, z_2, z_3)$, and let $\nu$ be the restriction of $\operatorname{ord}_x$.

1. $F/k$ has transcendence degree 4. Indeed, $y^p = t + sx^p \in k(x)$, so $y$ is algebraic over $k(x)$, and the $\psi_i$ stay algebraically independent over the algebraic extension $k(x, y)$ of $k(x)$.
2. $\Gamma = \mathbb{Z}$ and $\kappa_\nu = k(\tau)$. Indeed, $y \notin k((x))$, because its constant term $\tau$ is not in $k$, and $y^p \in k((x))$. So $M = k((x))(y)$ has degree $p$ over $k((x))$, with the basis $1, y, \dots, y^{p-1}$. Let $c_0, \dots, c_{p-1} \in k((x))$, not all $0$, and let $m$ be the least value $\operatorname{ord}_x(c_j)$. Write $c_j = x^m e_j$ with $e_j \in k[[x]]$. The residue of $\sum_j e_j y^j$ is $\sum_j \bar e_j \tau^j$, and it is not $0$, because $1, \tau, \dots, \tau^{p-1}$ are linearly independent over $k$. So $\operatorname{ord}_x(\sum_j c_j y^j) = m$. So $M$ has the value group $\mathbb{Z}$ and the residue field $k(\tau)$. The field $F$ lies in $M$, $\nu(x) = 1$, and the residue of $y$ is $\tau$.
3. So $\nu$ has rank one, $r = 1$ and $d = 0$, and $\kappa_\nu/k$ is inseparable. So $\nu$ is of reduced type.
4. $\tau \notin F$. Otherwise $\sigma = (y - \tau)/x \in F$, and its residue $\sigma$ lies in $\kappa_\nu = k(\tau)$, which is false. So $a = t \notin F^p$.
5. $F' = F(\tau)$ contains $\sigma = (y - \tau)/x$, so $F' = k(\tau, \sigma)(x, z_1, z_2, z_3)$, with $\nu' = \operatorname{ord}_x$, value group $\mathbb{Z}$ and residue field $k(\tau, \sigma)$. So the step is residual, and $\bar a = t = \tau^p \in \kappa_\nu^p$. The step is not inert.
6. We have $D'(\sigma) = -1/x$, because $D'(y) = D'(x) = 0$. The residue of $\beta = \sigma$ is not in $\kappa_\nu$, so $\beta$ is as in Proposition 14.12.6, and $E_\beta = D'(\beta)^{-1}D' = -xD'$. The ring $A' = k'[\sigma, x, z_1, z_2, z_3] = k(\tau, \sigma)[x, z_1, z_2, z_3]$ is a polynomial ring, it contains $\beta$ and $y$, it is regular at its center $(x, z_1, z_2, z_3)$, and it is stable under $E_\beta$, because $E_\beta(\sigma) = 1$, $E_\beta(\tau) = -x$ and $E_\beta(x) = E_\beta(z_i) = 0$. So Theorem 14.12.8, part 3, applies for each $Z \subseteq A' \cap F$. Directly, $A_0 = k[x, y, z_1, z_2, z_3] \cong k[x, z, Y]/(Y^p - t - sx^p)$ has the center $(x, z_1, z_2, z_3)$ with residue field $k(\tau)$, and it is regular there, because $Y^p - t$ is a member of a regular system of parameters at the maximal ideal $(x, z, Y^p - t)$ of $k[x, z, Y]$, and $sx^p$ lies in the square of that ideal.
7. Let $Z = \{x, y\}$. No uniformizing model over $k'$ for $Z$ of $\nu'$ is stable under $D'$. Indeed, let $A$ be a uniformizing model over $k$ for $Z$, with local ring $R$ at its center. Then $y \in R$, the residue of $y$ is $\tau$, and $\bar a = \bar y^p$. The element $a - y^p = -sx^p$ lies in $\mathfrak{m}_R^2$, because $x \in \mathfrak{m}_R$. By Lemma 14.20.12 the choice of the lift does not matter, so condition 3 of Proposition 14.20.13 fails for $A$. So condition 1 fails.

So, for this valuation of reduced type and this set $Z$, the descent holds, (Mono) holds with $\beta = \sigma$, and the form of (Mono) with $\beta = \alpha$ and $E = D'$ fails. Corollary 14.12.9 shows that the two forms agree in the inert case. This example answers the first question of the list "What this section does not prove" in Section 14.12: a residual step with $\bar a \in \kappa^p$ occurs for a valuation of reduced type.

**Remark 14.20.15 (the two inert halves).** In the inert case of each half the descent is an equivariance problem. For the inseparable half, Corollary 14.12.9 asks for a uniformizing model over $k'$ that is stable under $D'$. For the rational descent, Proposition 14.13.16, part 2, asks for an ideal over $k_2$ that is stable under $H$ and has a regular blow-up. By Exercise 7 of Section 14.12, if $\kappa_\nu/k$ is separable, each step of a tower of $p$-th roots is inert. If $k$ is perfect, $\kappa_\nu/k$ is separable, and the rational descent asks in addition that $k$ be algebraically closed in $\kappa_\nu$. We know no way to produce either kind of stable model from the hypothesis in transcendence degree 4. Example 14.20.14 shows that outside the inert case the stable form must use $E_\beta$ in place of $D'$.

### The split step, HD and ideals at the center

This subsection states two facts about the split half. The first one relates $\mathrm{D}^{\mathrm{spl}}_n(p)$ to the statement HD of Section 14.15. The second one is the local algebra that makes ideals at the center descend along a split step. They are note 32, Proposition 3.3 and Lemma 3.4.

**Corollary 14.20.16 (the split descent and HD).** Let $p$ be a prime and $n \ge 0$. Let $k$ be a perfect field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$ with $k$ algebraically closed in $F$, let $\nu$ be a valuation of $F/k$, let $k' \subseteq h(F)$ be a field of finite degree over $k$, and put $F' = F[k']$ with the valuation $\nu' = w|_{F'}$.

1. If $\mathrm{D}^{\mathrm{spl}}_n(p)$ holds, then HD($F'/F$) holds. If $n = 4$ and $\nu$ is of reduced type, then $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ is enough.
2. Assume that HD($F[k']/F$) holds for all data $k$, $F$, $\nu$ and $k'$ as above. Let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$. If $\nu_1$ has local uniformization over $k_1$, then $\nu$ has local uniformization over $k$.
3. Iso($F'/F$) implies HD($F'/F$). So the statements Iso($F[k']/F$) for all data as above give the conclusion of part 2.

Status: proved here, given Proposition 14.20.2, Corollary 14.20.3 and Corollary 14.15.9. This is note 32, Proposition 3.3, in an exact form.

Lean: not in Lean.

*Proof.* 1. Assume that $\nu'$ has local uniformization on $F'$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Then $Z \subseteq \mathcal{O}_{\nu'}$, so $\nu'$ has a uniformizing model for $Z$. By Corollary 14.20.3, part 2, $\mathrm{D}^{\mathrm{spl}}_n(p)$ gives a uniformizing model over $k$ for $Z$ of $\nu$. So $\nu$ has local uniformization on $F$. The valuation $\nu$ is the same in both statements, so the reduced form is enough when $\nu$ is of reduced type.

2. Let $\iota \colon F_1 \to h(F)$ be the embedding of Proposition 14.20.2, and put $k' = \iota(k_1)$, so $F' = \iota(F_1) = F[k']$ and $\nu' \circ \iota = \nu_1$. Let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite. A uniformizing model over $k_1$ for $\iota^{-1}(Z')$ of $\nu_1$ is a finitely generated $k$-algebra, because $k_1$ is finite over $k$, and $\iota$ maps it to a uniformizing model for $Z'$ of $\nu'$ in the sense of Section 14.15. So $\nu'$ has local uniformization on $F'$, and HD($F'/F$) gives local uniformization of $\nu$ on $F$.

3. This is Corollary 14.15.9. $\square$

Part 2 gives $\mathrm{D}^{\mathrm{spl}}_n(p)$ only for the instances in which $\nu_1$ has local uniformization over $k_1$ for all finite sets at once. The proof of Theorem 14.20.7, part 2, applies $\mathrm{D}^{\mathrm{spl}}_n(p)$ to a field $k_1$ that depends on the set $Z$, with a uniformizing model for $Z$ only. So the statements HD($F[k']/F$) do not replace $\mathrm{D}^{\mathrm{spl}}_n(p)$ in that proof. When $k_\nu$ is finite over $k$, Corollary 14.20.8 avoids this with the single extension $F_s$, and then HD($F_s/F$) is enough. With this precision, the split half is an instance of the descent inside the henselization of Section 14.15. Its difficulty is the difficulty of HD, and it is not a separate question about the ground field.

**Lemma 14.20.17 (ideals at the center along a flat local map).** Let $\varphi \colon (R, \mathfrak{m}, \kappa) \to (S, \mathfrak{n}, \kappa')$ be a local homomorphism of local rings. Assume that $S$ is flat over $R$, that $\mathfrak{m}S = \mathfrak{n}$, and that the map $\kappa \to \kappa'$ is onto, so it is an isomorphism.

1. For each $N \ge 1$, the map $R/\mathfrak{m}^N \to S/\mathfrak{n}^N$ is an isomorphism.
2. $\varphi^{-1}(IS) = I$ for each ideal $I$ of $R$. If $I$ has radical $\mathfrak{m}$, then $IS$ has radical $\mathfrak{n}$. If $J$ is an ideal of $S$ with radical $\mathfrak{n}$, then $\varphi^{-1}(J)$ has radical $\mathfrak{m}$, and if $S$ is Noetherian, then $\varphi^{-1}(J)S = J$. So, if $S$ is Noetherian, $I \mapsto IS$ and $J \mapsto \varphi^{-1}(J)$ are inverse bijections between the ideals of $R$ with radical $\mathfrak{m}$ and the ideals of $S$ with radical $\mathfrak{n}$.
3. Let $R$ and $S$ be Noetherian, and let $I$ be an ideal of $R$ with radical $\mathfrak{m}$. Then the blow-up of $\operatorname{Spec} S$ along $IS$ is the base change $\operatorname{Bl}_I \operatorname{Spec} R \times_{\operatorname{Spec} R} \operatorname{Spec} S$. The maps between the local rings of corresponding points are flat, and they are essentially étale if $\varphi$ is essentially étale.
4. The condition $\mathfrak{m}S = \mathfrak{n}$ holds if $\varphi$ is essentially of finite type and formally unramified. So parts 1 to 3 apply to the local map at a point of an étale map with trivial residue extension.

Status: parts 1 and 2 are proved here, given [Mat, Theorem 7.5]. Part 3 is the compatibility of blowing up with flat base change [Stacks, Tag 0805] [U for the tag]. Part 4 is [Stacks, Tag 00UW] [U for the tag]. This is note 32, Lemma 3.4. Theorem 14.38.3, parts 3 and 4, is the case of the map $R \to R'$ for a model with the residue condition.

Lean: parts 1 and 2 are in `Singularity.General.G7GroundField` (tamnd/singularity-lean#1290, merged in tamnd/singularity-lean#1318). Part 1 is `quotientMap_pow_bijective` and `quotientPowEquiv`. Part 2 is `comap_map_eq`, `radical_map_eq`, `radical_comap_eq`, `map_comap_eq` and the bijection `radicalEqEquiv`. Part 4, with its consequences, is `map_maximalIdeal_of_formallyUnramified`, `quotientMap_pow_bijective_of_formallyUnramified` and `radicalEqEquivOfFormallyUnramified`. The Lean proofs do not use that $R$ is Noetherian, and only the bijection of part 2 uses that $S$ is Noetherian. Part 3 is not in Lean.

*Proof.* 1. Since $\mathfrak{m}S = \mathfrak{n}$, we have $\mathfrak{m}^N S = \mathfrak{n}^N$ for each $N$. We show $S = \varphi(R) + \mathfrak{n}^N$ by induction on $N$. For $N = 1$ this holds because $\kappa \to \kappa'$ is onto. Assume it for $N$. Each element of $\mathfrak{n}^N = \mathfrak{m}^N S$ is a sum of products $a s$ with $a \in \mathfrak{m}^N$ and $s \in S$. Write $s = \varphi(r) + t$ with $r \in R$ and $t \in \mathfrak{n}$. Then $a s = \varphi(a r) + \varphi(a) t$ with $\varphi(a) t \in \mathfrak{n}^{N+1}$. So $\mathfrak{n}^N \subseteq \varphi(\mathfrak{m}^N) + \mathfrak{n}^{N+1}$, and $S = \varphi(R) + \mathfrak{n}^{N+1}$. So $R/\mathfrak{m}^N \to S/\mathfrak{n}^N$ is onto. A flat local homomorphism is faithfully flat, so $\varphi^{-1}(\mathfrak{m}^N S) = \mathfrak{m}^N$ [Mat, Theorem 7.5]. So the map is injective.

2. The first claim is [Mat, Theorem 7.5 (ii)], as in part 1. Let $I$ have radical $\mathfrak{m}$. Then $IS \subseteq \mathfrak{m}S = \mathfrak{n}$. Let $y = \sum_{i=1}^m \varphi(a_i) s_i \in \mathfrak{n}$ with $a_i \in \mathfrak{m}$, and choose $M$ with $a_i^M \in I$ for all $i$. In the expansion of $y^{mM}$ each term contains some $\varphi(a_i)^M$, so $y^{mM} \in IS$. So $IS$ has radical $\mathfrak{n}$. For $J$ with radical $\mathfrak{n}$, the radical of $\varphi^{-1}(J)$ is $\varphi^{-1}(\mathfrak{n}) = \mathfrak{m}$, because $\varphi$ is local. Let $S$ be Noetherian. Then $\mathfrak{n}$ is finitely generated, so $\mathfrak{n}^N \subseteq J$ for some $N$. Then $\varphi(\mathfrak{m}^N) \subseteq J$, so $\mathfrak{n}^N = \mathfrak{m}^N S \subseteq \varphi^{-1}(J) S$. For $y \in J$, part 1 gives $y = \varphi(r) + t$ with $r \in R$ and $t \in \mathfrak{n}^N \subseteq J$. So $\varphi(r) \in J$, $r \in \varphi^{-1}(J)$, and $y \in \varphi^{-1}(J) S$. So $\varphi^{-1}(J)S = J$. With the first claim, the two maps are inverse to each other.

3. The morphism $\operatorname{Spec} S \to \operatorname{Spec} R$ is flat, and the inverse image of the closed subscheme $V(I)$ is $V(IS)$. Blowing up commutes with flat base change [Stacks, Tag 0805] [U for the tag]. The local rings of the base change are localizations of tensor products, so the maps between them are flat, and essentially étale if $\varphi$ is.

4. This is [Stacks, Tag 00UW] [U for the tag]. $\square$

Section 14.38 applies the lemma to the split step. Let $(k_1, \nu_1)$ be a split datum and let $A$ be an affine model of $\nu$ over $k$ with the residue condition of Definition 14.38.2. Then the local map from $A$ at the center of $\nu$ to $A[k_1]$ at the center of $\nu_1$ satisfies the hypotheses of the lemma (Theorem 14.38.3, parts 1 and 2). A uniformizing model over $k_1$ that comes from $A[k_1]$ by a blow-up of an ideal with radical the center descends to $k$ (Theorem 14.38.5 and Corollary 14.38.6). The ideals that do not descend in this way are the ideals of branches, such as the two branches of the node in Example 14.13.12 and the curves through two conjugate centers in Remark 14.13.14, part 1. In rank at least $2$, blow-ups at the center are not enough (Proposition 14.39.3 and Example 14.39.13). So this route to $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ needs the statement (Pt) of Corollary 14.38.7 for valuations of rank one. This is note 32, Corollary 3.7.

### Exercises

1. Show that the embedding $\iota$ of Proposition 14.20.2 is unique. Hint: an embedding with $w \circ \iota = \nu_1$ sends $\theta$ to a root of $P$ in $\mathcal{O}_w$ with residue $\xi$, and a henselian field has only one such root.
2. In Definition 14.20.4, let $\rho \in \operatorname{Gal}(\bar k/k)$, acting on $F[\bar k] = F \otimes_k \bar k$ through the second factor. Show that the full decomposition field of $\nu^\infty \circ \rho^{-1}$ is $\rho(k_s)$.
3. Let $k$ be a finite field, and let $\nu$ be a valuation with $\kappa_\nu$ finite over $k$. Show that $k_s$ is the unique subfield of $\bar k$ of degree $[\kappa_\nu : k]$ over $k$, for each choice of $\nu^\infty$. Compare with Example 14.13.11.
4. In Proposition 14.20.9, part 1, show that the condition $\mathfrak{p}'R \subseteq \sqrt{fR}$ fails in Example 14.20.10, part 2, for $I_1 = (z, w)$, $f = w$ and the center $(u, z, w)$. Hint: in $R = k_1[u, w, t]_{(u, w, t)}$ the element $u$ does not lie in $\sqrt{wR} = wR$.
5. In Example 14.20.10, part 4, show that the ideal $(h, w)A_1$ lies in both $x_1$ and $\sigma(x_1)$, so it has no (b). Explain why Theorem 14.13.6 still applies to it.
6. In Example 14.20.14, put $V = y - \tau$. Show that $A_0 \otimes_k k' \cong k'[x, z_1, z_2, z_3, V]/(V^p - sx^p)$, and that this ring is not regular at its center. Hint: Lemma 14.20.12, part 2, with $c = y$.

### What this section does not prove

- It does not prove $\mathrm{D}^{\mathrm{Gal}}_4(p)$, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ or $\mathrm{IEU}(p)$ for any prime $p$.
- It does not prove HD($F'/F$) or Iso($F'/F$) for any extension of reduced type, also not for the extension $F_s/F$ of Corollary 14.20.8. It does not prove that HD($F_s/F$) implies Iso($F_s/F$). Section 14.21 reduces HD($F_s/F$) to EqLU($F_s/F$) when $k_s/k$ is Galois, and it does not prove EqLU($F_s/F$).
- It does not prove that $k_\nu$ is finite over $k$ for the valuations of reduced type, and this is false in general: Example 14.28.4 gives a valuation of reduced type of $\mathbb{F}_p(x_1, \dots, x_4)$ with $k_\nu$ infinite. Corollary 14.20.8 assumes it, and Theorem 14.20.7 does not.
- It does not prove $\mathrm{D}^{\mathrm{ins}}_4(p)$, (Mono) or (Sing). Example 14.20.14 refutes only the form of (Mono) with $D'$ in place of $E_\beta$, and the descent holds in that example.
- It does not use the work of Cossart and Piltant on threefolds over fields that are not algebraically closed. We did not read it for this section.
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- It does not prove HD($F'/F$) from $\mathrm{D}^{\mathrm{spl}}_n(p)$ for one set at a time, and it does not prove that the statements HD($F'/F$) imply $\mathrm{D}^{\mathrm{spl}}_n(p)$ (Corollary 14.20.16 and the paragraph after it).
- It does not put the blow-up part of Lemma 14.20.17 in Lean. Only parts 1, 2 and 4 of that lemma are in Lean.

### Status

- Lemma 14.20.1: proved here, given Proposition 14.5.16.
- Proposition 14.20.2: proved here, given Lemma 14.20.1, Proposition 14.13.3 and fact (a) of Section 3.45.
- Corollary 14.20.3: proved here, given Proposition 14.20.2, Lemma 14.13.5 and [Mat, Theorem 20.3].
- Definitions 14.20.4 and 14.20.6: definitions. The statements $\mathrm{D}^{\mathrm{rat}}_4(p)$ and $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ are open for each prime $p$. Section 14.28 proves the instances of $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ given by the test valuations over the subfields of $\bar{\mathbb{F}}_p$ (Corollary 14.28.8).
- Lemma 14.20.5: proved here, given Proposition 14.13.3, Lemma 14.20.1 and Proposition 14.20.2.
- Theorem 14.20.7: proved here, given Lemma 14.10.1, Proposition 14.13.3, Lemma 14.20.5 and Corollary 14.5.8; parts 3 and 4 with the status of Proposition 13.11.8.
- Corollary 14.20.8: proved here, given Corollary 14.20.3, Lemma 14.20.5 and Corollary 14.15.9.
- Proposition 14.20.9: proved here, given Theorems 14.15.6 and 14.13.6, Lemmas 14.13.4 and 14.13.5 and [Mat, Theorem 9.3].
- Example 14.20.10: elementary.
- Lemma 14.20.12 and Proposition 14.20.13: proved here, given [Mat, Section 9], Proposition 14.10.8 and Lemma 14.10.9.
- Example 14.20.14: elementary, given Proposition 14.12.6, Theorem 14.12.8 and Proposition 14.20.13.
- Remarks 14.20.11 and 14.20.15: remarks.
- Corollary 14.20.16: proved here, given Proposition 14.20.2, Corollary 14.20.3 and Corollary 14.15.9. It is note 32, Proposition 3.3, of the research notes, in an exact form.
- Lemma 14.20.17: parts 1 and 2 are proved here, given [Mat, Theorem 7.5]. Parts 3 and 4 cite [Stacks] [U for the tags]. It is note 32, Lemma 3.4. Parts 1, 2 and 4 are in Lean as `Singularity.General.G7GroundField.quotientMap_pow_bijective`, `quotientPowEquiv`, `radicalEqEquiv`, `radicalEqEquivOfFormallyUnramified` and the related lemmas (tamnd/singularity-lean#1290). Part 3 is not in Lean.
- An outside expert has not read this section. Apart from Lemma 14.20.17, nothing is in Lean.

### Notes and references

Proposition 14.20.2 and Lemma 14.20.5 are forms of the classical theory of the decomposition field and the henselization, stated for the constants and proved from Proposition 14.13.3. Lemma 14.20.12 is the classical test for a quotient of a regular local ring by one element. We do not cite a source for these forms, and the proofs are complete.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 7.5, faithful flatness and the contraction of extended ideals, in Lemma 14.20.17; Section 9, the theorems of Cohen-Seidenberg, in Lemma 14.20.12; Theorem 9.3, incomparability, in Proposition 14.20.9; Theorem 20.3, a regular local ring is factorial, in Corollary 14.20.3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Section 2, the paragraph after Lemma 2.1, the henselization as the fixed field of the decomposition group, after Proposition 14.20.2, for comparison only.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Section 1.4, descent local uniformization, its equivalence with equivariant local uniformization for Galois extensions, and the toric example of Abhyankar against simultaneous local uniformization, in Remark 14.20.11; Theorem 4.1.1, simultaneous inseparable log uniformization for valuations of height one, in Remark 14.20.11; Remark 1.3.5, parts (ii) and (iii), after Lemma 14.20.12. All for comparison only.
- [Stacks] The Stacks Project authors, The Stacks Project, https://stacks.math.columbia.edu. Used: Tag 0805, blowing up commutes with flat base change, and Tag 00UW, a formally unramified local map essentially of finite type has $\mathfrak{m}S = \mathfrak{n}$, in Lemma 14.20.17, parts 3 and 4 [U for the tags].
