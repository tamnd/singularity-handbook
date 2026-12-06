---
title: "The equivariant gluing"
nodes: [SG0000001E, SG0000001H]
sources: [Mat, Eis95, EP, KK05, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The equivariant gluing

Section 14.21 reduces the descent HD($F'/F$) for a Galois extension $F'$ of $F$ inside the henselization $h(F)$ to the equivariant statement EqLU($F'/F$) (Corollary 14.21.9). Kernel K3 needs it for the Kummer extensions $F_n/F$, which are cyclic of order $\ell^n$ with $\ell \ne p$ (Remark 14.21.13). Kernel G needs it for the split descent along $F_s = F[k_s]$ (Corollary 14.20.8). This section tests a direct attack on EqLU($F'/F$) in both cases. The attack has two ideas. First, the group acts on the centers of $\nu'$ with trivial stabilizers, so the quotient map is étale at the center. Second, the centers are separated, so one can glue a local blow-up at one center with its conjugates and get a $G$-stable blow-up. We make each idea exact, we prove what it gives, and we show where it stops. The results are these.

1. Let $C$ be a $G$-stable affine model of $\nu'$ that contains the generator $\theta$ of Lemma 14.21.1. The stabilizer of its center in $G$ is trivial, the conjugate centers are pairwise incomparable, and the quotient map is étale at the center with the same residue field (Lemma 14.22.1). This holds for each finite group, so the order of $G$ plays no part. The regularity of $C$ at the center is equivalent to the regularity of the quotient there, so it is still needed, and it is all of the problem.
2. Each $G$-stable ideal of $A'$ agrees near the center of $\nu'$ with the extension of an ideal of $A$ (Proposition 14.22.2). The proof uses the trace and the dual basis of Proposition 14.21.3. So an ideal with (Iso) glues to the $G$-stable product of its conjugates without a change near the center, and its blow-up descends (Corollary 14.22.3). This is a Galois proof of the descent step of Theorem 14.15.6. Without (Iso) the gluing changes the ideal near the center, and in Example 14.21.11 it gives the singular symmetric hull (Example 14.22.4).
3. Isolation is not necessary for a given model. In Example 14.21.11 a regular $G$-stable model descends, and no ideal with (Iso) gives its local ring (Example 14.22.6).
4. Isolated blow-ups can be iterated. We define the statement ItIso($F'/F$): from each suitable model, a finite chain of isolated blow-ups, each one taken on the normalized model of the step before, reaches a regular local model (Definition 14.22.7). ItIso($F'/F$) and local uniformization on $F'$ give local uniformization on $F$, for each finite $F'/F$ inside $h(F)$, Galois or not (Lemma 14.22.8, Theorem 14.22.9). Iso($F'/F$) implies ItIso($F'/F$). In dimension 3 a regular local model is reached by two isolated steps and by no single isolated ideal (Example 14.22.10).
5. The Galois closure of an extension inside $h(F)$ need not lie in $h(F)$ (Example 14.22.11). So the Galois results of Section 14.21 and of this section do not apply to all extensions inside $h(F)$, and Theorem 14.22.9 is the form that we have for the others.

The attack does not close. Local uniformization on $F'$ gives a regular local model of $\nu'$ with no control of its ideal near the conjugate centers, and the gluing needs this control. Remark 14.22.12 states the flaw and the sharpest open statement, Remark 14.22.13 says what remains for kernels K3 and G, and Remark 14.22.14 compares the results with Temkin's descent local uniformization. HD($F'/F$) and EqLU($F'/F$) stay open. Kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

We keep the setting and the notation of Section 14.21. So $F \subseteq F' \subseteq h(F)$, the extension $F'/F$ is finite, $\nu' = w|_{F'}$, and $\theta$, $Q$, $\Delta = Q'(\theta)$ and $d = [F' : F]$ are as in Lemma 14.21.1. For an affine model $A$ of $\nu$, $A'$ is its integral closure in $F'$, $\mathfrak{p}$ is the center of $\nu$ on $A$, and $\mathfrak{p}'$ is the center of $\nu'$ on $A'$. When $F'/F$ is Galois, $G$ is its group, and a ring $C \subseteq F'$ is $G$-stable if $g(C) = C$ for each $g \in G$. For a local model $D$ of $\nu'$, we write $\tilde D$ for the local ring at the center of $\nu'$ of the integral closure of $D$ in $F'$. If $D$ is normal, then $\tilde D = D$. For a nonzero ideal $J$ of $A'$ we put $\tilde{\mathcal{O}}(A', J, \nu') = \widetilde{\mathcal{O}(A', J, \nu')}$.

### The stabilizers of the centers

**Lemma 14.22.1 (trivial stabilizers).** Let $F'/F$ be Galois with group $G$. Let $C$ be a $G$-stable affine model of $\nu'$ with $\theta \in C$, and let $\mathfrak{c}$ be the center of $\nu'$ on $C$.

1. For each $g \ne 1$ in $G$, $\theta \notin g(\mathfrak{c})$, so $g(\mathfrak{c}) \ne \mathfrak{c}$. The primes $g(\mathfrak{c})$ for $g \in G$ are pairwise distinct, and no one of them contains another.
2. The set $U$ of the primes of $C$ that contain no $g(\mathfrak{c})$ with $g \ne 1$ is an open subset of $\operatorname{Spec} C$, and $\mathfrak{c} \in U$. Each nonempty open subset of $\operatorname{Spec} C$ contains the prime $0$, so no nonempty open subset $U_1$ has $g(U_1) \cap U_1 = \emptyset$ for some $g \in G$.
3. Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, assume $A' \subseteq C$, and assume that $C_{\mathfrak{c}}$ is normal. Then there is a normal affine model $B \supseteq A$ of $\nu$ with $B'_{\mathfrak{n}'} = C_{\mathfrak{c}}$, where $\mathfrak{n}'$ is the center of $\nu'$ on $B'$. Let $\mathfrak{n}$ be the center of $\nu$ on $B$. The map $B_{\mathfrak{n}} \to C_{\mathfrak{c}}$ is flat and local, $\mathfrak{n} C_{\mathfrak{c}}$ is the maximal ideal, the residue fields are equal, and $\operatorname{Spec} B'[1/\Delta] \to \operatorname{Spec} B$ is standard étale. The ring $C_{\mathfrak{c}}$ is regular if and only if $B_{\mathfrak{n}}$ is regular.

Status: proved here, given Lemma 14.21.1, Propositions 14.21.3 and 14.21.8 and [Mat, Theorem 9.3].

Lean: parts 1 and 2 are proved in an abstract form (tamnd/singularity-lean#702). In Lean $G$ is a group that acts on a commutative ring $C$, $\mathfrak{c}$ is an ideal of $C$, and $\theta \in \mathfrak{c}$ is an element with $g(\theta) \notin \mathfrak{c}$ for each $g \ne 1$. In the proof above, Lemma 14.21.1, part 3, gives this hypothesis. That step is not in Lean. Part 1 is `Singularity.T0EquivariantGluing.notMem_smul_of_ne_one`, `Singularity.T0EquivariantGluing.smul_ne_self`, `Singularity.T0EquivariantGluing.smul_injective` and, for a finite group $G$, `Singularity.T0EquivariantGluing.eq_of_smul_le_smul`. The proof of the last claim does not use incomparability [Mat, Theorem 9.3]. If $g(I) \subseteq I$ for an ideal $I$ of $C$, then the finite order of $g$ gives $g(I) = I$ (`Singularity.T0EquivariantGluing.smul_eq_of_smul_le`). So the claim holds for each ideal $\mathfrak{c}$, and $C$ need not be integral over $C \cap F$. Part 2 is `Singularity.T0EquivariantGluing.isolatingSet` (the set $U$), `Singularity.T0EquivariantGluing.isOpen_isolatingSet` and `Singularity.T0EquivariantGluing.mem_isolatingSet` (for a prime $\mathfrak{c}$), for a finite group $G$, and `Singularity.T0EquivariantGluing.bot_mem_of_isOpen` and `Singularity.T0EquivariantGluing.exists_smul_eq_of_isOpen`, for a domain $C$. The last one states that $g(U_1) \cap U_1$ is not empty in this form: there are $\mathfrak{q}, \mathfrak{q}_1 \in U_1$ with $g(\mathfrak{q}_1) = \mathfrak{q}$. Part 3 is not in Lean, because it needs Proposition 14.21.8, flatness, standard étale maps and regularity.

*Proof.* 1. We have $\theta \in C \subseteq \mathcal{O}_{\nu'}$ and $\nu'(\theta) > 0$, so $\theta \in \mathfrak{c}$. Let $g \ne 1$, and assume $\theta \in g(\mathfrak{c})$. Then $g^{-1}(\theta) \in \mathfrak{c}$, so $\nu'(g^{-1}(\theta)) > 0$. The map $g^{-1}$ is an embedding of $F'$ into $\bar F$ over $F$ that is not the inclusion, so Lemma 14.21.1, part 3, gives $\nu'(g^{-1}(\theta)) = 0$. This is a contradiction. So $\theta \notin g(\mathfrak{c})$, and $g(\mathfrak{c}) \ne \mathfrak{c}$. If $g(\mathfrak{c}) = h(\mathfrak{c})$, then $h^{-1}g(\mathfrak{c}) = \mathfrak{c}$, so $g = h$. Each $a \in C$ is a root of $\prod_{g \in G} (X - g(a))$, whose coefficients lie in $C \cap F$, because $C$ is $G$-stable. So $C$ is integral over $C \cap F$. All the primes $g(\mathfrak{c})$ lie over $\mathfrak{c} \cap F$, so incomparability [Mat, Theorem 9.3] shows that no one of them contains another.

2. The set $U$ is the complement of the finite union of the closed sets $V(g(\mathfrak{c}))$ with $g \ne 1$, so it is open. By part 1, $\mathfrak{c}$ contains no $g(\mathfrak{c})$ with $g \ne 1$, so $\mathfrak{c} \in U$. The ring $C$ is a domain, so the prime $0$ lies in each nonempty open set $D(a) = \{\mathfrak{r} : a \notin \mathfrak{r}\}$ with $a \ne 0$, and so in each nonempty open set. The prime $0$ is fixed by $G$, so $0 \in g(U_1) \cap U_1$.

3. By Proposition 14.21.8, part 1, the local model $C_{\mathfrak{c}}$ descends over $A$. Its proof gives a normal affine model $B \supseteq A$ of $\nu$ with $C \subseteq B'$ and $B'_{\mathfrak{n}'} = C_{\mathfrak{c}}$. The ring $B$ contains the coefficients of $Q$, so Proposition 14.21.3 applies to $B$. Its part 1 gives the standard étale algebra, its part 2 gives the flat local map, the maximal ideal and the equivalence of regularity, and its part 3 gives the equality of the residue fields. $\square$

So the first idea of the attack is right, and it is already in Section 14.21: the quotient map is étale at the center, and a regular local ring upstairs gives a regular local ring downstairs. The lemma also shows what the idea does not give. Regularity at the center upstairs is equivalent to regularity downstairs, so EqLU($F'/F$) cannot drop it. The open part is the existence of one $G$-stable model that is regular at the center. Part 1 holds for each finite group $G$, and the stabilizers of the centers are trivial whether or not the order of $G$ is prime to $p$. So the tameness of the Kummer extensions of kernel K3 gives nothing beyond the general case: there is no fixed point and no quotient singularity to treat. Part 2 shows that the open sets of the second idea must be taken around the center: the open set $U$ separates $\mathfrak{c}$ from its conjugates, and no open set is disjoint from its conjugate.

### Gluing along the group

**Proposition 14.22.2 ($G$-stable ideals come from below near the center).** Let $F'/F$ be Galois with group $G$, and let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$. Let $J$ be a nonzero $G$-stable ideal of $A'$, and put $J_A = J \cap A$.

1. $J A'[1/\Delta] = J_A A'[1/\Delta]$, and so $J A'_{\mathfrak{p}'} = J_A A'_{\mathfrak{p}'}$.
2. $J$ has (Ext) of Proposition 14.21.5, part 4, and $\mathcal{O}(A', J, \nu') = \mathcal{O}(A', J_A A', \nu')$.
3. If $\mathcal{O}(A', J, \nu')$ is regular, then $A[J_A/f]$ is regular at the center of $\nu$, for a $\nu$-minimal $f \in J_A$. If $\mathcal{O}(A', J, \nu')$ is normal, then it descends over $A$.

Status: proved here, given Propositions 14.21.3 and 14.21.5, Lemma 14.21.4 and Corollary 14.21.7.

Lean: part 1, and the equality of the local rings in part 2, are proved (tamnd/singularity-lean#702). In Lean $A$ is an integrally closed domain with fraction field $K$, $L/K$ is a finite Galois extension, $\theta \in L$ is integral over $A$ with $L = K(\theta)$, $\Delta = Q'(\theta)$ for the minimal polynomial $Q$ of $\theta$ over $K$, $A'$ is the integral closure of $A$ in $L$, and $J$ is an ideal of $A'$ that is stable under $\operatorname{Gal}(L/K)$. So $A$ need not be an affine model. `Singularity.T0EquivariantGluing.mul_mem_map_comap` proves $\Delta b \in J_A A'$ for each $b \in J$. The proof uses the dual basis of the power basis of $\theta$ for the trace form, from Mathlib, and the trace as the sum over the Galois group. `Singularity.T0EquivariantGluing.map_eq_map_map_comap` gives $J S = J_A S$ for each $A'$-algebra $S$ in which $\Delta$ is a unit. For $S = A'[1/\Delta]$ this is the first claim of part 1. Let $\mu$ be a valuation of $L$ with $\mu(\Delta) = 1$. The values are multiplicative in Lean, so value 1 is value 0 in the additive notation of this section. `Singularity.T0EquivariantGluing.map_centerLocalization_eq` proves that $J$ and $J_A A'$ have the same extension to the local ring of $A'$ at the center of $\mu$ (`Singularity.T0GaloisDescent.centerLocalization`). This is the second claim of part 1. `Singularity.T0EquivariantGluing.centerLocalization_chart_eq` proves $\mathcal{O}(A', J, \mu) = \mathcal{O}(A', J_A A', \mu)$ if $A' \subseteq \mathcal{O}_\mu$, for nonzero $\mu$-minimal elements of $J$ and of $J_A A'$. The abstract steps for a subring of $L$ are `Singularity.T0EquivariantGluing.map_centerLocalization_eq_of_mul_mem` and `Singularity.T0EquivariantGluing.centerLocalization_chart_eq_of_mul_mem`. The derivation of (Ext) for the ideal $I_0$ in part 2, and part 3, are not in Lean.

*Proof.* 1. The ring $A'$ is $G$-stable, because it is the integral closure of $A$ in the Galois extension $F'$. Write $Q(T) = (T - \theta)(b_0 + b_1 T + \dots + b_{d-1}T^{d-1})$ with $b_j \in A[\theta]$, as in the proof of Proposition 14.21.3, part 1. That proof shows that each $b \in A'$ is $b = \sum_j c_j b_j/\Delta$ with $c_j = \operatorname{Tr}_{F'/F}(b\theta^j) \in A$. Let $b \in J$. Then $c_j = \sum_{g \in G} g(b) g(\theta)^j$. Here $g(b) \in J$, because $J$ is $G$-stable, and $g(\theta) \in A'$. So $c_j \in J \cap A = J_A$. So $b \in J_A A'[1/\Delta]$. This gives $J A'[1/\Delta] \subseteq J_A A'[1/\Delta] \subseteq J A'[1/\Delta]$. By Proposition 14.21.3, part 2, $\Delta \notin \mathfrak{p}'$, and the second claim follows by localization.

2. Put $I_0 = J A'_{\mathfrak{p}'} \cap A$. Then $J_A \subseteq I_0$, so part 1 gives $J A'_{\mathfrak{p}'} = J_A A'_{\mathfrak{p}'} \subseteq I_0 A'_{\mathfrak{p}'} \subseteq J A'_{\mathfrak{p}'}$. This is (Ext). Lemma 14.21.4 and part 1 give $\mathcal{O}(A', J, \nu') = \mathcal{O}(A'_{\mathfrak{p}'}, J_A A'_{\mathfrak{p}'}, \nu') = \mathcal{O}(A', J_A A', \nu')$. The ideal $J_A$ is nonzero, because $J A'_{\mathfrak{p}'} \ne 0$.

3. The first claim is Proposition 14.21.5, part 2, for the ideal $J_A$. The second claim is Corollary 14.21.7, part 1, with $I = J_A$. $\square$

**Corollary 14.22.3 (the equivariant gluing of an isolated ideal).** Let $F'/F$ be Galois with group $G$, and let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$. Let $J$ be a nonzero ideal of $A'$ with (Iso) of Theorem 14.15.6: $J \not\subseteq \mathfrak{q}$ for each prime $\mathfrak{q} \ne \mathfrak{p}'$ of $A'$ over $\mathfrak{p}$. Put $J^* = \prod_{g \in G} g(J)$. Then $J^*$ is $G$-stable, $J^* A'_{\mathfrak{p}'} = J A'_{\mathfrak{p}'}$, and
$$\mathcal{O}(A', J, \nu') = \mathcal{O}(A', J^*, \nu') = \mathcal{O}(A', (J^* \cap A) A', \nu').$$
So if $\mathcal{O}(A', J, \nu')$ is regular, then $A[(J^* \cap A)/f]$ is regular at the center of $\nu$, for a $\nu$-minimal $f \in J^* \cap A$.

Status: proved here, given Lemma 14.22.1, Proposition 14.22.2 and Lemma 14.21.4.

Lean: the algebra of the corollary is proved in an abstract form (tamnd/singularity-lean#702). `Singularity.T0EquivariantGluing.conjProd` is $J^* = \prod_{g \in G} g(J)$ for a finite group $G$ that acts on a commutative ring $R$, and `Singularity.T0EquivariantGluing.smul_conjProd` proves that $J^*$ is $G$-stable. `Singularity.T0EquivariantGluing.not_smul_le_of_iso` is the step from (Iso). Let $G$ fix the image of a ring $R_0$ in $R$, let $P$ be a prime of $R$ with $g(P) \ne P$ for each $g \ne 1$, and let $J$ have (Iso) at $P$. Then $g(J) \not\subseteq P$ for each $g \ne 1$. In the proof above $R_0 = A$, $R = A'$ and $P = \mathfrak{p}'$, and Lemma 14.22.1, part 1, gives the hypothesis on $P$. `Singularity.T0EquivariantGluing.map_conjProd_localization` then gives $J^* R_P = J R_P$. `Singularity.T0EquivariantGluing.map_conjProd_eq` is the general form, for an $R$-algebra $S$ with $g(J) S = S$ for each $g \ne 1$. `Singularity.T0EquivariantGluing.centerLocalization_chart_conjProd_eq` proves $\mathcal{O}(R, J, \mu) = \mathcal{O}(R, J^*, \mu)$ for a subring $R \subseteq \mathcal{O}_\mu$ of a field with a valuation $\mu$, if each $g(J)$ with $g \ne 1$ contains an element of value 1 (value 0 in the additive notation of this section). `Singularity.T0EquivariantGluing.map_conjProd_eq_map_map_comap` joins this with Proposition 14.22.2. In the setting of the Lean line of Proposition 14.22.2, it gives $J S = J^* S = (J^* \cap A) S$ if $\Delta$ is a unit of $S$ and $g(J) S = S$ for each $g \ne 1$. The second equality of the local rings follows from `Singularity.T0EquivariantGluing.centerLocalization_chart_eq` for the $G$-stable ideal $J^*$, but Lean does not state it as one theorem. The claim on regularity is not in Lean.

*Proof.* For $h \in G$ we have $h(J^*) = \prod_{g} hg(J) = J^*$. Let $g \ne 1$. The prime $g^{-1}(\mathfrak{p}')$ lies over $\mathfrak{p}$, and it differs from $\mathfrak{p}'$ by Lemma 14.22.1, part 1, for $C = A'$. So (Iso) gives $J \not\subseteq g^{-1}(\mathfrak{p}')$, that is, $g(J) \not\subseteq \mathfrak{p}'$, and $g(J) A'_{\mathfrak{p}'} = A'_{\mathfrak{p}'}$. So $J^* A'_{\mathfrak{p}'} = J A'_{\mathfrak{p}'}$, and Lemma 14.21.4 gives the first equality. Proposition 14.22.2 for $J^*$ gives the second equality and the last claim. $\square$

So the second idea works under (Iso), and it gives a proof of the descent step of Theorem 14.15.6 for Galois extensions. The proof uses the étale generator and the trace in place of the Nakayama argument of Theorem 14.15.6. It needs only the pointwise condition $g(\mathfrak{p}') \notin V(J)$ for $g \ne 1$. The stronger condition that $V(J)$ lies in the open set $U$ of Lemma 14.22.1, part 2, is not needed.

**Example 14.22.4 (the gluing without isolation).** Take Example 14.21.11 with $\beta < \alpha + \gamma$, and the ideal $J = (u, z)$ of $A'$ with $\mathcal{O}(A', J, \nu') = S$. Then $J \subseteq P \subseteq \mathfrak{q} = \sigma(\mathfrak{p}')$, so (Iso) fails. The gluing gives $J^* = J\sigma(J) = (u, z)(v, z)$. The element $u$ is $\nu'$-minimal in $J$, because $\nu'(u) = \alpha < \alpha + \gamma = \nu'(z)$. The element $v$ is $\nu'$-minimal in $\sigma(J)$, because $\nu'(v) = \beta < \alpha + \gamma$. By Lemma 14.13.5, part 4, $uv$ is $\nu'$-minimal in $J^*$, and $A'[J^*/(uv)]$ is the ring that $A'[z/u] = R_1$ and $A'[z/v] = R_2$ generate. This is the symmetric hull $B_1 = A'[w, s]$ of Example 14.21.11, part 5. So $\mathcal{O}(A', J^*, \nu') = (B_1)_M$. It is the local ring of the $G$-stable model $B_1$, and it is not regular (Example 14.21.11, part 5). The factor $\sigma(J)$ lies in $\mathfrak{p}'$, so it changes the ideal near $\mathfrak{p}'$, and the gluing keeps the $G$-stability and loses the regularity.

Status: elementary, given Example 14.21.11 and Lemma 14.13.5.

Lean: not in Lean.

**Remark 14.22.5 (the two ideas, point by point).** We answer the questions that the attack raises.

1. Étaleness. The trivial stabilizer gives étaleness at the center (Lemma 14.22.1, part 3, and Proposition 14.21.3). Regularity upstairs is needed, and it is equivalent to regularity downstairs. So étaleness moves the problem from $F$ to $F'$ and back without loss, and it does not create a $G$-stable regular model.
2. An open set with $gU \cap U = \emptyset$. It does not exist on an integral model (Lemma 14.22.1, part 2). The correct form is an open set that contains $\mathfrak{c}$ and none of its conjugates. It exists.
3. Specialization between the centers. No center is a specialization of a conjugate center (Lemma 14.22.1, part 1). The obstruction is different: a subvariety through $\mathfrak{c}$ can pass through a conjugate center. In Example 14.21.11 the center $P$ of the blow-up passes through $\mathfrak{p}'$ and through $\mathfrak{q}$.
4. Ideals cosupported in $U$. An ideal $J$ with $V(J) \subseteq U$ has (Iso), and Corollary 14.22.3 glues it. (Iso) is weaker and is enough. The problem is that local uniformization on $F'$ gives an ideal $J$ with a regular blow-up and no control of $V(J)$ at the conjugate centers. Example 14.21.11 gives a regular local model that no ideal with (Iso) or (Ext) gives, and that does not descend at all.

Status: a remark. Each claim refers to a proved statement.

Lean: not in Lean.

### Isolation is not necessary

**Example 14.22.6 (a regular model that descends and that no isolated ideal reaches).** Take Example 14.21.11 with $\beta < \gamma$, and put $r = z/(uv)$, as in Exercise 3 of Section 14.21. Then $uv = y^2 + xy - x^3 \in A$, $\sigma(r) = r$ and $\nu'(r) = \gamma - \beta > 0$. Put $C = A'[r]$. Since $z = uvr$ and $uv \in k[\theta, y]$, we get $C = k[\theta, y, t, r]$, and $F' = k(\theta, y, t, r)$. So $C$ is a polynomial ring in four variables. It is $G$-stable, and it lies in $\mathcal{O}_{\nu'}$. Its center is $N = (\theta, y, t, r)$, and $T = C_N$ is regular.

1. $T$ descends over $A$. The ring $T$ is normal and $A' \subseteq C$, so Proposition 14.21.8, part 1, applies.
2. No nonzero ideal $I'$ of $A'$ with (Iso) has $\mathcal{O}(A', I', \nu') = T$. The element $u = y - \theta^2(1 + \theta)$ of $C$ gives $C/uC \cong k[\theta, t, r]$, so $\pi = uT$ is a prime of height one of $T$. The map $A' = k[\theta, y, z, t] \to k[\theta, t, r]$ sends $\theta \mapsto \theta$, $y \mapsto \theta^2(1 + \theta)$, $t \mapsto t$ and $z = uvr \mapsto 0$. Its kernel is $P = (u, z)$, so $\pi \cap A' = P$. We have $P \subseteq \mathfrak{q} = (1 + \theta, y, z, t)$, because $u \equiv y \pmod{1 + \theta}$. Modulo $P$ we have $v \equiv \theta(1 + \theta)(1 + 2\theta)$, and this is not zero in $A'/P \cong k[\theta, t]$. So $v$ is a unit of $A'_P$. The ring $A'_P$ is regular of dimension 2 with the regular system of parameters $u, z$. So $z/u \notin A'_P$, and $r = (z/u)/v \notin A'_P$. So $T \not\subseteq A'_P$. Theorem 14.16.3, part 3, gives the claim.

So a regular local model can descend without coming from one isolated ideal. In Section 14.21, Exercise 3 shows that the extended ideal $(uv, z)A'$ fails (Iso). Part 2 shows that each other ideal fails too.

Status: elementary, given Example 14.21.11, Proposition 14.21.8 and Theorem 14.16.3.

Lean: not in Lean.

### Iterated isolation

**Definition 14.22.7 (isolated steps, and ItIso).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$.

1. An isolated step from $A$ is a nonzero ideal $J$ of $A'$ with (Iso) of Theorem 14.15.6: $J \not\subseteq \mathfrak{q}$ for each prime $\mathfrak{q} \ne \mathfrak{p}'$ of $A'$ over $\mathfrak{p}$. Its result is the local model $\tilde{\mathcal{O}}(A', J, \nu')$.
2. A local model $T$ of $\nu'$ is reached from $A$ in $m$ isolated steps if there are normal affine models $A = B_0 \subseteq B_1 \subseteq \dots \subseteq B_m$ of $\nu$ and, for each $i < m$, an isolated step $J_i$ from $B_i$ whose result is $(B'_{i+1})_{\mathfrak{n}'_{i+1}}$, and $T = (B'_m)_{\mathfrak{n}'_m}$. Here $\mathfrak{n}'_i$ is the center of $\nu'$ on $B'_i$.
3. ItIso($F'/F$) is the statement: for each normal affine model $A$ of $\nu$ that contains the coefficients of $Q$ and such that $\nu'$ has a uniformizing model $B' \supseteq A'$, some regular local model of $\nu'$ is reached from $A$ in finitely many isolated steps.

Status: definitions. ItIso($F'/F$) is open in general.

Lean: not in Lean.

Each $B_i$ contains $A$, so it contains the coefficients of $Q$, and part 1 applies to it. Lemma 14.22.8 shows that the models $B_{i+1}$ in part 2 exist for each choice of the ideals $J_i$, so a chain is fixed by its ideals.

**Lemma 14.22.8 (an isolated step descends).** Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, and let $J$ be an isolated step from $A$. Then there is a normal affine model $B \supseteq A$ of $\nu$ with $B'_{\mathfrak{n}'} = \tilde{\mathcal{O}}(A', J, \nu')$. If $\mathcal{O}(A', J, \nu')$ is regular, then $B'_{\mathfrak{n}'} = \mathcal{O}(A', J, \nu')$, and $B$ is regular at its center.

Status: proved here, given Propositions 14.21.3 and 14.21.5, Lemma 14.13.5 and [Eis95, Corollary 13.13].

Lean: one step of the proof is proved (tamnd/singularity-lean#702). Let $C_0$ be a subring of a field $L$ with a valuation $\mu$, and let $D$ be the local ring of $C_0$ at the center of $\mu$ (`Singularity.T0GaloisDescent.centerLocalization`). `Singularity.T0EquivariantGluing.exists_mul_isIntegral` proves: if $b \in L$ is integral over $D$, then $s b$ is integral over $C_0$ for some $s \in C_0$ of value 1. `Singularity.T0EquivariantGluing.centerLocalization_integralClosure` proves that the integral closure of $D$ in $L$ and the integral closure of $C_0$ in $L$ have the same local ring at the center of $\mu$. In the proof above $C_0 = C[\theta]$, $L = F'$ and $\mu = \nu'$. The integral closure of $C[\theta]$ in $F'$ is $B'$, so this step gives $\tilde D = B'_{\mathfrak{n}'}$. The existence of the normal affine model $B$ needs the finiteness of the integral closure [Eis95, Corollary 13.13], and the claims on regularity need Proposition 14.21.3. These parts are not in Lean.

*Proof.* By Proposition 14.21.5, part 4, $J$ has (Ext), and $\mathcal{O}(A', J, \nu') = \mathcal{O}(A', I_0 A', \nu')$ with $I_0 = J A'_{\mathfrak{p}'} \cap A$, a nonzero ideal. Let $f_0 \in I_0$ be $\nu$-minimal, put $C = A[I_0/f_0]$, and let $\mathfrak{c}_1$ be the center of $\nu'$ on $C[\theta]$. By Proposition 14.21.5, part 2, $D = \mathcal{O}(A', J, \nu') = C[\theta]_{\mathfrak{c}_1}$. Let $B$ be the integral closure of $C$ in $F$. It is a normal affine model of $\nu$ with $A \subseteq B$ (Proposition 14.21.5, part 3, which uses [Eis95, Corollary 13.13]). Its integral closure $B'$ in $F'$ is the integral closure of $C$ in $F'$, and it contains $C[\theta]$. Let $\tilde B$ be the integral closure of $D$ in $F'$. It lies in $\mathcal{O}_{\nu'}$, because $\mathcal{O}_{\nu'}$ is integrally closed. We show $B' \subseteq \tilde B \subseteq B'_{\mathfrak{n}'}$. Each element of $B'$ is integral over $C \subseteq D$, so $B' \subseteq \tilde B$. Let $b \in \tilde B$. There are $m \ge 1$, $a_1, \dots, a_m \in C[\theta]$ and $s \in C[\theta] \setminus \mathfrak{c}_1$ with $b^m + \sum_{i=1}^m (a_i/s) b^{m-i} = 0$. Multiply by $s^m$. Then $(sb)^m + \sum_i a_i s^{i-1} (sb)^{m-i} = 0$, so $sb$ is integral over $C[\theta]$, and so over $C$. So $sb \in B'$. The element $s$ has the value $0$, so $s \notin \mathfrak{n}'$, and $b \in B'_{\mathfrak{n}'}$. Lemma 14.13.5, part 2, gives that the local ring of $\tilde B$ at the center of $\nu'$ is $B'_{\mathfrak{n}'}$. This local ring is $\tilde D = \tilde{\mathcal{O}}(A', J, \nu')$. If $D$ is regular, then it is normal, so $\tilde D = D$. Then $B'_{\mathfrak{n}'} = D$ is regular, and Proposition 14.21.3, part 2, for $B$ shows that $B$ is regular at its center. $\square$

**Theorem 14.22.9 (iterated isolation gives the descent).** Let $F \subseteq F' \subseteq h(F)$ with $F'/F$ finite, Galois or not.

1. Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, and let $T$ be a local model of $\nu'$ that is reached from $A$ in $m$ isolated steps, through $B_0, \dots, B_m$. Then $T$ descends over $A$. If $T$ is regular, then $B_m \supseteq A$ is regular at its center.
2. If $\nu'$ has local uniformization on $F'$ and ItIso($F'/F$) holds, then $\nu$ has local uniformization on $F$. So ItIso($F'/F$) implies HD($F'/F$).
3. Iso($F'/F$) implies ItIso($F'/F$), with one step.
4. If $F'/F$ is Galois with group $G$, then each local model $T$ as in part 1 is the local ring at the center of $\nu'$ of the $G$-stable affine model $B'_m$. So ItIso($F'/F$) implies EqLU($F'/F$).

Status: proved here, given Lemma 14.22.8, Proposition 14.21.3, Corollaries 14.21.7 and 14.21.9 and Definitions 14.15.8 and 14.21.6.

Lean: not in Lean.

*Proof.* 1. We have $T = (B'_m)_{\mathfrak{n}'_m}$ with $B_m \supseteq A$, so $T$ descends over $A$ (Definition 14.21.6, part 1). The ring $B_m$ is normal and contains the coefficients of $Q$, so Proposition 14.21.3, part 2, shows that $B_m$ is regular at its center if $T$ is regular.

2. Let $Z \subseteq \mathcal{O}_\nu$ be finite. As in the proof of Corollary 14.21.7, part 3, there is a normal affine model $A \supseteq Z$ of $\nu$ that contains the coefficients of $Q$. Local uniformization on $F'$ for a finite set of generators of $A'$ gives a uniformizing model $B' \supseteq A'$ of $\nu'$. ItIso($F'/F$) gives a regular local model $T$ that is reached from $A$. By part 1, $B_m \supseteq A \supseteq Z$ is regular at its center. So $B_m$ is a uniformizing model for $Z$.

3. Let $A$ be as in Definition 14.22.7, part 3. By Proposition 14.21.3, part 3, $A$ is adapted to $Z' = \{\theta\}$, and $F' = F(\theta)$. Iso($F'/F$) (Definition 14.15.8, part 2) gives a nonzero ideal $J \subseteq A'$ with (Iso) such that $\mathcal{O}(A', J, \nu')$ is regular. So $J$ is an isolated step from $A$. Lemma 14.22.8 gives a normal $B_1 \supseteq A$ with $(B'_1)_{\mathfrak{n}'_1} = \mathcal{O}(A', J, \nu')$, which is regular.

4. The ring $B'_m$ is the integral closure of $B_m$ in the Galois extension $F'$, so it is $G$-stable. The last claim follows from part 2 and Corollary 14.21.9, part 2. $\square$

We do not know whether ItIso($F'/F$) is weaker than Iso($F'/F$) as a statement, and we do not know whether HD($F'/F$) implies ItIso($F'/F$). The next example shows that the set of models that isolated chains reach is larger than the set of models that one isolated ideal reaches.

**Example 14.22.10 (two isolated steps where one is not enough).** Let $k$ be a field of any characteristic, and let $F = k(x, y, w)$ be the rational function field.

1. The extension. Put $Q = T^2 + T - x$. As in Example 14.21.11, part 1, $Q$ is irreducible, and $F' = F(\theta) = k(\theta, y, w)$ is Galois over $F$ with group $\{1, \sigma\}$, where $\sigma(\theta) = -1 - \theta$. Put $A = k[x, y, w]$. Then $A' = k[\theta, y, w]$. Put $\mathfrak{p}' = (\theta, y, w)$ and $\mathfrak{q} = (1 + \theta, y, w)$. They are the primes of $A'$ over $\mathfrak{p} = (x, y, w)$, because $x = \theta(1 + \theta)$.
2. The coordinates. Put $Y = y/x$, $W = w/x$ and $V = (W - \theta)/Y$. Then $F' = k(\theta, Y, V)$, so $\theta, Y, V$ are algebraically independent over $k$. We have $y = \theta(1 + \theta)Y$, $w = \theta(1 + \theta)(\theta + YV)$, and $V = (w - \theta^2(1 + \theta))/y$.
3. The valuation. Fix positive real numbers $a, b, c$ that are linearly independent over $\mathbb{Q}$. As in Example 14.21.11, part 3, the least weight of a monomial gives a valuation of $k[[\theta, Y, V]]$ with the weights $a, b, c$. Let $\nu'$ be its restriction to $F'$, and put $\nu = \nu'|_F$. Then $\nu'(1 + \theta) = 0$, $\nu'(Y) = b$, $\nu'(V) = c$, $\nu'(W) = \min(a, b + c)$, $\nu'(y) = a + b$ and $\nu'(w) = a + \min(a, b + c)$. So the center of $\nu'$ on $A'$ is $\mathfrak{p}'$. As in Example 14.21.11, part 3, $\nu' \circ \sigma \ne \nu'$, these are the two extensions of $\nu$ to $F'$ [EP, Theorem 3.2.15], we may view $F'$ as a subfield of $h(F)$ with $\nu' = w|_{F'}$, and $\theta$ has the properties of Lemma 14.21.1. The valuation $\nu$ is an Abhyankar valuation with residue field $k$, so it has local uniformization on $F$ [KK05, Theorem 1.1]. The example is about which models descend.
4. The first step. The ideal $J_0 = \mathfrak{p}'$ has radical $\mathfrak{p}'$, so it has (Iso) (Corollary 14.15.7, part 2). The element $\theta$ is $\nu'$-minimal in $J_0$, and $A'[J_0/\theta] = k[\theta, (1 + \theta)Y, (1 + \theta)W]$. The element $1 + \theta$ has the value $0$, so Lemma 14.13.5, part 2, gives $\mathcal{O}(A', J_0, \nu') = k[\theta, Y, W]_{(\theta, Y, W)}$. This ring is regular, so it is its own normal hull. Put $B_1 = k[x, Y, W]$. It is a polynomial ring, so it is a normal affine model of $\nu$, and $B'_1 = k[\theta, Y, W]$, because this polynomial ring is normal and integral over $B_1$. The center of $\nu$ on $B_1$ is $\mathfrak{n}_1 = (x, Y, W)$, the center of $\nu'$ on $B'_1$ is $\mathfrak{n}'_1 = (\theta, Y, W)$, and the other prime of $B'_1$ over $\mathfrak{n}_1$ is $(1 + \theta, Y, W)$. So $(B'_1)_{\mathfrak{n}'_1}$ is the result of the isolated step $J_0$.
5. The second step. Put $J_1 = (Y, W - \theta) \subseteq B'_1$. The element $W - \theta$ is $1$ modulo $(1 + \theta, Y, W)$, so $J_1$ has (Iso) for $B_1$. We have $\nu'(W - \theta) = \nu'(YV) = b + c > b$, so $Y$ is $\nu'$-minimal in $J_1$, and $B'_1[J_1/Y] = k[\theta, Y, V]$. So $T = \mathcal{O}(B'_1, J_1, \nu') = k[\theta, Y, V]_{(\theta, Y, V)}$. It is regular. By Lemma 14.22.8 there is a normal $B_2 \supseteq B_1$ with $(B'_2)_{\mathfrak{n}'_2} = T$. So $T$ is reached from $A$ in two isolated steps, and it descends over $A$.
6. One step is not enough. Let $C = k[\theta, Y, V]$. It contains $A'$, by part 2, and $T$ is its local ring at the center of $\nu'$. We have $C/YC \cong k[\theta, V]$, so $\pi = YT$ is a prime of height one of $T$. The map $A' \to k[\theta, V]$ sends $\theta \mapsto \theta$, $y \mapsto 0$ and $w \mapsto \theta^2(1 + \theta)$. Put $w_1 = w - \theta^2(1 + \theta)$. Then $A' = k[\theta, y, w_1]$, and the kernel of the map is $P = (y, w_1)$. So $\pi \cap A' = P$, and $P \subseteq \mathfrak{q}$. The ring $A'_P$ is regular of dimension 2 with the regular system of parameters $y, w_1$. So $V = w_1/y \notin A'_P$, and $T \not\subseteq A'_P$. By Theorem 14.16.3, part 3, no nonzero ideal $I' \subseteq A'$ with (Iso) has $\mathcal{O}(A', I', \nu') = T$.

Status: elementary, given Example 14.21.11, Lemma 14.22.8, Lemma 14.13.5, Corollary 14.15.7, Theorem 14.16.3, [EP, Theorem 3.2.15] and [KK05, Theorem 1.1].

Lean: not in Lean.

The first step of the example is the blow-up of the closed point $\mathfrak{p}'$ upstairs. It is isolated, because its center is the point $\mathfrak{p}'$ itself. The second center is the curve $V(Y, W - \theta)$ through $\mathfrak{n}'_1$, and it misses the conjugate point $(1 + \theta, Y, W)$ of $\mathfrak{n}'_1$. Its image in $\operatorname{Spec} A'$ is the curve $V(P)$, which passes through $\mathfrak{p}'$ and through $\mathfrak{q}$. This is why one step from $A$ cannot give $T$.

### The Galois closure

**Example 14.22.11 (an extension inside the henselization whose Galois closure is not).** Let $k$ be a field of any characteristic, let $s, \theta, y, z$ be algebraically independent over $k$, and put $x = \theta^3 - s\theta$, $F = k(s, x, y, z)$ and $F' = k(s, \theta, y, z)$. Then $[F' : F] = 3$, because $\theta$ is a root of $Q = T^3 - sT - x \in F[T]$ and $x$ is a polynomial of degree 3 in $\theta$ over $k(s, y, z)$. So $Q$ is the minimal polynomial of $\theta$. Its discriminant is $4s^3 - 27x^2$. It is not zero in any characteristic: in characteristic 2 it is $x^2$, in characteristic 3 it is $s^3$, and otherwise its two terms have different degrees in $x$. So $Q$ is separable. Let $\nu$ be the valuation $\operatorname{ord}_x$ of $F = k(s, y, z)(x)$. Its residue field is $k(s, y, z)$. The reduction of $Q$ is $T(T^2 - s)$, and $0$ is a simple root, because $-s \ne 0$. So $Q$ has a root $\theta_h$ in $h(F)$ with residue $0$, and $\theta \mapsto \theta_h$ embeds $F'$ in $h(F)$ over $F$. Let $L$ be the splitting field of $Q$ over $F$. If $L$ embeds in $h(F)$ over $F$, then $Q$ splits in $h(F)$, and the residues of its roots are the roots of $T(T^2 - s)$. So $T^2 - s$ has a root in the residue field of $h(F)$, which is $k(s, y, z)$, because $h(F)/F$ is immediate. This is false, because $s$ is not a square in $k(s, y, z)$. So $L$ does not embed in $h(F)$.

Status: elementary.

Lean: not in Lean.

So, for a non-Galois $F'/F$ inside $h(F)$, one cannot pass to the Galois closure and stay inside $h(F)$. Corollary 14.21.7, Lemma 14.22.8 and Theorem 14.22.9 do not use a group, and they apply. Proposition 14.22.2 and Corollary 14.22.3 need the group. The Kummer extensions $F_n/F$ of kernel K3 are Galois. The extension $F_s/F$ of kernel G is Galois when $k_s/k$ is Galois.

### What is left

**Remark 14.22.12 (the flaw and the sharpest open statement).** The attack proves Lemma 14.22.1, Proposition 14.22.2, Corollary 14.22.3, Lemma 14.22.8 and Theorem 14.22.9. It uses the étale generator (Lemma 14.21.1), the étale chart and the dual basis (Proposition 14.21.3), the descent of extended ideals (Proposition 14.21.5), the $G$-stable models (Proposition 14.21.8), the test of Theorem 14.16.3, part 3, and incomparability [Mat, Theorem 9.3]. It does not prove EqLU($F'/F$), and the flaw is one precise step. The gluing of Corollary 14.22.3 starts from an ideal $J$ of $A'$ with a regular blow-up and with $J \not\subseteq g(\mathfrak{p}')$ for each $g \ne 1$. Local uniformization on $F'$ gives a regular local model $T$ of an affine model $C \supseteq A'$, and $T = \mathcal{O}(A', J, \nu')$ for some $J$ by Lemma 14.13.5, part 5. Nothing controls $J$ at the conjugate centers. If $J \subseteq g(\mathfrak{p}')$ for some $g \ne 1$, then the factor $g^{-1}(J)$ of the product lies in $\mathfrak{p}'$ and changes the blow-up at the center. Example 14.22.4 shows that the result can be singular, and Example 14.21.11, part 4, shows that $T$ itself can fail to descend for every choice of $J$. So the step "glue the local blow-ups equivariantly" applies to $T$ exactly when $T$ is the local ring of an affine model $C \supseteq A'$ with a separating denominator (Theorem 14.16.3, parts 1 and 2), and the models that local uniformization gives need not have one. Examples 14.22.6 and 14.22.10 show that the descended models are more than the models of one isolated ideal. The sharpest statements that this section isolates are these.

1. EqLU($F'/F$) for Galois $F'/F$, which is equivalent to HD($F'/F$) (Corollary 14.21.9).
2. ItIso($F'/F$), which implies HD($F'/F$) for each finite $F'/F$ inside $h(F)$ and is implied by Iso($F'/F$) (Theorem 14.22.9).
3. The question whether HD($F'/F$) implies ItIso($F'/F$): given a normal affine model $B \supseteq A$ of $\nu$ that is regular at its center, is $B'_{\mathfrak{n}'}$ reached from $A$ in isolated steps? Example 14.22.6 is a test case, and we do not know the answer there.

Status: a remark.

Lean: not in Lean.

**Remark 14.22.13 (kernels K3 and G).** For kernel K3, the extensions $F_n/F$ are Galois and cyclic of order $\ell^n$ with $\ell \ne p$ (Remark 14.15.11). By Lemma 14.22.1, part 1, the stabilizers of the centers are trivial for each finite group, so the order of $G_n$ prime to $p$ gives no extra tool: there is no quotient singularity to resolve, and the open part is the existence of a $G_n$-stable regular model. So the test valuations still need statement 1 of Remark 14.14.16, which gives local uniformization on $F_n$ for large $n$, and one of EqLU($F_n/F$), ItIso($F_n/F$) or Iso($F_n/F$) for one such $n$. For kernel G, Corollary 14.20.8 reduces the split descent to the rational instances over $k_s$ and HD($F_s/F$) when $k_\nu$ is finite over $k$. By Theorem 14.22.9, ItIso($F_s/F$) gives HD($F_s/F$), whether or not $k_s/k$ is Galois. If $k_s/k$ is Galois, HD($F_s/F$) is EqLU($F_s/F$). Kernel G also needs the rational descent $\mathrm{D}^{\mathrm{rat}}_4(p)$ and the inseparable descent $\mathrm{D}^{\mathrm{ins}}_4(p)$ (Section 14.20). This section proves none of these statements.

Status: a remark.

Lean: not in Lean.

**Remark 14.22.14 (Temkin's descent local uniformization).** We read [Tem13, Sections 1.4, 1.5 and 4.2 and Remark 4.1.3] in the arXiv version 0804.1554, and we compare. Temkin does not use the word "hard" in these passages. He says where the difficulty is.

1. [Tem13, Section 1.4] defines descent local uniformization: for a valued subfield $L$ of $K$ with $[K : L]$ finite and an affine model $Y$ of $L^\circ$, find an affine refinement $Y' \to Y$ such that $K$ is centered on a regular point of the normalization of $Y'$ in $K$. For $K/L$ Galois with group $G$ he notes that this is equivalent to a $G$-equivariant local uniformization of $K$ that refines the normalization of $Y$. This is Corollary 14.21.9 in our setting. The same section cites a toric example of Abhyankar against classical simultaneous local uniformization. Inside $h(F)$ the étale chart (Proposition 14.21.3 and Lemma 14.22.1, part 3) makes the simultaneous form equal to the descent form.
2. [Tem13, Section 1.5] says that the main difficulty in the inductive proof of his Theorem 1.3.2 comes from the non-henselianity of the valued field $K$, that it is discussed in Remark 4.1.3, and that it forces a descent version as the minimal statement that can be proved by induction. The same section says that the local uniformization of Abhyankar valuations of [KK05] does not cover the descent version.
3. [Tem13, Remark 4.1.3] explains the step. The centers of the extensions $K_i$ are smooth-equivalent to points $y_i$ of smaller dimension, and to make them smooth one must refine the base $Y$ itself. A refinement of the schemes $Y_i$ does not suffice. This is the step that HD asks for in our setting: a regular model of $\nu'$ must be the normalization of a refinement of a model of $F$. The examples of Sections 14.21 and 14.22 show that the models which local uniformization on $F'$ gives need not be of this form, and that one isolated blow-up of $A'$ does not reach all the models of this form. So our examples agree with Temkin's account, and they give the obstruction in a concrete form.
4. Temkin proves the descent in a stronger simultaneous log form, for valuations of height one and up to a purely inseparable extension of the ground field [Tem13, Theorem 4.1.1]. [Tem13, Section 4.2] says that the descent and simultaneous versions are not proved for higher heights, and that the only obstacle is the lack of a suitable version of his Lemma 3.3.2. None of these results gives HD($F'/F$) in our setting, where we ask for a regular point, with no inseparable extension and in each height.

Status: a remark. It reports what we read in the arXiv version 0804.1554 of [Tem13].

Lean: not in Lean.

### Exercises

1. In Example 14.22.10, show that $B'_1 = k[\theta, Y, W]$, that $A' \subseteq B'_1$, and that $\mathcal{O}(A', \mathfrak{p}', \nu') = (B'_1)_{\mathfrak{n}'_1}$. Show that $J_1 \cap A' \subseteq P \subseteq \mathfrak{q}$, so the contraction of $J_1$ to $A'$ fails (Iso).
2. Let $A$ be a normal affine model of $\nu$ that contains the coefficients of $Q$, and let $I \subseteq A$ be an ideal with radical $\mathfrak{p}$. Show that $J = IA' + \mathfrak{p}'^N$ is an isolated step from $A$ with $\mathcal{O}(A', J, \nu') = \mathcal{O}(A', IA', \nu')$ for large $N$. Hint: Proposition 14.20.9, part 3, and the equality $\mathfrak{p}' A'_{\mathfrak{p}'} = \mathfrak{p} A'_{\mathfrak{p}'}$.
3. In Example 14.21.11 with $\beta > \alpha + \gamma$, take $J = (u, z)$ and $J^* = J\sigma(J)$. Show that $uz$ is $\nu'$-minimal in $J^*$, and that $\mathcal{O}(A', J^*, \nu')$ contains $v/u$ and $w$. Compare with Example 14.21.11, part 5.
4. In Example 14.22.11, show directly that the discriminant of $T^3 - sT - x$ is $4s^3 - 27x^2$, and that exactly one root of $Q$ in a splitting field has residue $0$ for each extension of $\nu$ to $L$.
5. Let $F'/F$ be Galois with group $G$, and let $J$ be an ideal of $A'$ with $J \subseteq g(\mathfrak{p}')$ for some $g \ne 1$. Show that $J^* = \prod_h h(J)$ satisfies $J^* A'_{\mathfrak{p}'} \subseteq \mathfrak{p}' J A'_{\mathfrak{p}'}$.

### What this section does not prove

- It does not prove HD($F'/F$), EqLU($F'/F$), Iso($F'/F$) or ItIso($F'/F$) for any extension beyond the cases where local uniformization on $F$ is already known.
- It does not prove that ItIso($F'/F$) is weaker than Iso($F'/F$), and it does not prove that HD($F'/F$) implies ItIso($F'/F$).
- It does not prove that the regular local model of Example 14.22.6 is reached in isolated steps.
- It does not prove statement 1 or statement 2 of Remark 14.14.16, DM($F_n$), $\mathrm{D}^{\mathrm{spl}}_4(p)$, $\mathrm{D}^{\mathrm{rat}}_4(p)$, $\mathrm{D}^{\mathrm{ins}}_4(p)$ or $\mathrm{D}^{\mathrm{Gal}}_4(p)$.
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- Only parts of Lemma 14.22.1, Proposition 14.22.2, Corollary 14.22.3 and Lemma 14.22.8 are in Lean, in the abstract forms that their Lean lines state. The claims on regularity, flatness and étale maps are not in Lean, and the other statements of this section are not in Lean.

### Status

- Lemma 14.22.1: proved here, given Lemma 14.21.1, Propositions 14.21.3 and 14.21.8 and [Mat, Theorem 9.3].
- Proposition 14.22.2: proved here, given Propositions 14.21.3 and 14.21.5, Lemma 14.21.4 and Corollary 14.21.7.
- Corollary 14.22.3: proved here, given Lemma 14.22.1, Proposition 14.22.2 and Lemma 14.21.4.
- Example 14.22.4: elementary, given Example 14.21.11 and Lemma 14.13.5.
- Remark 14.22.5: a remark.
- Example 14.22.6: elementary, given Example 14.21.11, Proposition 14.21.8 and Theorem 14.16.3.
- Definition 14.22.7: definitions. ItIso($F'/F$) is open in general.
- Lemma 14.22.8: proved here, given Propositions 14.21.3 and 14.21.5, Lemma 14.13.5 and [Eis95, Corollary 13.13].
- Theorem 14.22.9: proved here, given Lemma 14.22.8, Proposition 14.21.3, Corollaries 14.21.7 and 14.21.9 and Definitions 14.15.8 and 14.21.6.
- Example 14.22.10: elementary, given Example 14.21.11, Lemma 14.22.8, Lemma 14.13.5, Corollary 14.15.7, Theorem 14.16.3, [EP, Theorem 3.2.15] and [KK05, Theorem 1.1].
- Example 14.22.11: elementary.
- Remarks 14.22.12, 14.22.13 and 14.22.14: remarks.
- An outside expert has not read this section. Parts of Lemma 14.22.1, Proposition 14.22.2, Corollary 14.22.3 and Lemma 14.22.8 are in Lean (tamnd/singularity-lean#702).

### Notes and references

The trace argument of Proposition 14.22.2 is the classical dual basis argument for a standard étale algebra, and the gluing of Corollary 14.22.3 is the classical product of the conjugates of an ideal. We do not cite a source for these forms, and the proofs are complete.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 9.3, incomparability, in Lemma 14.22.1.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Corollary 13.13, the finiteness of integral closure, in Lemma 14.22.8, through Proposition 14.21.5.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15 (conjugacy of extensions), in Example 14.22.10, as in Example 14.21.11.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS (4) 38 (2005), 833-846, arXiv math/0304159. Used: Theorem 1.1, in Example 14.22.10.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Sections 1.4, 1.5 and 4.2, Remark 4.1.3 and Theorem 4.1.1, in Remark 14.22.14, for comparison only. We read the arXiv version.
